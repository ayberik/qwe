import fs from 'fs'; import * as m from './wpmcp.mjs';
const S=new URL('..', import.meta.url).pathname.replace(/\/$/, '');
const ids=JSON.parse(fs.readFileSync(S+'/build/page-ids.json'));
await m.open();
const ex=async(n,p)=>{const r=await m.call('hostinger-ai-execute-ability',{name:'hostinger-ai/'+n,parameters:p}); return JSON.parse(r.result.content[0].text).result;};
const menu=await ex('menus-create',{name:'Main Menu',locations:['primary-menu']}); console.log('menu',menu.id, menu.locations);
const items=[['Home','home'],['Floor Mats','floor-mats'],['Snow Socks','snow-socks'],['Bike Racks','bike-rack'],['Contact Us','contact-us'],['Snow Socks Winter','snow-socks-winter']];
let order=1;
for(const [t,slug] of items){ const it=await ex('menu-items-create',{title:t,type:'post_type',object:'page',object_id:ids[slug],menus:menu.id,menu_order:order++,status:'publish'}); console.log(t, it.id ?? JSON.stringify(it).slice(0,200)); }
