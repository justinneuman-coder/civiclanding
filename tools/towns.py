import re,json,html,csv,os,ast,urllib.parse,collections
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site'); R=ROOT+'/record'
E=html.escape
SN={'CT':'Connecticut','MA':'Massachusetts','ME':'Maine','NH':'New Hampshire','NY':'New York','RI':'Rhode Island','VT':'Vermont'}
import datetime
TODAY=datetime.date.today().strftime('%B %-d, %Y')
r=open(R+'/index.html').read()
D=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',r,re.S).group(1))
i=r.find('id="clock"'); clock=json.loads(re.search(r'<script type="application/json">(.*?)</script>',r[i:],re.S).group(1))['rows']
CL={x['jurisdiction']:x for x in clock}
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def lit(v):
    if isinstance(v,(list,dict)): return v
    try: return ast.literal_eval(v)
    except Exception: return v
def srcs(v):
    v=lit(v); out=[]
    if isinstance(v,str): v=[u.strip() for u in v.split('|') if u.strip()]
    for s in v or []:
        if isinstance(s,dict): u=s.get('url');lab=(s.get('outlet') or '')+(', '+s['date'] if s.get('date') else '')
        else: u=s;lab=''
        if not u or not u.startswith('http'): continue
        if not lab: lab=urllib.parse.urlparse(u).netloc.replace('www.','')
        out.append(f'<a href="{E(u)}" rel="noopener">{E(lab)}</a>')
    return out
def srcp(v,n=6):
    s=srcs(v)[:n]
    return f'<p class="meta">Sources: {" · ".join(s)}</p>' if s else ''
def clean(t):
    t=str(t or '').strip()
    t=re.sub(r'\s*\((?:per )?tracker\)|\s+per tracker','',t)
    return '' if t in('None','null') else t
STATEPRE=('State of','Commonwealth','Massachusetts Department','Multiple ')
def jtowns(j):
    if j.startswith(STATEPRE): return []
    if ';' in j:
        return [t for part in j.split(';') for t in jtowns(part.strip()) if re.match(r'^(Town|City|Village|Borough) of ',part.strip())]
    j=re.sub(r'\s*\(.*?\)','',j).strip()
    if j.startswith('Towns of '): return [x.strip() for x in re.split(r',| and ',j[9:]) if x.strip()]
    return [re.sub(r'^(Town|City|Village|Borough) of ','',j).strip()]
T=collections.defaultdict(lambda: collections.defaultdict(list))
County={}
SPLIT={'Hillburn (Rockland), Wallkill/Shoemaker (Orange), Massena (St. Lawrence), Batavia (Genesee), Sterling (Cayuga)':['Hillburn','Wallkill','Massena','Batavia','Sterling'],
 'Huntington (Northport / Fort Salonga); also Port Jefferson and Island Park (E.F. Barrett)':['Huntington']}
SKIP=re.compile(r'member towns|towns served|^\d|ISO New England|Public Service Commission|Industrial Development Agency|Economic Development Center|Legislature|General Court|General Assembly|^State of|^Commonwealth')
def add(st,town,kind,obj,county=None):
    town=clean(town)
    if st not in SN or not town: return
    if town in SPLIT:
        for t in SPLIT[town]: add(st,t,kind,obj)
        return
    if SKIP.search(town): return
    town=re.sub(r'\s*\(.*?\)','',town).strip()
    town=re.sub(r'^(Town|City|Village|Borough) of ','',town).strip()
    town=re.sub(r' (Common|City) Council$','',town).strip()
    T[(st,town)][kind].append(obj)
    if county and clean(county): County[(st,town)]=re.sub(r' County$','',clean(county))
for p in D['projects']: add(p['state'],p['municipality'],'projects',p,p.get('county'))
for p in D['policy']:
    for t in jtowns(p['jurisdiction']): add(p['state'],t,'policy',p)
for s in D['sites']: add(s['state'],s['municipality'],'sites',s,s.get('county'))
anch=list(csv.DictReader(open(R+'/data/anchors.csv')))
for a in anch: add(a['state'],a['municipality'],'anchors',a,a.get('county'))
agr=list(csv.DictReader(open(R+'/data/agreements.csv')))
for a in agr:
    for t in jtowns(a['jurisdiction']): add(a['state'],t,'agreements',a)
wk=list(csv.DictReader(open(R+'/data/worked.csv')))
for w in wk:
    if w['state'] in SN: add(w['state'],w['where'].split(',')[0],'worked',w,w.get('county'))
watts=json.load(open(R+'/data/watts.json'))
for w in watts: add(w['state'],w['town'],'watts',w)
print('towns',len(T))
tpl=open(R+'/anchors/ct-cheshire.html').read().split('\n')
navline=tpl[42]
navline=re.sub(r' class="on"',' class=""',navline).replace('<details class="rs-g on">','<details class="rs-g">')
tail='\n'.join(tpl[53:])
def page(path,title,desc,body,og='social-preview.png'):
    head=f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light">
  <meta name="theme-color" content="#F5F3EE">
  <meta name="description" content="{E(desc)}">
  <link rel="canonical" href="https://civiclanding.com/record/{path}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{E(title)} | Civic Landing">
  <meta property="og:description" content="{E(desc)}">
  <meta property="og:url" content="https://civiclanding.com/record/{path}">
  <meta property="og:image" content="https://civiclanding.com/{og}">
  <link rel="icon" type="image/svg+xml" href="../../favicon.svg">
  <link rel="stylesheet" href="../../style.css">
  <link rel="stylesheet" href="../vendor/leaflet.css">
  <link rel="stylesheet" href="../record.css">
  <title>{E(title)} | Civic Landing</title>
</head>
'''+'\n'.join(tpl[20:42])+'\n'+navline+'\n'
    open(R+'/'+path,'w').write(head+body+'\n'+tail)
os.makedirs(R+'/towns',exist_ok=True)
def n(k,one,many): return f'{k} {one if k==1 else many}'
def kv(rows): return '<div class="tablewrap"><table class="kvt"><tbody>'+''.join(f'<tr><th scope="row">{E(a)}</th><td>{b}</td></tr>' for a,b in rows if b)+'</tbody></table></div>'
PST={'under_review':'under review','under_construction':'under construction','on_hold':'on hold'}
index=[]
for (st,town),k in sorted(T.items()):
    sl=f'{st.lower()}-{slug(town)}'; fn=f'towns/{sl}.html'
    cnt={x:len(k[x]) for x in ['policy','projects','agreements','sites','anchors','watts','worked']}
    adopted=[p for p in k['policy'] if p.get('adopted')]
    parts=[]
    if cnt['policy']: parts.append(n(cnt['policy'],'local measure','local measures')+(f' ({len(adopted)} adopted)' if adopted else ' (none adopted)'))
    if cnt['projects']: parts.append(n(cnt['projects'],'data center proposal','data center proposals'))
    if cnt['agreements']: parts.append(n(cnt['agreements'],'host agreement','host agreements'))
    if cnt['sites']: parts.append(n(cnt['sites'],'candidate site','candidate sites'))
    if cnt['anchors']: parts.append(n(cnt['anchors'],'major employer loss since 2021','major employer losses since 2021'))
    if cnt['watts']: parts.append(n(cnt['watts'],'closed or shrunken power user','closed or shrunken power users'))
    if cnt['worked']: parts.append(n(cnt['worked'],'built project with a delivery record','built projects with a delivery record'))
    summ='; '.join(parts)
    cty=County.get((st,town))
    b=[f'<p class="eyebrow">The Regional Record · By town · {E((cty+" County, ") if cty else "")}{SN[st]}</p>',
       f'<h1>{E(town)}, <em>{SN[st]}.</em></h1>',
       f'<p class="sub">What The Regional Record holds on {E(town)}: {E(summ)}. Every entry links to its source.</p>',
       '<div class="note"><b>How to read this page.</b> It lists only what a public source shows. A blank section means the Record has found nothing, which is different from nothing existing. Estimated end dates for pauses are the adoption date plus the stated term; extensions have not been checked.</div>']
    if k['policy']:
        b.append('<h2 id="measures">Local measures</h2>')
        for p in sorted(k['policy'],key=lambda x:x['date'],reverse=True):
            c=CL.get(p['jurisdiction']); est=c['expires_estimate'] if c else ''
            rows=[('Body',E(p['jurisdiction'])),('Date',E(p['date'])),('Status',E(p['status'])),('Estimated end',E(est)+(' (estimate; '+E(c['expiry_basis'])+')' if est else '')) if est else ('','')]
            b.append(f'<section class="tp-ev" id="{p["id"]}"><h3 class="tp-h3">{E(p["action"])}</h3>{kv(rows)}<p>{E(p["summary"])}</p>{srcp(p["sources"])}</section>')
    if k['projects']:
        b.append('<h2 id="proposals">Data center proposals</h2>')
        for p in k['projects']:
            rows=[('Site',E(clean(p['site']))),('Developer',E(clean(p['developer']))),('Size as reported',E(clean(p['size_mw']))),('Status',E(PST.get(p['status'],p['status']))),('Latest event',(E(clean(p['latest_event_date']))+': ' if clean(p['latest_event_date']) else '')+E(clean(p['latest_event'])))]
            b.append(f'<section class="tp-ev"><h3 class="tp-h3">{E(p["project_name"])}</h3>{kv(rows)}<p>{E(clean(p["status_detail"]))}</p>{srcp(p.get("sources"))}<p class="meta"><a href="../index.html#{p["id"]}">Open in the project tracker →</a></p></section>')
    if k['agreements']:
        b.append('<h2 id="agreements">Host agreements</h2>')
        for a in k['agreements']:
            rows=[('With',E(a['counterparty'].split(' (')[0])),('Project',E(a['project'])),('Type',E(a['agreement_type'].split(' (')[0])),('Signed',E(clean(a['signed_date']))),('Term',E(a['term_years'])+' years' if clean(a['term_years']) else ''),('Document','<a href="'+E(a['document_url'])+'" rel="noopener">Read the document</a>' if a['document_url'].startswith('http') else '')]
            b.append(f'<section class="tp-ev">{kv(rows)}{srcp(a["source_urls"])}<p class="meta"><a href="../agreements.html#{a["id"]}">Full terms on the host agreements page →</a></p></section>')
    if k['sites']:
        b.append('<h2 id="sites">Candidate sites</h2><p>A candidate site is a closed or underused plant, mill, or parcel with industrial history. Listing one says nothing about what its wires can serve today.</p>')
        for s in k['sites']:
            g=lit(s['grid']) if not isinstance(s['grid'],dict) else s['grid']
            v=clean(g.get('voltage_kv')) if isinstance(g,dict) else ''; cap=g.get('former_capacity_mw') if isinstance(g,dict) else None
            rows=[('Former use',E(clean(s['former_use']))),('Acres',E(clean(s['acres']))),('Line voltage on record',E(v+' kV') if v and v!='not stated' else ''),('Former plant size',E(str(cap))+' MW (generator size, not available power)' if cap else ''),('Status',E(clean(s['site_status']))),('Owner',E(clean(s['owner'])))]
            b.append(f'<section class="tp-ev"><h3 class="tp-h3">{E(s["site_name"])}</h3>{kv(rows)}{srcp(s.get("sources"))}<p class="meta"><a href="../sites.html#{s["id"]}">Open in the site inventory →</a></p></section>')
    if k['anchors']:
        b.append('<h2 id="anchors">Employer losses since 2021</h2>')
        for a in k['anchors']:
            rows=[('Employer',E(a['employer'])),('Sector',E(a['sector'])),('Event',E(a['event_type'])),('Announced',E(a['announced_date'])),('Jobs lost',E(a['jobs_lost'])),('Share of 2020 population',E(a['jobs_lost_per_100_residents'])+' per 100 residents' if a['jobs_lost_per_100_residents'] else ''),('Site today',E(clean(a['site_status'])))]
            ap=f'anchors/{st.lower()}-{slug(a["municipality"])}.html'
            more=f'<p class="meta"><a href="../{ap}">Full entry →</a></p>' if os.path.exists(R+'/'+ap) else ''
            b.append(f'<section class="tp-ev">{kv(rows)}{srcp(a["sources"])}{more}</section>')
    if k['watts']:
        b.append('<h2 id="watts">Power record</h2><p>What a closed plant once drew says where strong wires were built. It does not say what a substation can serve today.</p>')
        for w in k['watts']:
            rows=[('Site',E(w['site'])),('Event',E(w['event'])),('What is documented',E(w['documented'])),('Kind of record',E(w['tier'])),('Check',E(w['status']))]
            b.append(f'<section class="tp-ev">{kv(rows)}{srcp(w["sources"])}</section>')
        b.append('<p class="meta"><a href="../watts.html">Where are the watts? →</a></p>')
    if k['worked']:
        b.append('<h2 id="worked">What got built</h2>')
        for w in k['worked']:
            lab={'confirmed':'Confirmed','open':'Operating, proof pending','earlier':'Earlier precedent'}.get(w['tier'],w['tier'])
            rows=[('Project',E(w['project'])),('Owner or developer',E(w['owner_developer'])),('Size',E(w['size'])),('Operating since',E(w['operating_since'])),('Delivery record',E(lab))]
            wp=f'worked-{w["id"]}.html'
            more=f'<p class="meta"><a href="../{wp}">Full case →</a></p>' if os.path.exists(R+'/'+wp) else ''
            b.append(f'<section class="tp-ev">{kv(rows)}{srcp(w["sources"])}{more}</section>')
    q=urllib.parse.urlencode({'town':town,'state':st})
    b.append(f'<h2>Add to this record</h2><p>The Record on {E(town)} is only as deep as the public sources found so far. A resident with an AI assistant and an hour can deepen it. <a class="text-link" href="../research-your-town.html?{q}">Research {E(town)} <span aria-hidden="true">→</span></a></p>')
    b.append(f'<p style="margin-top:40px"><a class="text-link" href="state-{st.lower()}.html">All of {SN[st]} <span aria-hidden="true">→</span></a> &nbsp; <a class="text-link" href="index.html">All towns <span aria-hidden="true">→</span></a></p>')
    b.append(f'<p class="meta">Something wrong or missing? <a href="mailto:info@civiclanding.com?subject={urllib.parse.quote("Correction: "+town+", "+st)}">Send a correction</a>. Compiled {TODAY}.</p>')
    page(fn,f'{town}, {SN[st]}: the public record',f'{town}, {SN[st]}: {summ}. Sourced entries from The Regional Record.','\n'.join(b))
    index.append(dict(st=st,town=town,fn=sl+'.html',cnt=cnt,adopted=len(adopted),summ=summ))
# state pages
for st in SN:
    rows=[x for x in index if x['st']==st]
    spol=[p for p in D['policy'] if p['state']==st and p['jurisdiction'].startswith(STATEPRE[:3])]
    tot={c:sum(x['cnt'][c] for x in rows) for c in rows[0]['cnt']}
    b=[f'<p class="eyebrow">The Regional Record · By state</p>',f'<h1>{SN[st]}, <em>town by town.</em></h1>',
       f'<p class="sub">{len(rows)} {SN[st]} municipalities appear in The Regional Record. Each has its own page with every sourced entry.</p>',
       f'<div class="stats"><div class="stat"><b>{sum(1 for x in rows if x["adopted"])}</b><span>with a local measure adopted</span></div><div class="stat"><b>{tot["projects"]}</b><span>data center proposals</span></div><div class="stat"><b>{tot["sites"]}</b><span>candidate sites</span></div><div class="stat"><b>{tot["anchors"]}</b><span>employer losses since 2021</span></div></div>']
    if spol:
        b.append('<h2 id="state">State actions</h2>')
        for p in sorted(spol,key=lambda x:x['date'],reverse=True):
            b.append(f'<section class="tp-ev" id="{p["id"]}"><h3 class="tp-h3">{E(p["action"])}</h3>{kv([("Body",E(p["jurisdiction"])),("Date",E(p["date"])),("Status",E(p["status"]))])}<p>{E(p["summary"])}</p>{srcp(p["sources"])}</section>')
    b.append('<h2 id="towns">Municipalities</h2><div class="tablewrap"><table><thead><tr><th>Municipality</th><th>What the Record holds</th></tr></thead><tbody>'+''.join(f'<tr><td><a href="{x["fn"]}"><b>{E(x["town"])}</b></a></td><td>{E(x["summ"])}</td></tr>' for x in rows)+'</tbody></table></div>')
    b.append(f'<p style="margin-top:40px"><a class="text-link" href="index.html">All states <span aria-hidden="true">→</span></a></p><p class="meta">Compiled {TODAY}.</p>')
    page(f'towns/state-{st.lower()}.html',f'{SN[st]}: data center measures, proposals and sites by town',f'{len(rows)} {SN[st]} municipalities in The Regional Record, with local data center measures, proposals, candidate sites and employer losses, each sourced.','\n'.join(b))
# index
b=['<p class="eyebrow"><a href="../../#research">Research · The Regional Record</a></p>','<h1>The Record, <em>by town.</em></h1>',
   f'<p class="sub">{len(index)} municipalities in New England and New York, one page each: local measures, data center proposals, host agreements, candidate sites, employer losses, and the power record, with a source for every entry.</p>',
   '<p><label for="tf" class="meta">Find a town</label><br><input id="tf" type="search" placeholder="Type a town name" style="font:inherit;padding:10px 12px;border:1px solid #B8B5AA;background:#FCFBF8;width:min(420px,100%)"></p>']
for st in SN:
    rows=[x for x in index if x['st']==st]
    b.append(f'<h2 id="{st.lower()}">{SN[st]} <span class="h2n">{len(rows)}</span></h2><p class="meta"><a href="state-{st.lower()}.html">{SN[st]} overview and state actions →</a></p><ul class="tw-list" style="columns:3 220px;padding-left:18px">'+''.join(f'<li data-t="{E(x["town"].lower())}"><a href="{x["fn"]}">{E(x["town"])}</a></li>' for x in rows)+'</ul>')
b.append('<p class="meta">A town is listed when at least one sourced entry names it. Towns with nothing on record are not listed; <a href="../research-your-town.html">anyone can research theirs</a>.</p>')
b.append("<script>document.getElementById('tf').addEventListener('input',function(){var q=this.value.trim().toLowerCase();document.querySelectorAll('.tw-list li').forEach(function(li){li.style.display=!q||li.dataset.t.indexOf(q)>-1?'':'none'})});</script>")
page('towns/index.html','The Record by town',f'{len(index)} New England and New York municipalities, one page each, with sourced local measures, data center proposals, candidate sites and employer losses.','\n'.join(b))
pass
print(len(index),'pages');print({st:sum(1 for x in index if x['st']==st) for st in SN})
