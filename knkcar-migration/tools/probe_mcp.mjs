const url=process.argv[2]; let session=null, id=0;
function parse(t,i){ if(t.trimStart().startsWith('{')) return JSON.parse(t); for(const l of t.split('\n')){ if(!l.startsWith('data:')) continue; try{const m=JSON.parse(l.slice(5)); if(m.id===i) return m;}catch{} } return {raw:t.slice(0,400)}; }
async function send(method,params,notify=false){ const msg=notify?{jsonrpc:'2.0',method,params}:{jsonrpc:'2.0',id:++id,method,params};
  const r=await fetch(url,{method:'POST',headers:{'content-type':'application/json',accept:'application/json, text/event-stream',...(session?{'Mcp-Session-Id':session}:{})},body:JSON.stringify(msg)});
  if(r.headers.get('mcp-session-id')) session=r.headers.get('mcp-session-id'); const t=await r.text(); if(notify) return {status:r.status}; return {status:r.status, body:parse(t,msg.id)}; }
const init=await send('initialize',{protocolVersion:'2025-06-18',capabilities:{},clientInfo:{name:'knk-probe',version:'1'}});
console.log('initialize',init.status, JSON.stringify(init.body).slice(0,700));
await send('notifications/initialized',{},true);
const tl=await send('tools/list',{}); console.log('tools/list',tl.status);
for(const t of (tl.body?.result?.tools||[])) console.log('  TOOL',t.name,'::',(t.description||'').slice(0,160).replace(/\n/g,' '));
if(!tl.body?.result) console.log(JSON.stringify(tl.body).slice(0,500));
