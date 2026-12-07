import models from '../models.mjs';

/** @type {import('promptfoo').UnifiedConfig} */
export default {
  description: 'ai-text-actions/structure',

  prompts: ['file://prompts/s*.yml'],

  providers: models,

  defaultTest: {
    options: {
      rubricPrompt: 'file://../_shared_vars/rubrics/structure-grading.yaml'
    },
    vars: {
      transformation: 'braindumpify',
    },
    assert: [
      {
        type: 'llm-rubric',
        provider: 'file://../../default_judge.yml',
        metric: "faithfulness",
      },
    ],
  },

  tests: [
    {
      path: "file://../../util/paired_files.js",
      config: {
        ticketDir: "ai-text-actions/_shared_vars/tickets",
        transformedTicketDir: "ai-text-actions/structure/_transformed_tickets",
        templateDir: "ai-text-actions/_shared_vars/templates",
        // maxTickets: 1,
      }
    }
  ]
};