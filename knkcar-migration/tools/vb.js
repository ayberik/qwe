const {chromium,devices}=require('playwright');
(async()=>{const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||process.env.https_proxy}});
const out=process.argv[2], login=process.argv[3], base='https://frank-lightpink-okapi-62.hostingersite.com';
// mobile
const m=await b.newContext({...devices['iPhone 13']}); const mp=await m.newPage();
for(const p of ['/','/snow-socks/']){await mp.goto(base+p,{waitUntil:'networkidle',timeout:60000}).catch(()=>{}); await mp.waitForTimeout(1500); await mp.screenshot({path:`${out}/m-${p.replace(/\W/g,'')||'home'}.png`,fullPage:false}); await mp.evaluate(()=>window.scrollTo(0,900)); await mp.waitForTimeout(800); await mp.screenshot({path:`${out}/m2-${p.replace(/\W/g,'')||'home'}.png`});}
await m.close();
// visual builder
const ctx=await b.newContext({viewport:{width:1440,height:900}}); const pg=await ctx.newPage();
const errs=[]; pg.on('pageerror',e=>errs.push(e.message.slice(0,200)));
await pg.goto('https://'+login,{waitUntil:'domcontentloaded',timeout:60000}).catch(e=>console.log('login nav',e.message.slice(0,80)));
await pg.waitForTimeout(4000); console.log('after login url:',pg.url().slice(0,90));
await pg.goto(base+'/floor-mats/?et_fb=1&PageSpeed=off',{waitUntil:'domcontentloaded',timeout:90000}).catch(e=>console.log('vb nav',e.message.slice(0,80)));
await pg.waitForTimeout(45000);
await pg.screenshot({path:`${out}/vb-floormats.png`});
const info=await pg.evaluate(()=>{const f=document.querySelector('iframe#et-vb-app-frame, iframe[name="et-vb-app-frame"], iframe'); let inner=null; try{const d=f&&f.contentDocument; inner=d?{modules:d.querySelectorAll('.et_pb_module').length, sections:d.querySelectorAll('.et_pb_section').length, text:(d.body.innerText||'').slice(0,300)}:null}catch(e){inner='x:'+e.message}; return {title:document.title, iframes:document.querySelectorAll('iframe').length, inner, bodyText:document.body.innerText.slice(0,400)}});
console.log(JSON.stringify(info).slice(0,1500)); console.log('errors:',errs.slice(0,5));
await b.close();})();
