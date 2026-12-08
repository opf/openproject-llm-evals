"""Build examples from ticketDir (originals), transformedTicketDir (eroded) and templateDir."""

from __future__ import annotations

import random
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

# Slots each prompt may use. The task prompt only ever sees model inputs;
TASK_SLOTS = frozenset({"eroded", "template", "template_name"})
JUDGE_SLOTS = TASK_SLOTS | {"original", "facts", "output"}

class DatasetError(ValueError):
    pass


@dataclass
class Example:
    id: str
    template_name: str
    template_text: str
    eroded_text: str
    original_text: str

    def task_slots(self) -> dict[str, str]:
        return {
            "eroded": self.eroded_text,
            "template": self.template_text,
            "ticket": self.original_text
        }

    def judge_slots(self, output: str) -> dict[str, str]:
        return {
            **self.task_slots(),
            "original": self.original_text,
            "output": output,
        }



def pair_files(ticket_dir: Path, transformed_dir: Path, pattern: str = "*.md") -> list[tuple[Path, Path]]:
    originals = {p.name: p for p in sorted(ticket_dir.glob(pattern)) if p.is_file()}
    eroded = {p.name: p for p in sorted(transformed_dir.glob(pattern)) if p.is_file()}
    only_orig = sorted(set(originals) - set(eroded))
    only_eroded = sorted(set(eroded) - set(originals))
    if only_orig or only_eroded:
        msg = ["Ticket files could not be paired."]
        if only_orig:
            msg.append(f"  Only in {ticket_dir}: {', '.join(only_orig)}")
        if only_eroded:
            msg.append(f"  Only in {transformed_dir}: {', '.join(only_eroded)}")
        raise DatasetError("\n".join(msg))
    if not originals:
        raise DatasetError(f"No files matching {pattern!r} in {ticket_dir}")
    return [(originals[n], eroded[n]) for n in sorted(originals)]


def load_templates(template_dir: Path, pattern: str = "*.md") -> dict[str, str]:
    templates = {p.stem: p.read_text(encoding="utf-8") for p in sorted(template_dir.glob(pattern)) if p.is_file()}
    if not templates:
        raise DatasetError(f"No templates matching {pattern!r} in {template_dir}")
    return templates


def resolve_template(ticket_stem: str, template_names: list[str] | set[str]) -> str:
    """Longest template name that prefixes the ticket stem followed by '_'.

    'bug_v1_OP-122' -> 'bug_v1' (never 'bug_v10', and 'bug_v1' over 'bug').
    """
    matches = [t for t in template_names if ticket_stem.startswith(t + "_")]
    if not matches:
        raise DatasetError(f"No template matches ticket '{ticket_stem}' (templates: {sorted(template_names)})")
    return max(matches, key=len)


def load_examples(
    ticket_dir: str | Path,
    transformed_dir: str | Path,
    template_dir: str | Path,
    pattern: str = "*.md",
) -> list[Example]:
    ticket_dir, transformed_dir, template_dir = Path(ticket_dir), Path(transformed_dir), Path(template_dir)
    templates = load_templates(template_dir, pattern)
    examples, errors = [], []
    for orig_path, eroded_path in pair_files(ticket_dir, transformed_dir, pattern):
        stem = orig_path.stem
        try:
            name = resolve_template(stem, set(templates))
        except DatasetError as e:
            errors.append(str(e))
            continue
        examples.append(
            Example(
                id=stem,
                template_name=name,
                template_text=templates[name],
                eroded_text=eroded_path.read_text(encoding="utf-8"),
                original_text=orig_path.read_text(encoding="utf-8"),
            )
        )
    if errors:
        raise DatasetError("\n".join(errors))
    return examples


def stratified_split(examples: list[Example], val_fraction: float, seed: int = 0) -> tuple[list[Example], list[Example]]:
    """Split per template so every template with 2+ examples appears in both sets."""
    if not 0 <= val_fraction < 1:
        raise ValueError("val_fraction must be in [0, 1)")
    by_template: dict[str, list[Example]] = defaultdict(list)
    for ex in examples:
        by_template[ex.template_name].append(ex)
    rng = random.Random(seed)
    train, val = [], []
    for name in sorted(by_template):
        group = sorted(by_template[name], key=lambda e: e.id)
        rng.shuffle(group)
        n_val = round(len(group) * val_fraction)
        if val_fraction > 0 and len(group) >= 2:
            n_val = min(max(n_val, 1), len(group) - 1)
        val.extend(group[:n_val])
        train.extend(group[n_val:])
    return train, val
