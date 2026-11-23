import models from '../models.mjs';

/** @type {import('promptfoo').UnifiedConfig} */
export default {
  description: 'ai-text-actions/translate-french',

  prompts: ['file://prompts/*.yml'],

  providers: models,

  defaultTest: {
    options: {
      rubricPrompt: 'file://../_shared_vars/rubrics/translation-grading.yaml'
    },
    vars: {
      transformation: 'translate',
    },
    assert: [
      {
        type: 'llm-rubric',
        metric: "faithfulness",
        provider: 'file://../../default_judge.yml',
      },
    ],
  },

  tests: [
    {
      path: "file://../../util/paired_files.js",
      config: {
        ticketDir: "ai-text-actions/_shared_vars/tickets",
        transformedTicketDir: "ai-text-actions/translate-french/_transformed_tickets",
        templateDir: "ai-text-actions/_shared_vars/templates",
        // maxTickets: 1,
      }
    }
  ]
};