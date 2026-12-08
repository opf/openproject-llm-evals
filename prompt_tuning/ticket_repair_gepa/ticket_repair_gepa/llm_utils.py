"""Small helpers around chat-model callables.

Any callable ``(list[dict]) -> str`` works as a model; ``gepa.lm.LM`` fits.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable
from typing import Any

ChatLM = Callable[[list[dict[str, str]]], str]

_FENCE_RE = re.compile(r"^\s*```[\w-]*\s*\n(.*)\n\s*```\s*$", re.DOTALL)


class LLMResponseError(RuntimeError):
    pass


def parse_json_object(text: str) -> dict[str, Any]:
    """Parse the first-to-last brace span of ``text`` as a JSON object."""
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end <= start:
        raise LLMResponseError("No JSON object found in response")
    try:
        value = json.loads(text[start : end + 1])
    except json.JSONDecodeError as e:
        raise LLMResponseError(f"Invalid JSON: {e}") from e
    if not isinstance(value, dict):
        raise LLMResponseError("Response JSON is not an object")
    return value


def call_json(
    lm: ChatLM,
    messages: list[dict[str, str]],
    validate: Callable[[dict[str, Any]], dict[str, Any]],
    retries: int = 2,
) -> dict[str, Any]:
    """Call ``lm`` and parse+validate a JSON object, retrying with the error shown.

    ``validate`` returns the (possibly normalized) object or raises LLMResponseError.
    """
    convo = list(messages)
    last_error: Exception | None = None
    for _ in range(retries + 1):
        response = lm(convo)
        try:
            return validate(parse_json_object(response))
        except LLMResponseError as e:
            last_error = e
            convo = convo + [
                {"role": "assistant", "content": response},
                {"role": "user", "content": f"That response was not usable: {e}. Reply again with only the corrected JSON object."},
            ]
    raise LLMResponseError(f"No valid JSON after {retries + 1} attempts: {last_error}")


def strip_outer_fence(text: str) -> str:
    """Remove a single code fence wrapping the whole output (```markdown ... ```)."""
    m = _FENCE_RE.match(text)
    return m.group(1) if m else text.strip()
