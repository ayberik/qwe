const {chromium,devices}=require('playwright');
(async()=>{const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||process.env.https_proxy}});
const m=await b.newContext({...devices['iPhone 13']}); const out=process.argv[2];
for(const p of process.argv.slice(3)){const pg=await m.newPage(); await pg.goto('https://frank-lightpink-okapi-62.hostingersite.com'+p+'?nc='+Date.now(),{waitUntil:'networkidle',timeout:60000}).catch(()=>{});
 await pg.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,100));}window.scrollTo(0,0)}); await pg.waitForTimeout(1000);
 const n=p.replace(/\W/g,'')||'home'; await pg.screenshot({path:`${out}/mf-${n}.png`,fullPage:true}); const ov=await pg.evaluate(()=>document.documentElement.scrollWidth>window.innerWidth+2); console.log(n,'height',await pg.evaluate(()=>document.body.scrollHeight),'h-overflow',ov); await pg.close();}
await b.close();})();
