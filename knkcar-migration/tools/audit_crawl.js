const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||process.env.https_proxy}});
const base='https://frank-lightpink-okapi-62.hostingersite.com'; const out=process.argv[2];
const pages=['/','/floor-mats/','/snow-socks/','/bike-rack/','/contact-us/','/find-your-size/','/privacy-policy/','/this-page-does-not-exist-xyz/'];
const ctx=await b.newContext({viewport:{width:1366,height:900}}); const res={};
for(const p of pages){const pg=await ctx.newPage(); const reqs=[];
 pg.on('response',async r=>{try{const h=r.headers(); reqs.push({url:r.url(),status:r.status(),type:r.request().resourceType(),len:+(h['content-length']||0)})}catch(e){}});
 const resp=await pg.goto(base+p+'?nc='+Date.now(),{waitUntil:'networkidle',timeout:90000}).catch(e=>null);
 await pg.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,120));}});
 await pg.waitForTimeout(1500);
 const info=await pg.evaluate(()=>({
  title:document.title,
  status:null,
  h1:[...document.querySelectorAll('h1')].map(e=>e.innerText.trim()),
  headings:[...document.querySelectorAll('h1,h2,h3')].map(e=>e.tagName+': '+e.innerText.trim().slice(0,70)),
  links:[...document.querySelectorAll('a[href]')].map(a=>({href:a.href,text:(a.innerText||a.getAttribute('aria-label')||a.title||'').trim().slice(0,40),target:a.target})),
  imgs:[...document.querySelectorAll('img')].map(i=>({src:i.currentSrc||i.src,alt:i.getAttribute('alt'),w:i.naturalWidth,dw:i.clientWidth,loading:i.loading})),
  iframes:[...document.querySelectorAll('iframe')].map(f=>f.src||f.dataset.src),
  gtag:!!document.querySelector('script[src*="googletagmanager.com/gtag/js?id=G-92FV7FDJ3C"]'),
  ids:[...document.querySelectorAll('[id]')].map(e=>e.id),
  text:document.body.innerText
 }));
 info.status=resp?resp.status():null; info.reqs=reqs; res[p]=info; await pg.close();}
require('fs').writeFileSync(out+'/crawl.json',JSON.stringify(res));
for(const [p,i] of Object.entries(res)) console.log(p,'status',i.status,'| h1:',JSON.stringify(i.h1),'| links',i.links.length,'imgs',i.imgs.length,'iframes',i.iframes.length,'gtag',i.gtag,'| reqs',i.reqs.length);
await b.close();})();
