set -a
source .env
set +a

ticket-repair-gepa \
  --ticket-dir ../../ai-text-actions/_shared_vars/tickets \
  --transformed-ticket-dir ../../ai-text-actions/proofread/_transformed_tickets \
  --template-dir ../../ai-text-actions/_shared_vars/templates \
  --task-prompt prompts/initial_prompt_proofread.yaml \
  --judge-prompt prompts/judge_proofread.yaml \
  --max-metric-calls 300 \
  --minibatch-size 5 \
  --val-fraction 0.33 \
  --models models.yaml\
  --run-dir runs/proofread-$(date -u +"%Y-%m-%dT%H:%M:%SZ")