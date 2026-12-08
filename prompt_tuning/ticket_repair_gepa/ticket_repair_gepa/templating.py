"""Minimal ``{{slot}}`` templating for message-format prompts.

A prompt file is YAML with a list of messages::

    messages:
      - role: system
        content: |
          You restore tickets ...
      - role: user
        content: |
          Template:
          {{template}}

          Notes:
          {{eroded}}

A message may set ``frozen: true`` to keep it out of optimization.
A bare top-level list of messages is accepted too.
Slots are filled in a single regex pass, so slot-like text inside a
filled-in value (e.g. a ticket that contains ``{{x}}``) is never re-expanded.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, replace
from pathlib import Path

import yaml

SLOT_RE = re.compile(r"\{\{\s*([A-Za-z_][A-Za-z0-9_]*)\s*\}\}")


class TemplateError(ValueError):
    """Raised for malformed prompts or missing slot values."""


class _BlockDumper(yaml.SafeDumper):
    """Writes multi-line strings as readable ``|`` blocks."""


def _represent_str(dumper: yaml.SafeDumper, data: str) -> yaml.ScalarNode:
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style="|" if "\n" in data else None)


_BlockDumper.add_representer(str, _represent_str)


def find_slots(text: str) -> list[str]:
    return [m.group(1) for m in SLOT_RE.finditer(text)]


def slot_counts(text: str) -> Counter[str]:
    return Counter(find_slots(text))


def render(text: str, values: Mapping[str, object]) -> str:
    def substitute(match: re.Match[str]) -> str:
        name = match.group(1)
        if name not in values:
            raise TemplateError(f"No value provided for slot {{{{{name}}}}}")
        return str(values[name])

    return SLOT_RE.sub(substitute, text)


def validate_component(original: str, proposed: str) -> list[str]:
    """Return a list of problems with ``proposed`` (empty list means valid).

    The proposal must contain exactly the same slots as the original, each
    the same number of times. Position and surrounding text may change.
    """
    if not proposed.strip():
        return ["The proposed text is empty."]
    expected, actual = slot_counts(original), slot_counts(proposed)
    problems = []
    for name in sorted(set(expected) | set(actual)):
        if expected[name] != actual[name]:
            if expected[name] == 0:
                problems.append(f"Slot {{{{{name}}}}} is not allowed in this message; remove it.")
            else:
                problems.append(
                    f"Slot {{{{{name}}}}} must appear exactly {expected[name]} time(s), "
                    f"found {actual[name]}."
                )
    return problems


def describe_slots(text: str) -> str:
    counts = slot_counts(text)
    if not counts:
        return "This message contains no slots. Do not add any {{...}} slots."
    parts = [f"{{{{{name}}}}} exactly {n} time(s)" for name, n in sorted(counts.items())]
    return (
        "This message contains template slots that are filled in before the model runs. "
        "Your rewrite must contain " + ", ".join(parts) + ", written exactly like that. "
        "You may move slots, but do not rename, remove, duplicate or add any {{...}} slots."
    )


@dataclass(frozen=True)
class Message:
    role: str
    content: str
    frozen: bool = False


@dataclass(frozen=True)
class PromptTemplate:
    messages: tuple[Message, ...]
    name: str = "prompt"

    # ---- loading -----------------------------------------------------------
    @classmethod
    def from_messages(cls, raw: Iterable[Mapping[str, object]], name: str = "prompt") -> PromptTemplate:
        messages = []
        for i, item in enumerate(raw):
            role, content = item.get("role"), item.get("content")
            if not isinstance(role, str) or not isinstance(content, str):
                raise TemplateError(f"{name}: message {i} needs string 'role' and 'content'")
            messages.append(Message(role=role, content=content, frozen=bool(item.get("frozen", False))))
        if not messages:
            raise TemplateError(f"{name}: prompt has no messages")
        return cls(messages=tuple(messages), name=name)

    @classmethod
    def load(cls, path: str | Path) -> PromptTemplate:
        path = Path(path)
        try:
            raw = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as e:
            raise TemplateError(f"{path}: invalid YAML ({e})") from e
        if not isinstance(raw, list):
            raise TemplateError(f"{path}: expected a flat list of messages")
        return cls.from_messages(raw, name=path.name)

    # ---- candidates --------------------------------------------------------
    @staticmethod
    def component_name(index: int, message: Message) -> str:
        return f"{index}:{message.role}"

    def component_names(self) -> list[str]:
        return [self.component_name(i, m) for i, m in enumerate(self.messages) if not m.frozen]

    def seed_candidate(self) -> dict[str, str]:
        return {self.component_name(i, m): m.content for i, m in enumerate(self.messages) if not m.frozen}

    def with_candidate(self, candidate: Mapping[str, str]) -> PromptTemplate:
        messages = []
        for i, m in enumerate(self.messages):
            key = self.component_name(i, m)
            messages.append(replace(m, content=candidate[key]) if key in candidate else m)
        return replace(self, messages=tuple(messages))

    # ---- slots -------------------------------------------------------------
    def slots(self) -> set[str]:
        return {s for m in self.messages for s in find_slots(m.content)}

    def check_allowed_slots(self, allowed: Iterable[str]) -> None:
        unknown = self.slots() - set(allowed)
        if unknown:
            raise TemplateError(
                f"{self.name}: unknown or disallowed slot(s) {sorted(unknown)}; "
                f"allowed here: {sorted(allowed)}"
            )

    # ---- rendering ---------------------------------------------------------
    def render(self, values: Mapping[str, object], candidate: Mapping[str, str] | None = None) -> list[dict[str, str]]:
        prompt = self.with_candidate(candidate) if candidate else self
        return [{"role": m.role, "content": render(m.content, values)} for m in prompt.messages]

    def to_messages(self, candidate: Mapping[str, str] | None = None) -> list[dict[str, object]]:
        prompt = self.with_candidate(candidate) if candidate else self
        out: list[dict[str, object]] = []
        for m in prompt.messages:
            item: dict[str, object] = {"role": m.role, "content": m.content}
            if m.frozen:
                item["frozen"] = True
            out.append(item)
        return out

    def to_yaml(self, candidate: Mapping[str, str] | None = None) -> str:
        return yaml.dump(self.to_messages(candidate), Dumper=_BlockDumper,
                         sort_keys=False, allow_unicode=True, width=10_000)

    def save(self, path: str | Path, candidate: Mapping[str, str] | None = None) -> None:
        Path(path).write_text(self.to_yaml(candidate), encoding="utf-8")
