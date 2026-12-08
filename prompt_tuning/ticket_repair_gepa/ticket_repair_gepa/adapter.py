"""GEPA adapter for tuning a ticket-repair prompt."""

from __future__ import annotations

import logging
from collections.abc import Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from typing import Any

from gepa import EvaluationBatch

from .dataset import TASK_SLOTS, Example
from .llm_utils import ChatLM, strip_outer_fence
from .proposer import DEFAULT_REFLECTION_TEMPLATE, SlotSafeProposer
from .scoring import Judge, score_simple, SimpleScoreResult
from .templating import PromptTemplate

logger = logging.getLogger(__name__)


@dataclass
class Trajectory:
    example: Example
    output: str
    result: SimpleScoreResult
    messages: list[dict[str, str]] = field(default_factory=list)


def _clip(text: str, max_chars: int) -> str:
    if len(text) <= max_chars:
        return text
    half = max_chars // 2
    return f"{text[:half]}\n[... {len(text) - max_chars} characters omitted ...]\n{text[-half:]}"


class TicketRepairAdapter:
    """Implements GEPA's adapter protocol.

    Candidate components are the non-frozen messages of ``task_prompt``,
    keyed ``"<index>:<role>"``. Every proposal keeps the exact slot set of
    its component.
    """

    def __init__(
        self,
        task_prompt: PromptTemplate,
        task_lm: ChatLM,
        judge: Judge,
        reflection_lm: ChatLM,
        max_workers: int = 8,
        proposal_retries: int = 3,
        reflection_template: str = DEFAULT_REFLECTION_TEMPLATE,
        include_reference: bool = False,
        max_chars_per_field: int = 4000,
    ):
        task_prompt.check_allowed_slots(TASK_SLOTS)
        if not task_prompt.component_names():
            raise ValueError("task prompt has no optimizable (non-frozen) messages")
        self.task_prompt = task_prompt
        self.task_lm = task_lm
        self.judge = judge
        self.max_workers = max_workers
        self.include_reference = include_reference
        self.max_chars = max_chars_per_field
        self._proposer = SlotSafeProposer(task_prompt, reflection_lm, reflection_template, proposal_retries)

    # GEPA calls this instead of its default proposer when it is set.
    def propose_new_texts(self, candidate: dict[str, str],
                          reflective_dataset: Mapping[str, Sequence[Mapping[str, Any]]],
                          components_to_update: list[str]) -> dict[str, str]:
        return self._proposer(candidate, reflective_dataset, components_to_update)

    @property
    def proposal_stats(self) -> dict[str, int]:
        return dict(self._proposer.stats)

    def seed_candidate(self) -> dict[str, str]:
        return self.task_prompt.seed_candidate()

    # ---- evaluation ------------------------------------------------------------
    def run_one(self, ex: Example, candidate: Mapping[str, str]) -> Trajectory:
        messages = self.task_prompt.render(ex.task_slots(), candidate)  # slot errors are systemic: raise
        try:
            output = strip_outer_fence(self.task_lm(messages) or "")
        except Exception as e:
            logger.warning("Task model failed on %s: %s", ex.id, e)
            result = SimpleScoreResult("", 100, 0, "task model failed")
            return Trajectory(ex, "", result, messages)
        return Trajectory(ex, output, score_simple(ex, output, self.judge), messages)

    def evaluate(self, batch: list[Example], candidate: dict[str, str],
                 capture_traces: bool = False) -> EvaluationBatch[Trajectory, str]:
        with ThreadPoolExecutor(max_workers=self.max_workers) as pool:
            trajectories = list(pool.map(lambda ex: self.run_one(ex, candidate), batch))
        return EvaluationBatch(
            outputs=[t.output for t in trajectories],
            scores=[t.result.score for t in trajectories],
            trajectories=trajectories if capture_traces else None,
            objective_scores=[{"faithfulness": t.result.score} for t in trajectories],
        )

    # ---- reflection -------------------------------------------------------------
    def make_reflective_dataset(self, candidate: dict[str, str], eval_batch: EvaluationBatch[Trajectory, str],
                                components_to_update: list[str]) -> dict[str, list[dict[str, Any]]]:
        assert eval_batch.trajectories is not None, "evaluate must run with capture_traces=True"
        records = []
        for t in eval_batch.trajectories:
            record: dict[str, Any] = {
                "Inputs": {
                    # "Ticket": t.example.id,
                    # "Template name": t.example.template_name,
                    "Eroded ticket": _clip(t.example.eroded_text, self.max_chars),
                },
                "Generated Output": _clip(t.output, self.max_chars) or "(empty)",
                "Feedback": t.result.comments,
            }
            if self.include_reference:
                record["Reference ticket (for comparison only)"] = _clip(t.example.original_text, self.max_chars)
            records.append(record)
        # Every message shapes the whole output, so each component sees the same records.
        return {name: records for name in components_to_update}
