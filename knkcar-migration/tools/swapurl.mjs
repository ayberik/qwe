// Replace URLs (or any exact strings) in the live content of pages, without regenerating them.
// Reads each page with context=edit, replaces every occurrence, and saves only pages that change.
// Usage: node tools/swapurl.mjs [--dry] <pairs.json> <page id>...
//   pairs.json: [["old string", "new string"], ...]
// Prints the number of replacements per page. Saving a page also clears Divi's CSS cache for it.
import fs from 'fs'; import * as m from './wpmcp.mjs';
const args = process.argv.slice(2);
const dry = args[0] === '--dry'; if (dry) args.shift();
const pairs = JSON.parse(fs.readFileSync(args.shift()));
const ex = async (name, parameters) => {
  const r = await m.call('hostinger-ai-execute-ability', { name: 'hostinger-ai/' + name, parameters });
  const t = r.result?.content?.[0]?.text; try { return JSON.parse(t).result; } catch { throw new Error(name + ': ' + String(t).slice(0, 300)); }
};
await m.open();
for (const id of args.map(Number)) {
  const page = await ex('pages-get', { id, context: 'edit' });
  let c = page.content?.raw ?? '';
  const counts = pairs.map(([a, b]) => { const n = c.split(a).length - 1; c = c.split(a).join(b); return n; });
  const total = counts.reduce((s, n) => s + n, 0);
  if (!total) { console.log(id, page.slug, 'no match'); continue; }
  if (dry) { console.log(id, page.slug, 'would replace', counts.join('+')); continue; }
  const saved = await ex('pages-update', { id, content: c });
  const raw = saved.content?.raw ?? '';
  const left = pairs.reduce((s, [a]) => s + (raw.split(a).length - 1), 0);
  console.log(id, page.slug, 'replaced', counts.join('+'), '| old strings left:', left, '| modified', saved.modified);
}
