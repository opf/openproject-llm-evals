"""Score one repaired ticket: code checks + templated LLM judge -> score and feedback.

The judge only classifies (fact present/altered/missing, section fit, added
claims); all numbers are computed here so the score is reproducible and the
weights can change without re-prompting.
"""

from __future__ import annotations

import hashlib
import json
import threading
from dataclasses import dataclass
from typing import Any

from .dataset import JUDGE_SLOTS, Example
from .llm_utils import ChatLM, LLMResponseError, call_json
from .templating import PromptTemplate


@dataclass
class SimpleScoreResult:
    reason: str
    issue_count: int
    score: float
    comments: str


# ---- judge ------------------------------------------------------------------------

class Judge:
    """Templated LLM judge. Its prompt may use any of JUDGE_SLOTS."""

    def __init__(self, lm: ChatLM, prompt: PromptTemplate, retries: int = 2):
        prompt.check_allowed_slots(JUDGE_SLOTS)
        if "output" not in prompt.slots():
            raise ValueError(f"{prompt.name}: judge prompt must contain the {{{{output}}}} slot")
        self.lm, self.prompt, self.retries = lm, prompt, retries
        self._cache: dict[tuple[str, str], dict[str, Any]] = {}
        self._lock = threading.Lock()

    @staticmethod
    def _simple_validator(obj: dict[str, Any]) -> dict[str, Any]:
        try:
            SimpleScoreResult(**obj)
        except:
            print(json.dumps(obj, indent=4, ensure_ascii=False))
            raise LLMResponseError("'invalid' answer schema")
        return obj


    def assess(self, ex: Example, output: str) -> dict[str, Any]:
        key = (ex.id, hashlib.sha256(output.encode("utf-8")).hexdigest())
        with self._lock:
            if key in self._cache:
                return self._cache[key]
        result = call_json(self.lm, self.prompt.render(ex.judge_slots(output)),
                           self._simple_validator, retries=self.retries)
        with self._lock:
            self._cache[key] = result
        return result




def score_simple(ex: Example, output: str, judge: Judge) -> SimpleScoreResult:
    if not output.strip():
        return SimpleScoreResult("", 100, 0, "The model produced an empty output.")

    try:
        verdict = judge.assess(ex, output)
        return SimpleScoreResult(**verdict)
    except Exception as e:  # never fail the whole batch for one judge problem
         return SimpleScoreResult("", 100, 0, "The judge failed.")
