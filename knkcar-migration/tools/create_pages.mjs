import fs from 'fs'; import * as m from './wpmcp.mjs';
const S=new URL('..', import.meta.url).pathname.replace(/\/$/, '');
const idsF=S+'/build/page-ids.json'; const ids=fs.existsSync(idsF)?JSON.parse(fs.readFileSync(idsF)):{};
await m.open();
for(const slug of process.argv.slice(2)){
  const p=JSON.parse(fs.readFileSync(`${S}/build/${slug}.json`));
  const params={title:p.title,slug:p.slug,status:'publish',content:p.content,comment_status:'closed'}; if(p.featured) params.featured_media=p.featured;
  const name=ids[slug]?'pages-update':'pages-create'; if(ids[slug]) params.id=ids[slug];
  const r=await m.call('hostinger-ai-execute-ability',{name:'hostinger-ai/'+name,parameters:params});
  const t=r.result?.content?.[0]?.text; let d; try{d=JSON.parse(t).result}catch{console.log('ERR',slug,String(t).slice(0,300));continue}
  ids[slug]=d.id; fs.writeFileSync(idsF,JSON.stringify(ids,null,1));
  const raw=d.content?.raw??''; console.log(name,slug,d.id,d.slug,d.link,'rawlen',raw.length,'vs',p.content.length, raw.includes('wp:divi/placeholder'));
}
