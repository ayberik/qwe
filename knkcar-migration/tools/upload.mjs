import fs from 'fs'; import * as m from './wpmcp.mjs';
const S=new URL('..', import.meta.url).pathname.replace(/\/$/, '');
const urls=fs.readFileSync(S+'/build/images.txt','utf8').trim().split('\n');
const mapF=S+'/build/media-map.json'; const map=fs.existsSync(mapF)?JSON.parse(fs.readFileSync(mapF)):{};
await m.open();
for(const url of urls){ if(map[url]) continue;
  const base=url.split('/').pop(); const ext=base.split('.').pop(); const clean=base.replace(/-[A-Za-z0-9]{16}\.[a-z]+$/,'').replace(/--+/g,'-');
  const title=clean.replace(/-min$/,'').replace(/[-_]+/g,' ').trim();
  const r=await m.call('hostinger-ai-execute-ability',{name:'hostinger-ai/media-upload-from-url',parameters:{url,filename:`knk-${clean}.${ext}`,title}});
  let t=r.result?.content?.[0]?.text; let d; try{d=JSON.parse(t)}catch{d=null}
  const v=d?.result??d; const id=v?.id??v?.data?.id; const src=v?.source_url??v?.url??v?.data?.source_url;
  if(!id){console.log('FAIL',base,String(t).slice(0,200)); continue;}
  map[url]={id,src}; fs.writeFileSync(mapF,JSON.stringify(map,null,1)); console.log('ok',id,clean);
}
console.log('done',Object.keys(map).length,'/',urls.length);
