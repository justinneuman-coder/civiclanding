# Record update, December 15, 2026: verified items from the Dec 14 record check.
import re,json,os,html
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site'); R=ROOT+'/record'
E=html.escape
p=R+'/index.html'; r=open(p).read()
m=re.search(r'(<script id="data" type="application/json">)(.*?)(</script>)',r,re.S); D=json.loads(m.group(2))
P={x['id']:x for x in D['policy']}
def src(title,outlet,date,url): return {'title':title,'outlet':outlet,'date':date,'url':url}
CTM=src('Cromwell enacts six month moratorium on data centers','CT Mirror','2026-12-04','https://ctmirror.org/2026/12/04/cromwell-enacts-six-month-moratorium-on-data-centers/')
NOH=src('Northampton City Council unanimously approves yearlong moratorium on AI data centers','Daily Hampshire Gazette','2026-11-06','https://gazettenet.com/2026/11/06/northampton-city-council-unanimously-approves-yearlong-moratorium-on-ai-data-centers/')
EAS=src('Easthampton approves 18-month moratorium on data centers','Daily Hampshire Gazette','2026-10-08','https://gazettenet.com/2026/10/08/easthampton-approves-18-month-moratorium-on-data-centers/')
GRE=src('Greenfield data centers moratorium adopted','Greenfield Recorder','2026-09-17','https://recorder.com/2026/09/17/greenfield-data-centers-moratorium-adopted/')
TEM=src('October 21, 2026 Special Town Meeting','Town of Templeton','2026-10-21','https://www.templetonma.gov/DocumentCenter/View/3217/October-21-2026--Special-Town-Meeting')
GOR=src('Gorham town officials approve another 180-day pause on new data centers','WGME','2026-11-11','https://wgme.com/news/local/gorham-town-officials-approve-another-180-day-pause-on-new-data-centers-maine-housing-environment-energy')
BAN=src('Bangor extends data center ban','Bangor Daily News','2026-09-29','https://www.bangordailynews.com/2026/09/29/bangor/bangor-government/bangor-maine-data-center-ban-extension/')
NYA=src('S10642 actions','New York State Assembly','2026-12-11','https://nyassembly.gov/leg/?Actions=Y&Summary=Y&bn=S10642&term=2025')
NYF=src('2026 veto watch: A11560','New York Focus','2026-12','https://nysfocus.com/interactives/2026-veto-watch/bills/A11560/')
BOW=src('Planning Board minutes, December 3, 2026','Town of Bow','2026-12-03','https://bownh.gov/AgendaCenter/ViewFile/Minutes/_12032026-2806')
ITH=src('Lansing data center ban could be void if landowners petition succeeds','Ithaca Times','2026-12-09','https://www.ithaca.com/news/lansing/lansing-data-center-ban-could-be-void-if-landowners-petition-succeeds/article_dad87224-047f-4798-9f5d-d89a53d5fdc2.html')
# --- merges of duplicate rows
P['pol-72'].update(status='pending (delivered to the Governor 2026-12-11)',summary=P['pol-72']['summary'].split(' As of sources through')[0]+' Delivered to the Governor on 2026-12-11. Under the ten-day rule (Sundays excluded), action is due by 2026-12-23 by the Record\'s count; neither source states the deadline.')
P['pol-72']['sources']=[s for s in P['pol-72']['sources']]+[NYA,NYF]
P['pol-99']['status']='superseded (not enacted; provisions folded into S10642/A11560)'
P['pol-27']['status']='open proceeding (final environmental review scope not yet adopted)'
for k in ['pol-73','pol-100','pol-98']:
    for s in P[k]['sources']:
        tgt={'pol-73':'pol-72','pol-100':'pol-99','pol-98':'pol-27'}[k]
        if s['url'] not in [x['url'] for x in P[tgt]['sources']]: P[tgt]['sources'].append(s)
D['policy']=[x for x in D['policy'] if x['id'] not in ('pol-73','pol-100','pol-98')]
# --- adopted measures previously shown as pending
P['pol-0'].update(jurisdiction='Town of Cromwell',action='Six-month data center moratorium (Planning and Zoning Commission)',status='adopted (takes effect 15 days after newspaper publication)',adopted=True,date='2026-12-03',
  summary='The Planning and Zoning Commission adopted a six-month moratorium unanimously, reversing its September 2026 rejection of a one-year pause. It takes effect 15 days after publication in a local newspaper. A hearing on a zoning text amendment that would narrow the definition of a data center and limit size and location was continued to 2026-12-17. Global Common, which has proposed a 550,000 sq ft facility along a gas pipeline, had not filed a formal application.')
P['pol-0']['sources']=[CTM]+P['pol-0']['sources']
P['pol-36'].update(action='Yearlong data center moratorium (Ordinance 26.125)',status='adopted (in effect)',adopted=True,date='2026-11-05',
  summary=P['pol-36']['summary'].replace(' Final vote not confirmed.','')+' The City Council adopted the moratorium unanimously on 2026-11-05, effective immediately. An amendment to exempt businesses using 250 kW or less failed 7-1.')
P['pol-36']['sources']=[NOH]+P['pol-36']['sources']
P['pol-20'].update(action='18-month data center moratorium (zoning ordinance amendment)',status='adopted (in effect)',adopted=True,date='2026-10-07',
  summary='The City Council adopted an 18-month moratorium on 2026-10-07 (reported as Wednesday night). It ends earlier if a data center zoning amendment takes effect. Accessory server rooms under 2,500 sq ft are excluded. The Planning Board recommended it unanimously on 2026-09-15.')
P['pol-20']['sources']=[EAS]+P['pol-20']['sources']
P['pol-34'].update(action='365-day data center moratorium (Order FY 27-043)',status='adopted (in effect)',adopted=True,date='2026-09-16',
  summary='The City Council adopted a 365-day moratorium unanimously on 2026-09-16, effective immediately. It may be extended once by up to 180 days by a two-thirds vote, and ends early if zoning is amended. A data center is defined as a use with more than 25 percent of gross floor area devoted to server infrastructure.')
P['pol-34']['sources']=[GRE]+P['pol-34']['sources']
P['pol-88'].update(action='Data center moratorium, 360 days extended to 480 days (Town Meeting Article 38)',status='adopted (extended)',adopted=True,
  summary='Adopted as Article 38 at the 2026-05-13 Annual Town Meeting and approved by the Attorney General on 2026-09-22. A Special Town Meeting on 2026-10-21 lengthened it from 360 to 480 days by a two-thirds vote. The town document gives no end date. An earlier summary describing a 60-day term was wrong.',
  date='2026-05-13')
P['pol-88']['sources']=[TEM]
# --- extensions
P['pol-74']['status']='adopted (extended)'; P['pol-74']['summary']+=' Town officials approved a further 180-day pause in November 2026, reported as running to May 2027.'; P['pol-74']['sources'].append(GOR); P['pol-74']['extended_to']='May 2027'
P['pol-92']['status']='adopted (extended)'; P['pol-92']['summary']+=' The City Council extended the ban by six months, unanimously, on 2026-09-28.'; P['pol-92']['sources'].append(BAN); P['pol-92']['extended_to']='about April 2027 (six months beyond the first term)'
# --- status updates
P['pol-1'].update(status='proposed (second hearing 2027-01-07; voters decide at March 2027 Town Meeting)',summary=P['pol-1']['summary']+' At the 2026-12-03 hearing on a one-year moratorium on large resource-consuming uses (draft thresholds: 1 MW averaged over an hour, or more than 10,000 CCF of water a month), the Planning Board did not vote it onto the warrant and scheduled a second hearing for 2027-01-07. One member suggested considering about 5 MW.')
P['pol-1']['sources'].append(BOW)
P['pol-23']['summary']=P['pol-23']['summary'].replace('A protest petition with 71 signatures','A protest petition with 71 signers covering 202 tax parcels')+' Under New York Town Law 265, a valid petition must represent at least 20 percent of the land affected or nearby; the town has not said whether it qualifies.'
P['pol-23']['sources'].append(ITH)
# --- new rows
def new(id,st,j,action,summary,status,date,adopted,sources,lat,lng,extra=None):
    x=dict(id=id,state=st,jurisdiction=j,action=action,summary=summary,status=status,date=date,sources=sources,lat=lat,lng=lng,adopted=adopted)
    if extra: x.update(extra)
    D['policy'].append(x)
new('pol-108','MA','Town of Athol','One-year data center moratorium','A Special Town Meeting approved the moratorium 156-5 (two-thirds required). It expires 2027-12-31, or sooner if bylaws are adopted.','adopted (in effect)','2026-11-30',True,[src('Athol voters approve data center moratorium','Athol Daily News','2026-12-01','https://atholdailynews.com/2026/12/01/athol-voters-approve-data-center-moratorium/')],42.5959,-72.2268)
new('pol-109','MA','Town of Acton','Temporary data center moratorium through 2028-05-03 (Town Meeting Article 2)','Town Meeting passed Article 2 by 296-46 (two-thirds required). The moratorium runs through 2028-05-03.','adopted (in effect)','2026-12',True,[src('Town Meeting Article 2: temporary moratorium on data centers','The Acton Exchange','2026-12-12','https://www.actonexchange.org/town-meeting-article-2-temporary-moratorium-on-data-centers/')],42.4851,-71.4328)
new('pol-110','ME','Town of Hollis','180-day data center moratorium','A special town meeting approved the moratorium 98-1. It took effect immediately and gives the town 180 days to develop regulations; it can be extended.','adopted (in effect)','2026-12',True,[src('Hollis voters overwhelmingly approve 6-month data center moratorium','WGME','2026-12-09','https://wgme.com/news/local/hollis-voters-overwhelmingly-approve-6-month-data-center-moratorium')],43.6087,-70.6345)
new('pol-111','ME','City of Old Town','Six-month moratorium on data centers in industrial zones','The City Council passed the moratorium unanimously on 2026-10-05, retroactive to 2026-09-08. It is set to expire in March 2027, with an extension to June possible.','adopted (in effect)','2026-10-05',True,[src('Old Town passes data center ban','Bangor Daily News','2026-10-05','https://www.bangordailynews.com/2026/10/05/bangor/bangor-government/old-town-passes-data-center-ban/')],44.9342,-68.6453)
new('pol-112','ME','City of Brewer','Zoning allowing data centers up to 20 MW','The City Council voted unanimously in May 2026 to allow data centers of up to 20 MW. On 2026-12-08 it held off on changes that would allow up to 50 MW until the state Data Center Advisory Council reports by 2027-01-29.','adopted (zoning limit in effect; increase to 50 MW on hold)','2026-05',True,[src('Brewer holds off on larger data centers','Bangor Daily News','2026-12-09','https://www.bangordailynews.com/2026/12/09/bangor/bangor-government/brewer-maine-data-center-vote-dani-ohalloran/')],44.7967,-68.7614)
new('pol-113','MA','Town of Sutton','Citizen petition to prohibit data centers in all zoning districts, and a Select Board moratorium','A Special Town Meeting on 2027-01-04 (7 pm, Romasco Gym; snow date 2027-01-06) takes up a citizen petition to prohibit data centers in all zoning districts and a moratorium proposed by the Select Board, reported as 18 months by WBUR. The Kraft Group and Unified Global Packaging have proposed about 10 buildings of roughly 250,000 sq ft each, about $16 billion and up to 900 MW.','pending (Special Town Meeting 2027-01-04)','2027-01-04',False,[src('Special Town Meeting','Town of Sutton','2026-12','https://www.suttonma.gov/470/Special-Town-Meeting'),src('Sutton voters to weigh ban on Kraft Group AI data center complex','WBUR','2026-12-08','https://www.wbur.org/news/2026/12/08/massachusetts-sutton-kraft-group-ai-data-center-complex-ban')],42.1501,-71.7631)
new('pol-114','ME','State of Maine (Data Center Advisory Council)','Draft recommendations on data centers','The draft has 39 recommendations, including that data centers over 20 MW need a state-approved plan to meet Maine\'s 100 percent clean electricity goal for 2040, and that public officials be barred from signing nondisclosure agreements with developers. The final report to Gov.-elect Pingree and lawmakers is due 2027-01-29. Sen. Grohoski refiled a bill to ban data centers through 2027-11-01.','draft (final report due 2027-01-29)','2026-12-05',False,[src('Maine\'s proposed data center rules','Bangor Daily News','2026-12-05','https://www.bangordailynews.com/2026/12/05/politics/state-politics/maines-proposed-data-center-rules-joam40zk0w/')],44.3106,-69.7795)
new('pol-115','NH','State of New Hampshire (Legislature)','LSR 2027-0002, establishing a temporary moratorium on data centers','Legislative service request by Rep. Thomas Cormen, with co-sponsors Zoe Manos, Jodi Newell and Terri O\'Rorke, for the 2027 session.','proposed (2027 session)','2026-12',False,[src('LSR 2027-0002','New Hampshire General Court','2026-12','https://gc.nh.gov/lsr_search/LSR_Results.aspx?lsr=2027-0002')],43.2067,-71.5381)
new('pol-116','MA','ISO New England (regional grid operator)','Large-load tariff filing at FERC, Docket ER27-484','Filed 2026-11-13 with NEPOOL and the transmission owners: three services for large loads (firm, interim and non-firm), applications from 2027-06-01 and service from 2028-06-01. Firm service is conditioned on bringing new power supply; non-firm service can be curtailed.','pending at FERC','2026-11-13',False,[src('RTOs and ISOs answer FERC\'s large load orders','Holland & Knight','2026-11-24','https://www.hklaw.com/en/insights/publications/2026/11/rtos-isos-answer-fercs-large-load-orders'),src('Large loads integration','ISO New England','2026-12','https://www.iso-ne.com/committees/key-projects/large-loads-integration-key-project')],42.2045,-72.6162)
# --- projects
PR={x['id']:x for x in D['projects']}
for x in D['projects']:
    if 'Massena' in x['municipality']:
        for k in ('status_detail','latest_event','notes'):
            if isinstance(x.get(k),str): x[k]=x[k].replace('316 generators','64 generators (cut from 314)').replace('316 backup','64 backup')
    if x['municipality'].startswith('Lansing'):
        x['latest_event_date']='2026-12-02'; x['latest_event']='TeraWulf now plans one building of about 332,000 sq ft, still up to about 300 MW, with updated plans due in February 2027 (FingerLakes1). The town ban is not in effect while a protest petition is reviewed.'
m2=json.dumps(D,ensure_ascii=False,separators=(',',':'))
r=r[:m.start(2)]+m2+r[m.end(2):]
# --- clock rows
i=r.find('id="clock"'); cm=re.search(r'<script type="application/json">(.*?)</script>',r[i:],re.S); C=json.loads(cm.group(1))
rows=C['rows']
def crow(j,st,action,ad,term,exp,basis,url): return dict(jurisdiction=j,state=st,action=action,adopted_date=ad,term_days=term,expires_estimate=exp,expiry_basis=basis,source_url=url)
for x in rows:
    if x['jurisdiction']=='Town of Gorham': x.update(action='Six-month data center moratorium, extended 180 days',expires_estimate='2027-05-30',expiry_basis='first term plus a 180-day extension approved in November 2026; reported as running to May 2027',source_url=GOR['url'])
    if x['jurisdiction']=='City of Bangor': x.update(action=x['action']+', extended six months',expires_estimate='2027-04-10',expiry_basis='180 days from adoption plus a six-month extension on 2026-09-28',source_url=BAN['url'])
rows=[x for x in rows if x['jurisdiction'] not in ('Town of Templeton',)]
rows+= [crow('Town of Cromwell','CT','Six-month data center moratorium','2026-12-03','182','2027-06-03','six months from adoption; it takes effect 15 days after publication, so the end will fall somewhat later',CTM['url']),
 crow('City of Northampton','MA','Yearlong data center moratorium','2026-11-05','365','2027-11-05','adopted date plus stated term',NOH['url']),
 crow('City of Easthampton','MA','18-month data center moratorium','2026-10-07','548','2028-04-07','adopted date plus stated term; ends earlier if zoning is amended',EAS['url']),
 crow('City of Greenfield','MA','365-day data center moratorium','2026-09-16','365','2027-09-16','adopted date plus stated term; one 180-day extension allowed',GRE['url']),
 crow('Town of Templeton','MA','Data center moratorium, extended from 360 to 480 days','2026-05-13','480','2027-09-05','480 days counted from the 2026-05-13 Town Meeting vote; the town gives no end date',TEM['url']),
 crow('Town of Athol','MA','One-year data center moratorium','2026-11-30','','2027-12-31','end date stated in the measure','https://atholdailynews.com/2026/12/01/athol-voters-approve-data-center-moratorium/'),
 crow('Town of Acton','MA','Temporary data center moratorium','2026-12','','2028-05-03','end date stated in the measure','https://www.actonexchange.org/town-meeting-article-2-temporary-moratorium-on-data-centers/'),
 crow('Town of Hollis','ME','180-day data center moratorium','2026-12','180','','adoption date not stated in the source','https://wgme.com/news/local/hollis-voters-overwhelmingly-approve-6-month-data-center-moratorium'),
 crow('City of Old Town','ME','Six-month moratorium in industrial zones','2026-10-05','182','2027-03-08','six months from the retroactive start, 2026-09-08','https://www.bangordailynews.com/2026/10/05/bangor/bangor-government/old-town-passes-data-center-ban/'),
 crow('City of Brewer','ME','Zoning allowing data centers up to 20 MW','2026-05','','','permanent rule; no term','https://www.bangordailynews.com/2026/12/09/bangor/bangor-government/brewer-maine-data-center-vote-dani-ohalloran/')]
C['rows']=rows
c2=r[i:].replace(cm.group(1),json.dumps(C,separators=(',',':')),1)
r=r[:i]+c2
r=r.replace("today=date('2026-12-03')","today=new Date(new Date().toISOString().slice(0,10)+'T00:00:00Z')")
r=r.replace("before December 3, 2026, so","before today, so").replace("Extensions have not been checked.`","Extensions are included where reported.`")
r=r.replace('Extensions have not been checked.</p>','Extensions are shown where a source reports them.</p>')
open(p,'w').write(r)
# --- definitions and the Power Line table
dp=R+'/definitions.json'; defs=json.load(open(dp))
for x in defs:
    if x['municipality']=='Cromwell':
        x.update(measure='Moratorium',adopted='2026-12-03',size_trigger='None stated',exemptions='None stated',source_type='News report',source_url=CTM['url'],notes='Six months, by the Planning and Zoning Commission; takes effect 15 days after publication.'); x.pop('not_counted',None)
NEW=[('MA','Northampton','Moratorium','2026-11-05','None stated','None stated',NOH['url'],'Yearlong. An exemption for 250 kW or less failed 7-1.'),
('MA','Easthampton','Moratorium','2026-10-07','None stated','Accessory server rooms under 2,500 sq ft',EAS['url'],'Eighteen months.'),
('MA','Greenfield','Moratorium','2026-09-16','None stated','None stated',GRE['url'],'365 days. Defines a data center as a use with more than 25 percent of floor area devoted to servers.'),
('MA','Templeton','Moratorium','2026-05-13','None stated','None stated',TEM['url'],'360 days, lengthened to 480 days on 2026-10-21.'),
('MA','Athol','Moratorium','2026-11-30','None stated','None stated','https://atholdailynews.com/2026/12/01/athol-voters-approve-data-center-moratorium/','One year, to 2027-12-31. Vote 156-5.'),
('MA','Acton','Moratorium','2026-12','None stated','None stated','https://www.actonexchange.org/town-meeting-article-2-temporary-moratorium-on-data-centers/','Through 2028-05-03. Vote 296-46.'),
('ME','Hollis','Moratorium','2026-12','None stated','None stated','https://wgme.com/news/local/hollis-voters-overwhelmingly-approve-6-month-data-center-moratorium','180 days. Vote 98-1.'),
('ME','Old Town','Moratorium','2026-10-05','None stated','None stated','https://www.bangordailynews.com/2026/10/05/bangor/bangor-government/old-town-passes-data-center-ban/','Six months, industrial zones, retroactive to 2026-09-08.'),
('ME','Brewer','Zoning (limits use)','2026-05','Up to 20 MW allowed; larger not allowed.','None stated','https://www.bangordailynews.com/2026/12/09/bangor/bangor-government/brewer-maine-data-center-vote-dani-ohalloran/','A proposal to raise the limit to 50 MW is on hold until 2027-01-29.')]
have={(x['state'],x['municipality']) for x in defs}
for st,t,me,ad,sz,ex,u,note in NEW:
    if (st,t) not in have: defs.append(dict(state=st,municipality=t,measure=me,adopted=ad,definition='',size_trigger=sz,exemptions=ex,source_type='News report' if 'gov' not in u else 'Municipal',source_url=u,notes=note))
defs.sort(key=lambda x:(x['state'],x['municipality'])); json.dump(defs,open(dp,'w'),indent=1)
import csv
with open(R+'/definitions.csv','w',newline='') as f:
    keys=['state','municipality','measure','adopted','definition','size_trigger','exemptions','source_type','source_url','notes']
    w=csv.DictWriter(f,fieldnames=keys,extrasaction='ignore'); w.writeheader(); w.writerows(defs)
dw=R+'/data-workshop.html'; s=open(dw).read()
s=re.sub(r'(<td><b>Cromwell</b></td><td>)Zoning \(permits use\)<br><span class="legend">Not counted: no limit in effect</span>(</td><td>.*?</td>)<td>None stated</td><td>None stated</td><td class="src"><a href="[^"]*"',
  lambda m:m.group(1)+'Moratorium<br><span class="legend">2026-12-03</span>'+'</td><td><span class="doc no">Not quoted</span><br><span class="legend">Six months, by the Planning and Zoning Commission; takes effect 15 days after publication.</span></td><td>None stated</td><td>None stated</td><td class="src"><a href="'+CTM['url']+'"',s,count=1,flags=re.S)
def row(st,town,measure,date,sz,ex,u,note,label):
    return f'<tr><td>{st}</td><td><b>{E(town)}</b></td><td>{E(measure)}<br><span class="legend">{date}</span></td><td><span class="doc no">Not quoted</span><br><span class="legend">{E(note)}</span></td><td>{E(sz)}</td><td>{E(ex)}</td><td class="src"><a href="{E(u)}" rel="noopener" style="white-space:nowrap">{label}</a></td></tr>\n'
for st,t,me,ad,sz,ex,u,note in NEW:
    if f'<td><b>{E(t)}</b>' in s: continue
    rows_=list(re.finditer(r'<tr><td>(\w\w)</td><td><b>(.*?)</b>.*?</tr>\n?',s,re.S))
    pos=next((x.start() for x in rows_ if (x.group(1),html.unescape(x.group(2)))>(st,t)),rows_[-1].end())
    s=s[:pos]+row(st,t,me,ad,sz,ex,u,note,'Municipal' if 'gov' in u else 'News')+s[pos:]
s=s.replace('(The table has','(The table has').replace('Cromwell and Peru are shown for reference and not counted','Peru is shown for reference and not counted')
open(dw,'w').write(s)
print('policy',len(D['policy']),'clock',len(rows),'defs',len(defs))
