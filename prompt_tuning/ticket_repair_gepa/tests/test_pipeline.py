import json
import re
from pathlib import Path

import pytest

from ticket_repair_gepa.adapter import TicketRepairAdapter
from ticket_repair_gepa.dataset import (DatasetError, Example, load_examples, pair_files, resolve_template,
                                        stratified_split)
from ticket_repair_gepa.scoring import Judge, score_simple
from ticket_repair_gepa.templating import PromptTemplate, TemplateError, render, validate_component

PROMPTS = Path(__file__).resolve().parent.parent / "prompts"

TEMPLATE = "# Bug\n## Description\n## Steps to reproduce\n## Environment\n"
ORIGINAL = """# Bug
## Description
Saving a work package fails with error 500.
The error appears since version 13.2.1.
## Steps to reproduce
Open work package OP-122.
Change the subject.
Click save.
## Environment
Firefox 128 on Ubuntu.
"""
ERODED = """so saving a work package fails w/ error 500, since version 13.2.1 i think.
open work package OP-122, change the subject, click save -> boom.
firefox 128 on Ubuntu"""


# ---- fake models -------------------------------------------------------------------

def _between(text, start, end):
    i = text.index(start) + len(start)
    return text[i:text.index(end, i)] if end else text[i:]


def fake_fact_lm(messages):
    ticket = _between(messages[-1]["content"], "## Ticket\n", "\n\nRespond")
    facts, section = [], ""
    for line in ticket.splitlines():
        if line.startswith("#"):
            section = line.lstrip("# ").strip()
        elif line.strip():
            facts.append({"fact": line.strip(), "section": section})
    return json.dumps({"facts": facts})


def _key(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())


def fake_judge_lm(messages):
    return json.dumps({"reason": "", "issue_count": 0, "score": 1, "comments": "lgtm"})


def fake_task_lm(messages):
    """Returns the original lines; drops the last steps unless told to keep everything."""
    keep_all = any("NEVER DROP STEPS" in m["content"] for m in messages)
    lines = ORIGINAL.splitlines()
    if not keep_all:
        lines = [l for l in lines if l not in ("Change the subject.", "Click save.")]
    return "```markdown\n" + "\n".join(lines) + "\n```"


class FakeReflectionLM:
    """First answer is a slot-free rewrite (rejected for the user message); a retry adds the fix."""

    def __init__(self):
        self.calls = 0

    def __call__(self, messages):
        self.calls += 1
        rest = messages[0]["content"].split("<<< REWRITE THIS MESSAGE >>> ---\n", 1)[1]
        current = re.split(r"\n\n--- message \d+|\n\nBelow are recent tickets", rest, maxsplit=1)[0]
        if len(messages) == 1:
            return "```\nRewritten without slots.\n```"
        return f"```\n{current}\nNEVER DROP STEPS.\n```"


# ---- fixtures ----------------------------------------------------------------------

@pytest.fixture
def dirs(tmp_path):
    t, e, tp = tmp_path / "tickets", tmp_path / "eroded", tmp_path / "templates"
    for d in (t, e, tp):
        d.mkdir()
    for name in ("bug_v1_OP-122", "bug_v1_OP-200"):
        (t / f"{name}.md").write_text(ORIGINAL)
        (e / f"{name}.md").write_text(ERODED)
    (tp / "bug_v1.md").write_text(TEMPLATE)
    (tp / "bug_v10.md").write_text(TEMPLATE)
    (tp / "bug.md").write_text(TEMPLATE)
    return t, e, tp


@pytest.fixture
def examples(dirs, tmp_path):
    exs = load_examples(*dirs)
    return exs


# ---- templating --------------------------------------------------------------------

def test_render_is_single_pass():
    assert render("A {{x}} B", {"x": "{{y}}"}) == "A {{y}} B"
    with pytest.raises(TemplateError):
        render("{{missing}}", {})


def test_validate_component():
    orig = "T: {{template}}\nN: {{eroded}}"
    assert validate_component(orig, "notes {{ eroded }} then {{template}}") == []
    assert validate_component(orig, "only {{eroded}}")
    assert validate_component(orig, "{{eroded}} {{eroded}} {{template}}")
    assert validate_component("no slots", "now {{eroded}}")
    assert validate_component(orig, "   ")


def test_task_prompt_cannot_use_gold_slots():
    p = PromptTemplate.from_messages([{"role": "user", "content": "{{original}}"}])
    with pytest.raises(TemplateError):
        TicketRepairAdapter(p, fake_task_lm, None, None)


def test_frozen_messages_are_not_components():
    p = PromptTemplate.from_messages([{"role": "system", "content": "a", "frozen": True},
                                      {"role": "user", "content": "{{eroded}}"}])
    assert p.component_names() == ["1:user"]


# ---- dataset -----------------------------------------------------------------------

def test_resolve_template_longest_prefix():
    names = {"bug", "bug_v1", "bug_v10"}
    assert resolve_template("bug_v1_OP-122", names) == "bug_v1"
    assert resolve_template("bug_v10_OP-1", names) == "bug_v10"
    with pytest.raises(DatasetError):
        resolve_template("feature_v1_OP-1", names)


def test_unpaired_files_fail(dirs):
    t, e, _ = dirs
    (t / "bug_v1_OP-999.md").write_text("x")
    with pytest.raises(DatasetError, match="OP-999"):
        pair_files(t, e)


def test_stratified_split():
    exs = [Example(f"{t}_{i}", t, "", "", "") for t in ("bug", "feature") for i in range(4)]
    train, val = stratified_split(exs, 0.25, seed=1)
    assert {e.template_name for e in val} == {"bug", "feature"}
    assert len(train) + len(val) == 8


# ---- scoring -----------------------------------------------------------------------


def test_score_output_feedback(examples):
    judge = Judge(fake_judge_lm, PromptTemplate.load(PROMPTS / "judge_make_concise.yaml"))
    ex = examples[0]
    full = score_simple(ex, ORIGINAL, judge)
    assert full.score == pytest.approx(1.0)


def test_judge_error_does_not_raise(examples):
    judge = Judge(lambda m: "not json", PromptTemplate.load(PROMPTS / "judge_make_concise.yaml"), retries=0)
    result = score_simple(examples[0], ORIGINAL, judge)
    assert result.score == 0.0 and result.comments




