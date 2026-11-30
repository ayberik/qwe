import sys,re,json
from bs4 import BeautifulSoup
def walk(el,out,depth=0):
    from bs4 import NavigableString,Tag
    for c in el.children:
        if isinstance(c,NavigableString):
            continue
        if c.name in ('script','style','noscript','svg'): continue
        if c.name in ('h1','h2','h3','h4','h5','h6','p','li','button','label'):
            t=' '.join(c.get_text(' ',strip=True).split())
            if t: out.append(f"{c.name.upper()}: {t}")
            for a in c.find_all('a',href=True): out.append(f"   LINK[{a.get_text(strip=True)}] -> {a['href']}")
            continue
        if c.name=='a' and c.get('href'):
            t=' '.join(c.get_text(' ',strip=True).split())
            imgs=c.find_all('img')
            if t or not imgs: out.append(f"A[{t}] -> {c['href']}")
        if c.name=='img':
            src=c.get('src','');
            src=re.sub(r'/cdn-cgi/image/[^/]+/','/',src)
            out.append(f"IMG: {src} alt={c.get('alt','')!r}"); continue
        if c.name in ('iframe','video','source','input','textarea','select'):
            out.append(f"{c.name.upper()}: "+json.dumps({k:v for k,v in c.attrs.items() if k in('src','type','name','placeholder','title')}))
        if c.name=='section' or (c.name in('header','footer')):
            out.append(f"\n===== {c.name} id={c.get('id')} class={' '.join(c.get('class',[]))[:60]}")
        walk(c,out,depth+1)
for f in sys.argv[1:]:
    s=BeautifulSoup(open(f).read(),'lxml')
    out=[]; walk(s.body,out)
    md=s.find('meta',attrs={'name':'description'})
    print(f"######## {f}  TITLE={s.title.string if s.title else ''}  DESC={md['content'] if md else ''}")
    print('\n'.join(out))
