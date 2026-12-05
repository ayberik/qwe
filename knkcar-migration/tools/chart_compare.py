"""Compare the owner's Amazon size charts with the size finder rule and the site's tire size lists.
Usage: python3 -I tools/chart_compare.py <ocr_dir> <find-your-size.html>
  <ocr_dir>/<M|L|XL|XXL|3XL|4XL>.json come from tools/chart_ocr.py (one per chart image);
  <find-your-size.html> is the rendered https://knkcar.com/find-your-size/ page (its "Tire Size Compatibility List").
Writes <ocr_dir>/compare.json. The size limits are the ones in knk_sf_data() (mu-plugin)."""
import json, re, sys, math, html, collections
OCR, FYS = sys.argv[1], sys.argv[2]
ORDER = ['XS', 'S', 'M', 'L', 'XL', 'XXL', '3XL', '4XL']
MINS = [('XS', 1619.3), ('S', 1719.85), ('M', 1880.1), ('L', 2019.85), ('XL', 2169.9), ('XXL', 2322.45), ('3XL', 2460.05), ('4XL', 2669.9)]
MAX = 2859.95
def circ(t):
    m = re.fullmatch(r'(\d{3})/(\d{2})R(\d{2})', t)
    if m: w, a, r = map(int, m.groups()); return math.pi * (r * 25.4 + 2 * w * a / 100)
    m = re.fullmatch(r'(\d{2}(?:\.\d)?)x(\d{1,2}\.\d{2})R(\d{2})', t)
    if m: return math.pi * float(m.group(1)) * 25.4
    return None
def finder(t):
    c = circ(t)
    if c is None: return 'n/a'
    if c < MINS[0][1] or c >= MAX: return 'none'
    return [s for s, mn in MINS if c >= mn][-1]
charts = {}
for s in ['M', 'L', 'XL', 'XXL', '3XL', '4XL']:
    d = json.load(open(f'{OCR}/{s}.json'))
    extra = [u[2] for u in d['unread'] if re.fullmatch(r'\d{2}\.\dx\d{1,2}\.\d{2}R\d{2}', u[2])]
    charts[s] = d['sizes'] + extra
# site lists (Find Your Size page toggles)
page = open(FYS, encoding='utf-8').read()
NAMES = {'Medium': 'M', 'Large': 'L', 'X-Large': 'XL', 'XX-Large': 'XXL', '3X-Large': '3XL', '4X-Large': '4XL'}
site = {}
for m in re.finditer(r'Tire Sizes for ([\w-]+) Size Snow Socks</h4><div class="et_pb_toggle_content[^>]*><p>(.*?)</p>', page, re.S):
    site[NAMES[m.group(1)]] = [x.strip() for x in html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).rstrip('.').split(',') if x.strip()]
rep = {'charts': {}, 'site': {}}
print('NEW CHARTS vs SIZE FINDER')
allc = collections.defaultdict(list)
for s, lst in charts.items():
    dup = [t for t, n in collections.Counter(lst).items() if n > 1]
    res = collections.Counter(); diff = collections.defaultdict(list)
    for t in dict.fromkeys(lst):
        allc[t].append(s); f = finder(t); res['same' if f == s else ('n/a' if f == 'n/a' else 'diff')] += 1
        if f not in (s, 'n/a'): diff[f].append(t)
    print(f'  {s:4} {len(set(lst)):3} tires | finder agrees {res["same"]:3} | finder says another size {res["diff"]:3} | not comparable {res["n/a"]} | listed twice in this chart: {dup}')
    for f in ORDER + ['none']:
        if diff.get(f): print(f'        finder says {f:4} for {len(diff[f]):2}: {", ".join(diff[f][:8])}{" ..." if len(diff[f]) > 8 else ""}')
    rep['charts'][s] = {'n': len(set(lst)), 'agree': res['same'], 'diff': {k: v for k, v in diff.items()}, 'dup': dup}
multi = {t: v for t, v in allc.items() if len(v) > 1}
print(f'\n  tires listed in two or more new charts: {len(multi)}', dict(list(multi.items())[:12]))
print('\nSITE LISTS (Find Your Size page) vs NEW CHARTS and FINDER')
for s in ['M', 'L', 'XL', 'XXL', '3XL', '4XL']:
    lst = site.get(s, []); ch = set(charts[s])
    notin = [t for t in lst if t not in ch]; where = collections.Counter(','.join(allc.get(t, ['none'])) for t in notin)
    fin = collections.Counter(finder(t) for t in lst)
    print(f'  {s:4} site list {len(lst):3} | also in new {s} chart {len(lst) - len(notin):3} | not in it {len(notin):3} (new chart puts them under: {dict(where)}) | new chart has {len(ch - set(lst))} tires the site list lacks | finder on site list: {dict(fin)}')
json.dump({'charts': charts, 'site': site, 'multi': multi}, open(f'{OCR}/compare.json', 'w'), indent=1)
