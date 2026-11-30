import fs from 'fs';
const S=new URL('..', import.meta.url).pathname.replace(/\/$/, '');
const j=JSON.parse(fs.readFileSync(S+'/jwt.json')); const {token,mcp_url:url}=j.data??j;
let session=null,id=0;
function parse(t,i){ if(t.trimStart().startsWith('{')) return JSON.parse(t); for(const l of t.split('\n')){ if(!l.startsWith('data:'))continue; try{const m=JSON.parse(l.slice(5)); if(m.id===i) return m;}catch{} } throw new Error('no reply: '+t.slice(0,300)); }
export async function send(method,params,notify=false){ const msg=notify?{jsonrpc:'2.0',method,params}:{jsonrpc:'2.0',id:++id,method,params};
 const r=await fetch(url,{method:'POST',headers:{'content-type':'application/json',accept:'application/json, text/event-stream','X-Hostinger-JWT-Token':token,...(session?{'Mcp-Session-Id':session}:{})},body:JSON.stringify(msg)});
 if(r.headers.get('mcp-session-id')) session=r.headers.get('mcp-session-id'); const t=await r.text(); if(notify) return; if(!r.ok) throw new Error(r.status+' '+t.slice(0,300)); return parse(t,msg.id); }
export async function open(){ await send('initialize',{protocolVersion:'2025-06-18',capabilities:{},clientInfo:{name:'migrator',version:'1'}}); await send('notifications/initialized',{},true); }
export async function call(name,args){ const r=await send('tools/call',{name,arguments:args}); return r; }
if(process.argv[2]==='list'){ await open(); const r=await send('tools/list',{}); for(const t of r.result.tools) console.log('TOOL',t.name,'::',(t.description||'').slice(0,200).replace(/\n/g,' ')); }
if(process.argv[2]==='call'){ await open(); const r=await call(process.argv[3],JSON.parse(process.argv[4]||'{}')); console.log(JSON.stringify(r.result??r,null,1).slice(0,+(process.argv[5]||6000))); }
