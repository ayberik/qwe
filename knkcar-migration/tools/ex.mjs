import * as m from './wpmcp.mjs';
await m.open();
const [name,params,lim]=[process.argv[2],JSON.parse(process.argv[3]||'{}'),+(process.argv[4]||4000)];
const r=await m.call('hostinger-ai-execute-ability',{name:'hostinger-ai/'+name,parameters:params});
console.log((r.result?.content?.[0]?.text??JSON.stringify(r)).slice(0,lim));
