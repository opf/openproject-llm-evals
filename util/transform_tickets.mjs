#!/usr/bin/env node
// Transform markdown files through a model using promptfoo's provider loading.
//
// Usage:
//   node transform-md.mjs \
//     --input docs \
//     --output .generated/inputs \
//     --prompt prompts/to-question.json \
//     --name question \
//     [--provider provider.json]
//
// --prompt   a chat messages array as JSON, either inline or as a path to a .json file:
//              [ { "role": "system", "content": "You rewrite docs." },
//                { "role": "user", "content": "Rewrite this:\n\n{{input_md}}" } ]
//            {{input_md}} may appear in any message (and in content blocks).
//            Plain text that is not a JSON array is sent as a single user message.
// --provider may be a path to a JSON file, an inline JSON object, or a plain
//            provider id. The JSON uses promptfoo's normal provider shape:
//              { "id": "anthropic:messages:claude-sonnet-4-5",
//                "config": { "temperature": 0, "showThinking": false } }
//            Defaults to anthropic:messages:claude-sonnet-4-5 with no config.
//
// Each docs/foo.md becomes <output>/foo_<name>.md

import { loadApiProvider } from 'promptfoo';
import { parseArgs } from 'node:util';
import fs from 'node:fs/promises';
import path from 'node:path';

const PLACEHOLDER = /\{\{\s*ticket\s*\}\}/g;
const HAS_PLACEHOLDER = /\{\{\s*ticket\s*\}\}/; // non-global, safe for .test()
const DEFAULT_PROVIDER_ID = 'anthropic:messages:claude-sonnet-5-5';

const { values: args } = parseArgs({
  options: {
    input: { type: 'string', short: 'i' },
    output: { type: 'string', short: 'o' },
    prompt: { type: 'string', short: 'p' },
    provider: { type: 'string' },
    help: { type: 'boolean', short: 'h' },
  },
});

function usage(msg) {
  if (msg) console.error(`Error: ${msg}\n`);
  console.error(
    'Usage: node transform-md.mjs --input <dir> --output <dir> --prompt <text|file> [--provider <json file|json|id>]',
  );
  process.exit(msg ? 1 : 0);
}

if (args.help) usage();
for (const key of ['input', 'output', 'prompt']) {
  if (!args[key]) usage(`--${key} is required`);
}

// Returns the file's contents if `value` is a path to an existing file, otherwise null.
async function readIfFile(value) {
  try {
    if ((await fs.stat(value)).isFile()) return await fs.readFile(value, 'utf8');
  } catch {
    // not a file
  }
  return null;
}

// Resolve --prompt into a chat messages array.
async function resolveMessages(value) {
  const fromFile = await readIfFile(value);
  const raw = fromFile ?? value;

  if (raw.trim().startsWith('[')) {
    let messages;
    try {
      messages = JSON.parse(raw);
    } catch (err) {
      usage(`--prompt looks like JSON but does not parse (${err.message})`);
    }
    const valid =
      Array.isArray(messages) &&
      messages.length > 0 &&
      messages.every((m) => m && typeof m.role === 'string' && m.content !== undefined);
    if (!valid) usage('--prompt must be a non-empty array of { "role": ..., "content": ... } messages');
    return messages;
  }

  // Plain text: wrap as a single user message (allow "\n" in shell-quoted literals).
  const text = fromFile ?? raw.replace(/\\n/g, '\n');
  return [{ role: 'user', content: text }];
}

// Apply fn to every string inside a JSON-like value (message content, content blocks, ...).
function mapStrings(value, fn) {
  if (typeof value === 'string') return fn(value);
  if (Array.isArray(value)) return value.map((v) => mapStrings(v, fn));
  if (value && typeof value === 'object') {
    return Object.fromEntries(Object.entries(value).map(([k, v]) => [k, mapStrings(v, fn)]));
  }
  return value;
}

// Resolve --provider into a promptfoo provider definition: { id, config, ... }.
async function resolveProvider(value) {
  if (!value) return { id: DEFAULT_PROVIDER_ID };

  const fromFile = await readIfFile(value);
  const raw = fromFile ?? value;

  // A plain id string (not a file, not JSON), e.g. "openai:gpt-4.1".
  if (fromFile === null && !raw.trim().startsWith('{')) return { id: raw.trim() };

  let def;
  try {
    def = JSON.parse(raw);
  } catch (err) {
    usage(`--provider is not valid JSON (${err.message})`);
  }
  if (!def || typeof def !== 'object' || Array.isArray(def)) {
    usage('--provider JSON must be an object like { "id": "...", "config": { ... } }');
  }
  if (typeof def.id !== 'string' || !def.id) {
    usage('--provider JSON needs a string "id" field');
  }
  return def;
}

const messagesTemplate = await resolveMessages(args.prompt);
if (!HAS_PLACEHOLDER.test(JSON.stringify(messagesTemplate))) {
  usage(`the prompt must contain the ${PLACEHOLDER} placeholder in at least one message`);
}

const providerDef = await resolveProvider(args.provider);
// Pass the whole definition as options so id, label, config etc. behave as in promptfooconfig.yaml.
const provider = await loadApiProvider(providerDef.id, { options: providerDef });
console.log(`Using provider: ${providerDef.label ?? providerDef.id}\n`);

const entries = await fs.readdir(args.input, { withFileTypes: true });
const files = entries.filter((e) => e.isFile() && e.name.endsWith('.md')).map((e) => e.name);
if (files.length === 0) {
  console.error(`No .md files found in ${args.input}`);
  process.exit(1);
}

await fs.mkdir(args.output, { recursive: true });

let failed = 0;
for (const file of files) {
  const inputMd = await fs.readFile(path.join(args.input, file), 'utf8');
  // Substitute into the parsed messages (not the raw JSON text), so quotes, newlines etc.
  // in the markdown are escaped correctly. Function replacer keeps "$" sequences literal.
  const messages = mapStrings(messagesTemplate, (str) => str.replace(PLACEHOLDER, () => inputMd));
  // promptfoo chat providers accept a JSON-encoded messages array as the prompt.
  const prompt = JSON.stringify(messages);
  const outName = path.basename(file)

  try {
    const { output, error } = await provider.callApi(prompt);
    if (error) throw new Error(error);
    const text = typeof output === 'string' ? output : JSON.stringify(output, null, 2);
    await fs.writeFile(path.join(args.output, outName), text);
    console.log(`✓ ${file}`);
  } catch (err) {
    failed++;
    console.error(`✗ ${file}: ${err.message ?? err}`);
  }
}

console.log(`\nDone: ${files.length - failed}/${files.length} succeeded.`);
process.exit(failed ? 1 : 0);
