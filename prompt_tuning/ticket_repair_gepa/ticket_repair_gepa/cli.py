"""Command line entry point: build the dataset, check the judge, run GEPA."""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

import gepa
from .adapter import TicketRepairAdapter
from .dataset import DatasetError, load_examples, stratified_split
from .models import ModelConfigError, build_models, load_models
from .scoring import Judge
from .templating import PromptTemplate, TemplateError

DEFAULT_PROMPTS = Path(__file__).resolve().parent.parent / "prompts"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Tune a ticket-repair prompt with GEPA.")
    p.add_argument("--ticket-dir", required=True, type=Path, help="original tickets (gold)")
    p.add_argument("--transformed-ticket-dir", required=True, type=Path, help="eroded tickets (model input)")
    p.add_argument("--template-dir", required=True, type=Path)
    p.add_argument("--pattern", default="*.md")
    p.add_argument("--task-prompt", type=Path, default=DEFAULT_PROMPTS / "task.yaml")
    p.add_argument("--judge-prompt", type=Path, default=DEFAULT_PROMPTS / "judge.yaml")
    p.add_argument("--models", required=True, type=Path,
                   help="YAML file with task/judge/reflection (and optional facts) model settings")
    p.add_argument("--run-dir", type=Path, default=Path("runs/latest"))
    p.add_argument("--val-fraction", type=float, default=0.3)
    p.add_argument("--max-metric-calls", type=int, default=300)
    p.add_argument("--minibatch-size", type=int, default=3)
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--include-reference", action="store_true",
                   help="show the original ticket to the reflection model (risk: ticket-specific prompts)")
    p.add_argument("--seed", type=int, default=0)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return run(args)
    except (ModelConfigError, TemplateError, DatasetError) as e:
        print(f"Configuration error: {e}", file=sys.stderr)
        return 2


def run(args: argparse.Namespace) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    args.run_dir.mkdir(parents=True, exist_ok=True)

    task_prompt = PromptTemplate.load(args.task_prompt)
    judge_prompt = PromptTemplate.load(args.judge_prompt)

    configs = load_models(args.models)
    for cfg in configs.values():
        print(f"Model {cfg.describe()}")
    lms = build_models(configs)
    task_lm, judge_lm, reflection_lm, fact_lm = lms["task"], lms["judge"], lms["reflection"], lms["facts"]

    examples = load_examples(args.ticket_dir, args.transformed_ticket_dir, args.template_dir, args.pattern)
    print(f"Loaded {len(examples)} ticket pairs.")

    judge = Judge(judge_lm, judge_prompt)

    train, val = stratified_split(examples, args.val_fraction, args.seed)
    if not val:
        val = train
    print(f"Train {len(train)}, validation {len(val)}.")

    adapter = TicketRepairAdapter(task_prompt, task_lm, judge, reflection_lm, max_workers=args.workers,
                                  include_reference=args.include_reference)
    result = gepa.optimize(
        seed_candidate=adapter.seed_candidate(),
        trainset=train,
        valset=val,
        adapter=adapter,
        max_metric_calls=args.max_metric_calls,
        reflection_minibatch_size=args.minibatch_size,
        cache_evaluation=True,
        run_dir=str(args.run_dir),
        seed=args.seed,
        display_progress_bar=True,
    )

    best = result.best_candidate
    out = args.run_dir / "best_prompt.yaml"
    task_prompt.save(out, best)
    scores = result.val_aggregate_scores
    print(f"Seed validation score {scores[0]:.3f}, best {scores[result.best_idx]:.3f}.")
    print(f"Proposals: {adapter.proposal_stats}. Best prompt written to {out}.")
    for role, lm in lms.items():
        tokens_in, tokens_out = lm.tokens
        print(f"  {role}: {tokens_in} tokens in, {tokens_out} out, ${lm.total_cost:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
