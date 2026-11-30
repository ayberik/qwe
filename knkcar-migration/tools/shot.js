const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||process.env.https_proxy}});
const ctx=await b.newContext({viewport:{width:1366,height:900},ignoreHTTPSErrors:false});
const out=process.argv[2]; const base=process.argv[3];
for(const p of process.argv.slice(4)){const pg=await ctx.newPage(); try{await pg.goto(base+p,{waitUntil:'networkidle',timeout:60000});}catch(e){console.log('warn',p,e.message.slice(0,80))}
 await pg.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,150));}window.scrollTo(0,0)});
 await pg.waitForTimeout(1500); const n=(p.replace(/\W/g,'')||'home'); await pg.screenshot({path:`${out}/${n}.png`,fullPage:true});
 const st=await pg.evaluate(()=>{const g=e=>e?getComputedStyle(e):null;const r={};for(const s of ['body','h1','h3','h6','p','header','footer','a','button']){const c=g(document.querySelector(s));if(c)r[s]={font:c.fontFamily,size:c.fontSize,w:c.fontWeight,color:c.color,bg:c.backgroundColor}};r.height=document.body.scrollHeight;return r});
 console.log(n,JSON.stringify(st)); await pg.close();}
await b.close();})();
