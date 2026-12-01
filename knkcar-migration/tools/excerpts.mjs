import fs from 'fs'; import * as m from './wpmcp.mjs';
const S=new URL('..', import.meta.url).pathname.replace(/\/$/, '');
const ex=JSON.parse(fs.readFileSync(S+'/build/excerpts.json')); await m.open();
for(const [id,text] of Object.entries(ex)){ const r=await m.call('hostinger-ai-execute-ability',{name:'hostinger-ai/pages-update',parameters:{id:+id,excerpt:text}});
 const t=r.result?.content?.[0]?.text||''; let ok=false; try{ok=!!JSON.parse(t).result.id}catch{}; console.log(id, ok?'ok':t.slice(0,150)); }
