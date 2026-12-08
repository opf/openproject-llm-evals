# ticket-repair-gepa

GEPA prompt tuning for work packages.

## Installation
```
uv sync
```

Copy `models.example.yaml` to `models.yaml` and fill in your endpoints. Each role (`task`, `judge`,
and `reflection`) takes a LiteLLM model id plus `api_base`, `api_key_env`, sampling settings,
`max_concurrency`, `strip_thinking` and pass-through `extra` arguments. Self-hosted vLLM models use the
`hosted_vllm/<served-model-name>` id with `api_base: http://host:8000/v1`.

## Running a prompt optimization
1. Make sure you check whether the tickets and their eroded versions in the eval repo make sense for your task (e.g. ai-text-actions/_shared_vars/tickets and ai-text-actions/structure/_transformed_tickets)
2. Set the initial prompt in prompts/initial_prompt_<task> with at least your initial guidance that contains all hard requirements
3. check the reflection prompt in ticket_repair_gepa/propser.py to see whether there is anything missing or hurting your particular task.
4. check the parameters of the optimize script you want to run (e.g. optimize_structure.sh) and see if everything fits
5. execute the optimization script and check the results in the run folder 

## Pipeline explanation

1. Pairs `ticketDir` (originals work packages) with `transformedTicketDir` (eroded versions) and ticket templates by file name. 
   The ticket-repair-gepa is tightly linked to the llm eval suite and relies on it to first generate eroded 
   tickets in its transformed_tickets directories. For example, if you want to run optimize_structure.sh here, 
   you should first run make eval-text-actions-structure in the eval project to create the eroded version of the tickets.
   And after prompt tuning, you can also add your newly optimized prompt and eval it on all examples there. 
2. Optimizes with GEPA. Each non-frozen message of the task prompt can be updated; every proposal must keep
   that message's exact slot set, otherwise the reflection model retries and finally the parent text is kept.
3. Writes `run_dir/best_prompt.yaml` in the same message format as the input prompt.

Prompts (`prompts/*.yaml`) are YAML files with a flat list of messages and `{{slot}}` placeholders. Allowed slots:

| prompt   | slots |
|----------|-------|
| task     | `eroded`, `template`, `template_name` |
| judge    | the task slots plus `original`, `output` |

Mark a task message `frozen: true` to keep it out of optimization.

The reflection prompt can be adjusted in `proposer.py`.
