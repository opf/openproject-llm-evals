"""Reflective proposer that rewrites one message at a time and enforces slot rules."""

from __future__ import annotations

import logging
from collections.abc import Mapping, Sequence
from typing import Any

from gepa.strategies.instruction_proposal import InstructionProposalSignature

from .llm_utils import ChatLM
from .templating import PromptTemplate, describe_slots, validate_component

logger = logging.getLogger(__name__)

DEFAULT_REFLECTION_TEMPLATE = """\
You are optimizing a prompt for a smaller language model. The model receives a ticket \
(for example a braindump or a version with spelling mistakes), \
and must improve that ticket in some way while staying absolutely faithful to the facts and data points from the input.

Here is the full prompt as the model sees it, with slots shown before they are filled in. \
You will rewrite only the message marked "<<< REWRITE THIS MESSAGE >>>".

<full_prompt>

Below are recent tickets, the model's output for each, and an evaluator's feedback:

<side_info>

Write an improved version of the marked message.
- Address the recurring failures in the feedback. Dropped, invented and altered facts are the most costly failure.
- Write general guidelines that will work for future tickets. Do not copy facts, names, numbers \
or wording from these example tickets into the prompt.
- The model is small: prefer clear, concrete, ordered instructions over long abstract prose.
- The model does not use upfront reasoning and starts generating the answer right away.
- If there's a template at the end of prompt, make sure it stays at the end of the prompt.
- Keep the prompt general and free from any specific ticket type or specific template information. You are only seeing a small subset of possible data.
- Focus strongly on positive declarative statements describing what the ideal solution should look like.
- <slot_rules>

Return only the complete new text of the marked message inside a single ``` block."""


def format_records(records: Sequence[Mapping[str, Any]]) -> str:
    def render(value: Any, level: int) -> str:
        if isinstance(value, Mapping):
            return "".join(f"{'#' * level} {k}\n{render(v, min(level + 1, 6))}" for k, v in value.items())
        return f"{str(value).strip()}\n\n"

    return "\n".join(f"# Example {i}\n{render(r, 2)}" for i, r in enumerate(records, start=1))


class SlotSafeProposer:
    def __init__(self, prompt: PromptTemplate, reflection_lm: ChatLM,
                 template: str = DEFAULT_REFLECTION_TEMPLATE, retries: int = 3):
        for placeholder in ("<full_prompt>", "<side_info>", "<slot_rules>"):
            if placeholder not in template:
                raise ValueError(f"reflection template is missing {placeholder}")
        self.prompt, self.lm, self.template, self.retries = prompt, reflection_lm, template, retries
        self.stats = {"accepted": 0, "retried": 0, "fell_back": 0}

    def _full_prompt(self, candidate: Mapping[str, str], target: str) -> str:
        parts = []
        for i, m in enumerate(self.prompt.with_candidate(candidate).messages):
            name = PromptTemplate.component_name(i, m)
            marker = "  <<< REWRITE THIS MESSAGE >>>" if name == target else ""
            parts.append(f"--- message {i} (role: {m.role}){marker} ---\n{m.content}")
        return "\n\n".join(parts)

    def propose_one(self, candidate: Mapping[str, str], records: Sequence[Mapping[str, Any]], component: str) -> str:
        current = candidate[component]
        text = (self.template
                .replace("<slot_rules>", describe_slots(current))
                .replace("<full_prompt>", self._full_prompt(candidate, component))
                .replace("<side_info>", format_records(records)))
        convo = [{"role": "user", "content": text}]
        logger.info(text)
        for attempt in range(self.retries + 1):
            response = self.lm(convo)
            proposal = InstructionProposalSignature.output_extractor(response)["new_instruction"]
            problems = validate_component(current, proposal)
            if not problems:
                self.stats["accepted"] += 1
                return proposal
            if attempt < self.retries:
                self.stats["retried"] += 1
                convo = convo + [
                    {"role": "assistant", "content": response},
                    {"role": "user", "content": "Your rewrite breaks the slot rules:\n- " + "\n- ".join(problems)
                     + "\nReturn the corrected complete text inside a single ``` block."},
                ]
        self.stats["fell_back"] += 1
        logger.warning("Proposal for %s still invalid after %d retries (%s); keeping parent text.",
                       component, self.retries, "; ".join(problems))
        return current

    def __call__(self, candidate: dict[str, str], reflective_dataset: Mapping[str, Sequence[Mapping[str, Any]]],
                 components_to_update: list[str]) -> dict[str, str]:
        return {c: self.propose_one(candidate, reflective_dataset[c], c) for c in components_to_update}

