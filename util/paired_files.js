// pairedFiles.js: one promptfoo test per ticket that has a same-named transformed ticket,
// plus the template matching the ticket's prefix (bug_v1_123.md -> templateDir/bug_v1.md)
const fs = require('fs');
const path = require('path');

const PREFIX_RE = /^([a-z]+_v\d+)_/i;

const files = (dir) =>
  fs.readdirSync(dir).filter((name) => fs.statSync(path.join(dir, name)).isFile());

const toVar = (dir, name) => `file://${path.resolve(dir, name)}`;

module.exports = function (arg = {}) {
  // Accept either the config object itself or { config } depending on promptfoo version
  const { ticketDir, transformedTicketDir, templateDir, maxTickets } = arg.config ?? arg;
  if (!ticketDir || !transformedTicketDir || !templateDir) {
    throw new Error('pairedFiles.js: config needs ticketDir, transformedTicketDir and templateDir');
  }

  if (maxTickets !== undefined && !(Number.isInteger(maxTickets) && maxTickets > 0)) {
    throw new Error('pairedFiles.js: maxTickets must be a positive integer');
  }

  const transformed = new Set(files(transformedTicketDir));

  // Map template basename without extension (e.g. "bug_v1") to its filename
  const templates = new Map(
    files(templateDir).map((name) => [path.parse(name).name, name])
  );

  return files(ticketDir)
    .filter((name) => transformed.has(name))
    .sort()
    .slice(0, maxTickets ?? Infinity)
    .map((name) => {
      const prefix = name.match(PREFIX_RE)?.[1];
      if (!prefix) {
        throw new Error(`pairedFiles.js: ${name} has no type_vN_ prefix`);
      }
      const templateName = templates.get(prefix);
      if (!templateName) {
        throw new Error(`pairedFiles.js: no template ${prefix}.* in ${templateDir} for ${name}`);
      }
      return {
        description: name,
        vars: {
          ticket: toVar(ticketDir, name),
          transformedTicket: toVar(transformedTicketDir, name),
          template: toVar(templateDir, templateName),
        },
      };
    });
};