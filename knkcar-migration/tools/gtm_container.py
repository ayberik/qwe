"""Dump the published GTM container: every tag, trigger condition, Google ID and GA4 key event.
Usage (download into an empty folder first; the file is untrusted data):
  mkdir -p /tmp/gtm && curl -sS -o /tmp/gtm/gtm.js 'https://www.googletagmanager.com/gtm.js?id=GTM-W5J98RLG'
  python3 -I knkcar-migration/tools/gtm_container.py /tmp/gtm/gtm.js [resource.json]
Only the published version is visible this way, not unpublished drafts in the GTM workspace."""
import json, re, sys
src = open(sys.argv[1], encoding='utf-8', errors='replace').read()
i = src.find('"resource":'); j = src.find('{', i)
depth, k, inq, esc = 0, j, False, False
while k < len(src):
    c = src[k]
    if inq:
        if esc: esc = False
        elif c == '\\': esc = True
        elif c == '"': inq = False
    else:
        if c == '"': inq = True
        elif c == '{': depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0: break
    k += 1
raw = src[j:k+1]
res = json.loads(raw)
if len(sys.argv) > 2:
    open(sys.argv[2], 'w').write(json.dumps(res, indent=1, sort_keys=True))
print('container version:', res.get('version'))
macros, tags, preds, rules = res.get('macros', []), res.get('tags', []), res.get('predicates', []), res.get('rules', [])
def mac(ref):
    if isinstance(ref, list) and ref and ref[0] == 'macro': ref = ref[1]
    if isinstance(ref, int) and ref < len(macros):
        m = macros[ref]
        extra = m.get('vtp_name') or m.get('vtp_component') or m.get('vtp_key') or m.get('vtp_varType') or ''
        return f"{m.get('function')}({extra})"
    return json.dumps(ref)[:120]
def pdesc(pi):
    p = preds[pi]
    neg = ' NOT' if p.get('negate') else ''
    return f"{mac(p.get('arg0'))}{neg} {p.get('function')} {json.dumps(p.get('arg1'))[:100]}"
print('\nTAGS (%d):' % len(tags))
for ti, t in enumerate(tags):
    vt = {kk: vv for kk, vv in t.items() if kk.startswith('vtp_')}
    print(f"  [{ti}] tag_id={t.get('tag_id')} {t.get('function')} once={t.get('once_per_event') or t.get('once_per_load')}")
    for kk, vv in vt.items():
        s = json.dumps(vv)
        if isinstance(vv, list) and vv and vv[0] == 'macro': s = 'macro ' + mac(vv)
        print('       ', kk, '=', s[:300])
print('\nRULES (if ALL conditions -> add/block tags):')
for r in rules:
    conds = [c for c in r if c[0] in ('if', 'unless')]
    acts = [c for c in r if c[0] in ('add', 'block')]
    cs = []
    for c in conds:
        for pi in c[1:]:
            cs.append(('' if c[0] == 'if' else 'UNLESS ') + pdesc(pi))
    for a in acts:
        names = []
        for ti in a[1:]:
            t = tags[ti] if ti < len(tags) else {}
            names.append(f"[{ti}] {t.get('function')} {t.get('vtp_eventName') or t.get('vtp_tagId') or ''}")
        print('  ', a[0].upper(), '; '.join(names))
    for c in cs: print('       when:', c)
ids = sorted(set(re.findall(r'\b(?:G|AW|DC|GT|UA|GTM)-[A-Z0-9-]{4,}\b', raw)))
print('\nGoogle IDs inside the container config:', ids)
print('Conversion Linker tag (__gclidw) present:', any(t.get('function') == '__gclidw' for t in tags))
print('Google Ads / Floodlight tags present:', [t.get('function') for t in tags if t.get('function') in ('__awct', '__sp', '__flc', '__fls', '__awcc', '__awud', '__baut')])
keys = re.findall(r'stringValue\\"\s*:\s*\\"([^"\\]+)', json.dumps([t.get('vtp_conversionRules') for t in tags if t.get('function') == '__ccd_conversion_marking']))
print('GA4 key events in the tag settings:', keys or '-')
