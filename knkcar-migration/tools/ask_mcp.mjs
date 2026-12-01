const url=process.argv[2], q=process.argv[3]; let session=null,id=0;
function parse(t,i){ if(t.trimStart().startsWith('{')) return JSON.parse(t); for(const l of t.split('\n')){ if(!l.startsWith('data:')) continue; try{const m=JSON.parse(l.slice(5)); if(m.id===i) return m;}catch{} } return {raw:t.slice(0,400)}; }
async function send(method,params,notify=false){ const msg=notify?{jsonrpc:'2.0',method,params}:{jsonrpc:'2.0',id:++id,method,params};
  const r=await fetch(url,{method:'POST',headers:{'content-type':'application/json',accept:'application/json, text/event-stream',...(session?{'Mcp-Session-Id':session}:{})},body:JSON.stringify(msg)});
  if(r.headers.get('mcp-session-id')) session=r.headers.get('mcp-session-id'); const t=await r.text(); return notify?null:parse(t,msg.id); }
await send('initialize',{protocolVersion:'2025-06-18',capabilities:{},clientInfo:{name:'knk-probe',version:'1'}}); await send('notifications/initialized',{},true);
const tl=await send('tools/list',{}); const tool=tl.result.tools[0]; console.log('ask schema:',JSON.stringify(tool.inputSchema));
const key=Object.keys(tool.inputSchema.properties||{})[0]||'query';
const r=await send('tools/call',{name:tool.name,arguments:{[key]:q}});
console.log(JSON.stringify(r.result?.content?.map(c=>c.text)||r).slice(0,1200));
