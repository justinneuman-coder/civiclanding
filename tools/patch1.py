import re,json,html,csv,datetime
def rd(p): return open(p).read()
def wr(p,s): open(p,'w').write(s)
def sub1(s,a,b,n=1):
    assert s.count(a)>=1, a[:60]
    return s.replace(a,b) if n==0 else s.replace(a,b,n)
r=rd('record/index.html')
D=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',r,re.S).group(1))
STATE=('State of','Commonwealth','Massachusetts Department','Multiple ')
muni=[p for p in D['policy'] if p.get('adopted') and not p['jurisdiction'].startswith(STATE)]
print('municipal adopted',len(muni))
N=len(muni)
# ---- clock
i=r.find('id="clock"'); j=r.find('<!-- VIZ END',i); c=r[i:j]
m=re.search(r'<script type="application/json">(.*?)</script>',c,re.S); d=json.loads(m.group(1))
have={x['jurisdiction'] for x in d['rows']}
for p in muni:
    if p['jurisdiction'] in have: continue
    row={"jurisdiction":p['jurisdiction'],"state":p['state'],"action":p['action'],"adopted_date":p['date'],"term_days":"","expires_estimate":"","expiry_basis":"permanent rule; no term stated","source_url":p['sources'][0]['url']}
    if 'Buxton' in p['jurisdiction']:
        row.update(term_days="180",expires_estimate="2027-02-08",expiry_basis="180 days counted from the retroactive start, 2026-08-12; extensions not checked")
    d['rows'].append(row)
ml=[x for x in d['rows'] if not x['jurisdiction'].startswith(STATE)]
print('clock rows',len(d['rows']),'municipal',len(ml))
assert len(ml)==N
c2=c.replace(m.group(1),json.dumps(d,separators=(',',':')))
print(re.findall(r"today=[^,;]+",c2)[:2])
c2=c2.replace("2026-11-23","2026-12-03").replace("23 Nov 2026","3 Dec 2026").replace("November 23, 2026","December 3, 2026")
c2=c2.replace('<p class="intro">Estimated terms of measures limiting or pausing data centers; extensions have not been checked.</p>',
 f'<p class="intro">Every local and state measure limiting or pausing data centers that the Record counts as adopted: {N} local measures and {len(d["rows"])-N} state actions. Temporary pauses get an estimated end. Permanent bans and zoning limits are listed below the chart without one. Extensions have not been checked.</p>')
c2=c2.replace('Measures with month-only adoption dates, missing terms, or no calculated end are shown here rather than assigned an artificial date.','Permanent bans and zoning limits, and pauses with a month-only adoption date or no stated term, are listed here rather than assigned an artificial date.')
r=r.replace(c,c2); wr('record/index.html',r)
# ---- homepage
h=rd('index.html')
h=sub1(h,'<div><b>48</b><span>Towns with a moratorium, ban, or zoning limit in effect</span></div>',f'<div><b>{N}</b><span>Towns and cities with a moratorium, ban, or zoning limit adopted</span></div>')
h=sub1(h,'<span class="rr-num">48</span>\n            <p>towns with a moratorium, ban, or zoning limit in effect</p>',f'<span class="rr-num">{N}</span>\n            <p>towns and cities with a moratorium, ban, or zoning limit adopted</p>') if '<p>towns with a moratorium, ban, or zoning limit in effect</p>' in h else h
h=re.sub(r'<span class="rr-num">48</span>(\s*)<p>towns with a moratorium, ban, or zoning limit in effect</p>',rf'<span class="rr-num">{N}</span>\1<p>towns and cities with a moratorium, ban, or zoning limit adopted</p>',h)
g=[s for s in D['sites'] if str(s['grid'].get('voltage_kv') or '').strip().lower() not in ('','not stated','none','null','unknown') or s['grid'].get('former_capacity_mw')]
G=len(g); print('grid',G)
h=sub1(h,'which sites already have grid access.','which closed plants and mills are on the list of candidate sites.')
h=sub1(h,'Site inventory: 110 sites with grid access',f'Site inventory: 110 candidate sites, {G} with a voltage or plant size on record')
h=sub1(h,'<p>sites that already have grid access</p>',f'<p>candidate sites; {G} have a line voltage or former plant size on record</p>')
h=re.sub(r'<span class="rr-num">26</span>(\s*<span class="rr-main"><span class="rr-k">07</span>\s*<h3>What worked\?</h3>\s*)<p>projects built in the region since 2021, with what was promised set beside what was delivered\. 7 have independent proof so far\.',
  r'<span class="rr-num">35</span>\1<p>projects that got built: 26 in the region since 2021, 4 earlier precedents, and 5 models from elsewhere, with what was promised set beside what was delivered. 7 have independent proof so far.',h)
assert '>35</span>' in h
wr('index.html',h)
ri=rd('record/index.html'); ri=sub1(ri,'which retired plants and mills already have grid access','which retired plants and mills are candidate sites'); wr('record/index.html',ri)
oq=rd('record/open-questions.html')
oq=sub1(oq,'110 locations with grid access',f'110 candidate locations, {G} of them with a line voltage or former plant size on record')
oq=sub1(oq,'How 47 measures define a data center',f'How {N} measures define a data center'); wr('record/open-questions.html',oq)
# ---- worked
w=rd('record/worked.html')
w=sub1(w,'<div class="stat"><b>26</b><span>built in the region since 2021</span></div><div class="stat"><b>7</b><span>with independent proof of delivery</span></div><div class="stat"><b>19</b><span>operating, proof pending</span></div><div class="stat"><b>5</b><span>models from elsewhere</span></div>',
 '<div class="stat"><b>35</b><span>cases in all</span></div><div class="stat"><b>7</b><span>with independent proof of delivery</span></div><div class="stat"><b>19</b><span>operating, proof pending</span></div><div class="stat"><b>4</b><span>earlier precedents, before 2021</span></div><div class="stat"><b>5</b><span>models from elsewhere</span></div>')
wr('record/worked.html',w)
# ---- data workshop table
dw=rd('record/data-workshop.html')
defs=json.load(open('record/definitions.json'))
pol={p['id']:p for p in D['policy']}
def row(st,town,measure,date,sz,ex,src,label,note=''):
    n=f'<br><span class="legend">{html.escape(note)}</span>' if note else ''
    return f'<tr><td>{st}</td><td><b>{town}</b></td><td>{measure}<br><span class="legend">{date}</span></td><td><span class="doc no">Not quoted</span>{n}</td><td>{html.escape(sz)}</td><td>{html.escape(ex)}</td><td class="src"><a href="{html.escape(src)}" rel="noopener" style="white-space:nowrap">{label}</a></td></tr>\n'
new=[('MA','Dedham','Moratorium','2026-11-16','None stated','None stated',pol['pol-107']['sources'][0]['url'],'News','Twelve months. Town Meeting rejected an outright ban in favor of the pause.'),
('MA','Northfield','Moratorium','2026-11-19','None stated','None stated',pol['pol-14']['sources'][1]['url'],'News','One year, by Special Town Meeting.'),
('ME','North Berwick','Ban','2026-11-03','25,000 sq ft or more of total data center area is banned.','None stated',pol['pol-3']['sources'][0]['url'],'News','Approved by voters 2,114 to 582.'),
('NY','Plattsburgh','Zoning (limits use)','2026-06-17','Not located in the sources read.','None stated',pol['pol-17']['sources'][0]['url'],'News','Local Law No. 1 of 2026 covers high-energy-intensive uses. A supplemental one-year moratorium was set for a vote on 2026-10-15; the outcome is not verified.')]
for t in new:
    st,town=t[0],t[1]
    rows=list(re.finditer(r'<tr><td>(\w\w)</td><td><b>(.*?)</b>.*?</tr>\n?',dw,re.S))
    pos=None
    for mm in rows:
        if (mm.group(1),mm.group(2))>(st,town): pos=mm.start(); break
    if pos is None: pos=rows[-1].end()
    dw=dw[:pos]+row(*t)+dw[pos:]
    defs.append({"state":st,"municipality":town,"measure":t[2],"adopted":t[3],"definition":"","size_trigger":t[4],"exemptions":t[5],"source_type":"News report","source_url":t[6],"notes":t[8]})
# mark Cromwell & Peru
dw=sub1(dw,'<td><b>Cromwell</b></td><td>Zoning (permits use)<br><span class="legend"></span>','<td><b>Cromwell</b></td><td>Zoning (permits use)<br><span class="legend">Not counted: no limit in effect</span>')
mp=re.search(r'<td><b>Peru</b></td><td>(.*?)<br><span class="legend">(.*?)</span>',dw); print('peru',mp.group(0))
dw=dw.replace(mp.group(0),f'<td><b>Peru</b></td><td>{mp.group(1)}<br><span class="legend">{mp.group(2)} Not counted: result reported by one outlet</span>')
nrows=dw.count('<tr><td>'); print('table rows',nrows); assert nrows-2==N
dw=sub1(dw,'<div class="stat"><b>47</b><span>municipal measures in effect</span></div><div class="stat"><b>8</b><span>set a size line</span></div>',f'<div class="stat"><b>{N}</b><span>local measures adopted</span></div><div class="stat"><b>9</b><span>set a size line</span></div>')
dw=sub1(dw,'Of the 47 municipal measures listed below, 8 draw any line by size.',f'Of the {N} local measures counted below, 9 draw any line by size. (The table has {nrows} rows; Cromwell and Peru are shown for reference and not counted.)')
wr('record/data-workshop.html',dw)
defs.sort(key=lambda x:(x['state'],x['municipality']))
json.dump(defs,open('record/definitions.json','w'),indent=1)
with open('record/definitions.csv','w',newline='') as f:
    wtr=csv.DictWriter(f,fieldnames=list(defs[0].keys())); wtr.writeheader(); wtr.writerows(defs)
