import sys,re,json,os
from bs4 import BeautifulSoup
def clean_html(el):
    for t in el.find_all(True):
        for a in list(t.attrs):
            if a not in ('href','target','rel'): del t.attrs[a]
    h=el.decode_contents()
    h=re.sub(r'</?span>','',h)
    h=re.sub(r'<strong>\s*</strong>','',h)
    h=re.sub(r'<(b|strong)>(<strong>)?','<strong>',h); h=re.sub(r'(</strong>)?</strong>','</strong>',h)
    h=re.sub(r'<p>\s*</p>','',h)
    return re.sub(r'\s+',' ',h).strip()
out={}
for f in sys.argv[1:]:
    name=os.path.basename(f)[:-5]; s=BeautifulSoup(open(f).read(),'lxml'); secs=[]
    for sec in s.select('main section, body section'):
        if sec.get('id') is None: continue
        bgm=re.search(r'--v[0-9a-f]+:(rgb\([^)]*\)|#[0-9a-f]+)',str(sec.select_one('.block-background') or ''))
        els=[]
        for el in sec.select('.layout-element'):
            st=el.get('style','')
            gr=re.search(r'--grid-row:(\d+)/(\d+)',st); gc=re.search(r'--grid-column:(\d+)/(\d+)',st)
            if not gr: continue
            e={'r':int(gr.group(1)),'r2':int(gr.group(2)),'c':int(gc.group(1)),'c2':int(gc.group(2))}
            tb=el.select_one('.text-box')
            img=el.select_one('img:not(.video__placeholder)')
            if el.select_one('.video__placeholder'):
                m=re.search(r'/vi/([^/]+)/',el.select_one('.video__placeholder')['src']); e.update(t='video',yt=m.group(1))
            elif tb: e.update(t='text',html=clean_html(tb))
            elif el.select_one('form'):
                e.update(t='form')
            elif img:
                src=re.sub(r'/cdn-cgi/image/[^/]+/','/',img['src']); a=el.select_one('a[href]')
                e.update(t='img',src=src,alt=img.get('alt',''),link=a['href'] if a else None)
            elif el.select_one('a[href]'):
                a=el.select_one('a[href]'); e.update(t='btn',text=a.get_text(strip=True),href=a['href'])
            elif el.select_one('.grid-embed'): e.update(t='embed')
            elif el.select_one('.social-icons, [class*=social]'):
                e.update(t='social',links=[a['href'] for a in el.select('a[href]')])
            else: e.update(t='other',cls=' '.join(el.select_one('*').get('class',[])) if el.select_one('*') else '')
            els.append(e)
        els.sort(key=lambda e:(e['r'],e['c']))
        secs.append({'id':sec['id'],'bg':bgm.group(1) if bgm else None,'els':els})
    out[name]=secs
json.dump(out,open('structure.json','w'),indent=1,ensure_ascii=False)
for n,secs in out.items():
    print('#####',n)
    for sc in secs:
        print(' == sec',sc['id'],sc['bg'],len(sc['els']))
        for e in sc['els']:
            d={k:v for k,v in e.items() if k not in('r','r2','c','c2')}
            if 'html' in d: d['html']=d['html'][:90]
            if 'src' in d: d['src']=d['src'].split('/')[-1][:40]
            print(f"   r{e['r']}-{e['r2']} c{e['c']}-{e['c2']}",d)
