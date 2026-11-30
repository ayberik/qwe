import fs from 'fs'; import * as m from './wpmcp.mjs';
await m.open();
const r=await m.call('hostinger-ai-execute-ability',{name:'hostinger-ai/'+process.argv[2],parameters:JSON.parse(fs.readFileSync(process.argv[3]))});
console.log((r.result?.content?.[0]?.text??JSON.stringify(r)).slice(0,+(process.argv[4]||3000)));
