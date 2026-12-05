// Repeat the GTM Preview checklist on the live site in Chromium: pick a tire size, press Find My Size, Ctrl+click the
// Amazon and Walmart buttons, then list the dataLayer events and every GA4 event with its Measurement ID.
// Nothing reaches Google, Amazon Attribution or Walmart: Google measurement requests are answered locally (204) and
// recorded, store pages are blocked. Usage: node knkcar-migration/tools/gtm_click_test.js [https://knkcar.com/socks/]
const {chromium} = require('playwright');
const START = process.argv[2] || 'https://www.knkcar.com/socks/';
const GOOGLE_HIT = /^https:\/\/([a-z0-9-]+\.)*(google-analytics\.com|google\.com|doubleclick\.net|googleadservices\.com|googlesyndication\.com)\//;
const STORE = /^https?:\/\/([a-z0-9-]+\.)*(amazon\.com|walmart\.com|amzn\.to)\//;
(async () => {
  const b = await chromium.launch({proxy: {server: process.env.HTTPS_PROXY || process.env.https_proxy}});
  const c = await b.newContext({viewport: {width: 1440, height: 900}});
  const hits = [], seen = [], storeTabs = [];
  await c.route(GOOGLE_HIT, async r => { hits.push({url: r.request().url(), body: r.request().postData() || ''}); await r.fulfill({status: 204, body: ''}); });
  await c.route(STORE, r => { storeTabs.push(r.request().url()); return r.abort(); });
  c.on('request', q => { if (GOOGLE_HIT.test(q.url())) seen.push(q.url()); });
  let pg = null;
  c.on('page', p => { if (pg && p !== pg) setTimeout(() => p.close().catch(() => {}), 1500); });
  pg = await c.newPage();
  const resp = await pg.goto(START, {waitUntil: 'networkidle', timeout: 90000});
  console.log('opened', START, '-> landed on', pg.url(), '| status', resp.status(), '| redirects:', (() => { let n = 0, q = resp.request(); while (q.redirectedFrom()) { n++; q = q.redirectedFrom(); } return n; })());
  await pg.waitForTimeout(2500);
  const sf = pg.locator('.knk-sf').first();
  for (const [id, v] of [['mw', '205'], ['mar', '55'], ['mrim', '16']]) await pg.selectOption(`#knk-sf-0-${id}`, v);
  await sf.locator('.knk-sf__go').click();
  await sf.locator('.knk-buy__btn--amazon').waitFor();
  console.log('size finder result:', (await sf.locator('.knk-sf__scale .is-on').textContent()), '| buttons:', await sf.locator('.knk-buy a').evaluateAll(as => as.map(a => `${a.className} -> ${a.host}${a.pathname.slice(0, 40)}`).join(' ; ')));
  await pg.waitForTimeout(1500);
  await sf.locator('.knk-buy__btn--amazon').click({modifiers: ['Control']});
  await pg.waitForTimeout(1500);
  await sf.locator('.knk-buy__btn--walmart').click({modifiers: ['Control']});
  await pg.waitForTimeout(6000);
  const dl = await pg.evaluate(() => {
    const out = [];
    for (const e of window.dataLayer) {
      if (e && e.event) out.push(e.event + (e.event === 'gtm.click' ? ` classes="${e['gtm.elementClasses']}" url=${String(e['gtm.elementUrl']).slice(0, 60)}` : ''));
      else if (e && e.length !== undefined && typeof e[0] === 'string') out.push(`gtag(${e[0]}, ${typeof e[1] === 'string' ? e[1] : (e[1] instanceof Date ? 'date' : JSON.stringify(e[1]))})`);
    }
    return out;
  });
  console.log('\ndataLayer (what Tag Assistant lists on the left):'); dl.forEach(x => console.log('  ', x));
  await pg.goto('about:blank'); await new Promise(r => setTimeout(r, 2000)); // page hide flushes queued GA events
  console.log('\nstore tabs opened (blocked here, never loaded):'); storeTabs.forEach(u => console.log('  ', u.slice(0, 110)));
  console.log('\nGoogle requests seen:', seen.length, '| answered locally (not sent to Google):', hits.length);
  const rows = [];
  for (const h of hits) {
    const u = new URL(h.url), base = Object.fromEntries(u.searchParams);
    const lines = h.body.trim() ? h.body.trim().split('\n') : [''];
    for (const ln of lines) {
      const p = {...base, ...Object.fromEntries(new URLSearchParams(ln))};
      rows.push({host: u.host + u.pathname, tid: p.tid || '-', en: (p.en || '-') + (p.en === 'page_view' ? ` [${(p.dl || '').replace('https://', '').slice(0, 110)}]` : ''), s: p._s || '', c: p._c || "", ep: Object.entries(p).filter(([k]) => k.startsWith('ep.') || k.startsWith('epn.')).map(([k, v]) => `${k.replace(/^epn?\./, '')}=${v.slice(0, 70)}`).join(' ')});
    }
  }
  console.log('\nGA4 events (host | Measurement ID | event | hit no | parameters):');
  rows.forEach(r => console.log(`  ${r.host} | ${r.tid} | ${r.en} | _s=${r.s}${r.c ? " _c=" + r.c : ""} | ${r.ep}`));
  const ids = [...new Set(rows.map(r => r.tid))];
  console.log('\nMeasurement IDs used:', ids.join(', '));
  const main = rows.filter(r => /(^|\.)analytics\.google\.com\/|google-analytics\.com\//.test(r.host)); // signals copies go to www.google.com or stats.g.doubleclick.net
  const count = {}; main.forEach(r => count[r.en] = (count[r.en] || 0) + 1);
  console.log('events to GA4 (without the Google signals copies):', JSON.stringify(count));
  console.log('cookies:', (await c.cookies('https://knkcar.com')).map(k => k.name).join(', '));
  await b.close();
})();
