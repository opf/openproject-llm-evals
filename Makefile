eval-ai-text-actions-structure: TASK := structure
eval-ai-text-actions-structure: PROJECT := ai-text-actions
eval-ai-text-actions-structure: transform_tickets
eval-ai-text-actions-structure: eval-single

eval-ai-text-actions-proofread: TASK := proofread
eval-ai-text-actions-proofread: PROJECT := ai-text-actions
eval-ai-text-actions-proofread: transform_tickets
eval-ai-text-actions-proofread: eval-single

eval-ai-text-actions-translate-german: TASK := translate-german
eval-ai-text-actions-translate-german: PROJECT := ai-text-actions
eval-ai-text-actions-translate-german: transform_tickets
eval-ai-text-actions-translate-german: eval-single

eval-ai-text-actions-translate-french: TASK := translate-french
eval-ai-text-actions-translate-french: PROJECT := ai-text-actions
eval-ai-text-actions-translate-french: transform_tickets
eval-ai-text-actions-translate-french: eval-single

eval-ai-text-actions-translate: eval-ai-text-actions-translate-german
eval-ai-text-actions-translate: eval-ai-text-actions-translate-french

eval-ai-text-actions-style: TASK := style
eval-ai-text-actions-style: PROJECT := ai-text-actions
eval-ai-text-actions-style: eval-single

eval-ai-text-actions-llm-as-a-judge: TASK := llm-as-a-judge
eval-ai-text-actions-llm-as-a-judge: PROJECT := ai-text-actions
eval-ai-text-actions-llm-as-a-judge: eval-single

eval-ai-text-actions:
	$(MAKE) eval-ai-text-actions-structure
	$(MAKE) eval-ai-text-actions-proofread
	$(MAKE) eval-ai-text-actions-translate
	$(MAKE) eval-ai-text-actions-style

transform_tickets:
	node util/transform_tickets.mjs -i ai-text-actions/_shared_vars/tickets -o ${PROJECT}/${TASK}/_transformed_tickets -p ${PROJECT}/${TASK}/transform_prompt.yaml --provider util/default_transform_tickets_model_config.json

eval-single:
	promptfoo eval -c ${PROJECT}/${TASK} --env-file .env -j 8 -o ${TASK}_results.json

view:
	promptfoo view -y