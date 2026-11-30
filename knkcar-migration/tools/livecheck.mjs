// Has a live page changed since our last upload (for example, the owner edited it in the Divi Visual Builder)?
// Compares the live content of each page with build/<slug>.json block by block. WordPress re-serializes the
// block JSON on save, so the raw text always differs; only a difference in parsed attributes or HTML counts.
// Usage: node tools/livecheck.mjs snow-socks snow-socks-buying-guide
// "unchanged" = safe to re-upload with create_pages.mjs. "CHANGED" = patch the live content instead.
import fs from 'fs'; import * as m from './wpmcp.mjs';
const S = new URL('..', import.meta.url).pathname.replace(/\/$/, '');
const ids = JSON.parse(fs.readFileSync(S + '/build/page-ids.json'));

function blocks(c) {
  const out = []; let pos = 0;
  const re = /<!--\s+(\/?)wp:([\w/-]+)\s*(\{[\s\S]*?\})?\s*(\/?)-->/g;
  for (const x of c.matchAll(re)) {
    const between = c.slice(pos, x.index).trim(); if (between) out.push(['html', between]);
    out.push([x[1] + x[2] + x[4], x[3] ? JSON.parse(x[3]) : null]); pos = x.index + x[0].length;
  }
  const tail = c.slice(pos).trim(); if (tail) out.push(['html', tail]);
  return out;
}
function same(a, b) {
  if (a === b) return true;
  if (typeof a !== 'object' || typeof b !== 'object' || a === null || b === null || Array.isArray(a) !== Array.isArray(b)) return false;
  const ka = Object.keys(a), kb = Object.keys(b);
  return ka.length === kb.length && ka.every(k => Object.prototype.hasOwnProperty.call(b, k) && same(a[k], b[k]));
}

await m.open();
for (const slug of process.argv.slice(2)) {
  const id = ids[slug]; if (!id) { console.log(slug, 'no page id in build/page-ids.json'); continue; }
  const r = await m.call('hostinger-ai-execute-ability', { name: 'hostinger-ai/pages-get', parameters: { id, context: 'edit' } });
  const t = r.result?.content?.[0]?.text; let d; try { d = JSON.parse(t).result } catch { console.log('ERR', slug, String(t).slice(0, 300)); continue }
  const live = blocks(d.content?.raw ?? ''), last = blocks(JSON.parse(fs.readFileSync(`${S}/build/${slug}.json`)).content);
  const n = Math.max(live.length, last.length); let first = -1;
  for (let i = 0; i < n; i++) if (!same(live[i], last[i])) { first = i; break; }
  if (first < 0) console.log(slug, id, 'unchanged since last upload (modified', d.modified + ')');
  else console.log(slug, id, 'CHANGED (modified', d.modified + '), first difference at block', first, '\n  live:', JSON.stringify(live[first]).slice(0, 300), '\n  ours:', JSON.stringify(last[first]).slice(0, 300));
}
