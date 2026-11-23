import models from '../models.mjs';

/** @type {import('promptfoo').UnifiedConfig} */
export default {
  description: 'ai-text-actions/erode',

  prompts: ['file://prompts/*.yml'],

  providers: models,

  defaultTest: {
    options: {
      rubricPrompt: 'file://../_shared_vars/rubrics/erode-grading.yaml'
    },
    vars: {
      transformation: 'erode',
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
        transformedTicketDir: "ai-text-actions/erode/_transformed_tickets",
        templateDir: "ai-text-actions/_shared_vars/templates",
        // maxTickets: 1,
      }
    }
  ]
};