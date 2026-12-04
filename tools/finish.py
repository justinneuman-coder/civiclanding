import re,json,html,os,glob,datetime
ROOT='/mnt/user-data/outputs/Civic_Landing_Cloudflare_Site_v20'; R=ROOT+'/record'
def rd(p): return open(p).read()
def wr(p,s): open(p,'w').write(s)
# fixes in new pages
p=rd(R+'/press.html'); assert 'Justin Higgins' in p; wr(R+'/press.html',p.replace('Justin Higgins','Justin Neuman'))
n=rd(R+'/new-haven.html')
for a,b in [('<div class="stat"><b>0</b><span>data center proposals on file with the city</span></div>','<div class="stat"><b>None</b><span>bids to build one seen by the city, as of the vote</span></div>'),
 ('the demolished 70,000 square foot building on Long Wharf as','the demolished 70,000 square foot building as'),
 (', which the report ties to electric vehicles and heat pumps.','.'),
 ('<li>A floodwall is planned around the Grand Avenue switching station and Mill River substation, estimated at $61 million.</li>','<li>A floodwall is planned around the Grand Avenue switching station and Mill River substation.</li>')]:
    assert a in n,a[:40]; n=n.replace(a,b)
wr(R+'/new-haven.html',n)
# watts correction
w=rd(R+'/watts.html')
a='Only the utility can say that, and nothing on this page should be read as available power.'
assert a in w
w=w.replace(a,'The utility is the one that knows, and nothing on this page should be read as available power.')
k=w.find('<h2 id="finding">')
note='<div class="note"><b>Correction, December 3, 2026.</b> An earlier version of this page said only utilities can say what a substation can serve, as if none had. Some already publish it. In Massachusetts, Eversource and National Grid post online maps of current grid capacity (<a href="https://www.mass.gov/info-details/connecting-new-buildings-to-the-electric-grid" rel="noopener">Mass.gov</a>). In New York, the Joint Utilities publish maps of remaining headroom for new load on each feeder, at summer and winter peak (<a href="https://jointutilitiesofny.org/sites/default/files/JU%20HC%20WG%20-%20Centralized%20FAQ.pdf" rel="noopener">Joint Utilities FAQ</a>). The Record has not yet matched its 81 sites to those maps. That is the next piece of work, and it will show which states publish capacity for new customers and which do not.</div>\n'
w=w[:k]+note+w[k:]; wr(R+'/watts.html',w)
# feed
ru=rd(R+'/roundup.html')
items=re.findall(r'<article class="ru-item"><div class="ru-when">(.*?)</div><div><h3>(.*?)</h3><p>(.*?)</p>',ru,re.S)
sec=ru[ru.find('id="decided"'):]; nxt=sec.find('<h2',10); dec=re.findall(r'<article class="ru-item"><div class="ru-when">(.*?)</div><div><h3>(.*?)</h3><p>(.*?)</p>',sec[:nxt],re.S)
lead=re.search(r'<div class="note">(.*?)</div>',ru[ru.find('class="stats"'):],re.S).group(1)
strip=lambda s: html.escape(re.sub(r'<[^>]+>','',html.unescape(s)).strip())
U='https://civiclanding.com/record/roundup.html'
xs=[f'<item><title>Weekly Roundup: November 16 to 23, 2026</title><link>{U}</link><guid isPermaLink="false">roundup-2026-11-23</guid><pubDate>Mon, 23 Nov 2026 17:00:00 -0500</pubDate><description>{strip(lead)}</description></item>']
for i,(wh,t,d) in enumerate(dec):
    xs.append(f'<item><title>{strip(t)}: {strip(wh)}</title><link>{U}#decided</link><guid isPermaLink="false">roundup-2026-11-23-{i+1}</guid><pubDate>Mon, 23 Nov 2026 17:00:00 -0500</pubDate><description>{strip(d)}</description></item>')
wr(R+'/feed.xml','<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Civic Landing Weekly Roundup</title><link>'+U+'</link><atom:link href="https://civiclanding.com/record/feed.xml" rel="self" type="application/rss+xml"/><description>What towns and states in New England and New York decided this week about data centers and battery storage. Every item sourced.</description><language>en-us</language><lastBuildDate>Thu, 03 Dec 2026 23:00:00 -0500</lastBuildDate>\n'+'\n'.join(xs)+'\n</channel></rss>\n')
print('feed items',len(xs))
ru=ru.replace('<link rel="canonical"','<link rel="alternate" type="application/rss+xml" title="Civic Landing Weekly Roundup" href="feed.xml">\n  <link rel="canonical"',1)
k=ru.find('<div class="stats">')
ru=ru[:k]+'<p class="meta" style="margin:14px 0 0"><a class="text-link" href="feed.xml">Subscribe by feed (RSS) <span aria-hidden="true">→</span></a> &nbsp; <a class="text-link" href="mailto:info@civiclanding.com?subject=Send%20me%20the%20Weekly%20Roundup">Or ask for it by email <span aria-hidden="true">→</span></a></p>\n'+ru[k:]
wr(R+'/roundup.html',ru)
# menu on every record page
cnt=0
for f in glob.glob(R+'/**/*.html',recursive=True):
    s=rd(f)
    m=re.search(r'<a href="((?:\.\./)?)worked\.html" class="(on)?">What worked</a>',s)
    if not m or 'towns/index.html" class' in s: continue
    pre=m.group(1); rel=os.path.relpath(f,R)
    on1=' class="on"' if rel.startswith('towns/') else ' class=""'
    on2=' class="on"' if rel=='new-haven.html' else ' class=""'
    on3=' class="on"' if rel=='press.html' else ' class=""'
    s=s.replace(m.group(0),m.group(0)+f'<a href="{pre}towns/index.html"{on1}>By town</a><a href="{pre}new-haven.html"{on2}>New Haven file</a>',1)
    s=re.sub(r'(<a href="'+re.escape(pre)+r'open-questions\.html" class="(?:on)?">Open questions</a>)',r'\1'+f'<a href="{pre}press.html"{on3}>For reporters</a>',s,1)
    if rel.startswith('towns/') or rel=='new-haven.html':
        s=s.replace('<details class="rs-g"><summary>Where</summary>','<details class="rs-g on"><summary>Where</summary>',1)
    if rel=='press.html': s=s.replace('<details class="rs-g"><summary>Weigh in</summary>','<details class="rs-g on"><summary>Weigh in</summary>',1)
    wr(f,s); cnt+=1
print('menus',cnt)
# contents
c=rd(R+'/contents.html')
c=c.replace('Thirteen pages in four groups.','Sixteen pages in five groups, and a page for each of 252 towns.')
c=re.sub(r'(href="index\.html#clock"><span class="cl-num">)42','\\g<1>49',c)
i=c.find('index.html#clock'); print(re.sub(r'<svg.*?</svg>','',c[i:i+900]))
grp='''<div class="cl-group" id="place"><h2>By place</h2><span>Start from where you live or work</span></div>
<div class="cl-grid"><a class="cl-card" href="towns/index.html"><span class="cl-num">252</span><h3>The Record by town</h3><p>municipalities, one page each: measures, proposals, sites, employer losses, and sources.</p><span class="cl-go">Find a town <span aria-hidden="true">→</span></span></a><a class="cl-card" href="new-haven.html"><span class="cl-num">12 mo.</span><h3>New Haven file</h3><p>to replace a zoning definition written for the mainframe. What the city decided and what is still open.</p><span class="cl-go">Open <span aria-hidden="true">→</span></span></a><a class="cl-card" href="press.html"><span class="cl-num">4</span><h3>For reporters</h3><p>findings that can be checked in an afternoon, the method, and a contact.</p><span class="cl-go">Open <span aria-hidden="true">→</span></span></a></div>
'''
k=c.find('<div class="cl-group" id="watch">'); c=c[:k]+grp+c[k:]; wr(R+'/contents.html',c)
# homepage
h=rd(ROOT+'/index.html')
card='<a class="wk" href="record/new-haven.html"><span class="wk-k">City file · New Haven, Connecticut</span><div class="wk-big">12 months</div><p>to write the rule. The Board of Alders paused new data centers and exempted quantum research. The zoning code still defines the use around a mainframe.</p><p style="margin-top:auto"><span class="cl-go">Open the New Haven file <span aria-hidden="true">→</span></span></p></a>\n'
k=h.find('<a class="wk" href="record/watts.html">'); assert k>0
h=h[:k]+card+h[k:]
h=h.replace('<a class="text-link" href="record/sites.html">Site inventory:','<a class="text-link" href="record/towns/index.html">Find your town: 252 pages <span aria-hidden="true">→</span></a><a class="text-link" href="record/sites.html">Site inventory:',1)
wr(ROOT+'/index.html',h)
# sitemap
sm=rd(ROOT+'/sitemap.xml'); urls=set(re.findall(r'<loc>(.*?)</loc>',sm))
add=[]
for f in sorted(glob.glob(R+'/**/*.html',recursive=True)):
    u='https://civiclanding.com/record/'+os.path.relpath(f,R)
    if u.endswith('record/index.html'): continue
    if u not in urls: add.append(u)
sm=sm.replace('</urlset>',''.join(f'<url><loc>{u}</loc><lastmod>2026-12-03</lastmod></url>' for u in add)+'</urlset>')
wr(ROOT+'/sitemap.xml',sm); print('sitemap added',len(add),'total',sm.count('<loc>'))
