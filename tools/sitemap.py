# Rebuilds sitemap.xml from the pages that exist. Keeps each page's old lastmod; new pages get today.
import os,re,datetime
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site'); U='https://civiclanding.com/'
TODAY=datetime.date.today().isoformat()
old=dict(re.findall(r'<loc>(.*?)</loc><lastmod>(.*?)</lastmod>',open(ROOT+'/sitemap.xml').read()))
urls=[]
for d,_,fs in os.walk(ROOT):
    for f in fs:
        if not f.endswith('.html'): continue
        p=os.path.join(d,f); rel=os.path.relpath(p,ROOT).replace(os.sep,'/')
        if 'noindex' in open(p).read(3000): continue
        u=U+(rel[:-10] if rel.endswith('index.html') else rel)
        urls.append(u)
def key(u): return (u.count('/'),u)
urls.sort(key=lambda u:(0 if u==U else 1, '/towns/' in u, u))
x='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc><lastmod>{old.get(u,TODAY)}</lastmod></url>' for u in urls)+'</urlset>\n'
open(ROOT+'/sitemap.xml','w').write(x)
print('sitemap',len(urls),'dropped',len(set(old)-set(urls)),'added',len(set(urls)-set(old)))
