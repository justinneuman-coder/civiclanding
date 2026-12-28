# Record update, December 28, 2026: verified items from the Dec 28 record check.
import re,json,os,html,csv
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site'); R=ROOT+'/record'
E=html.escape
p=R+'/index.html'; r=open(p).read()
m=re.search(r'(<script id="data" type="application/json">)(.*?)(</script>)',r,re.S); D=json.loads(m.group(2))
P={x['id']:x for x in D['policy']}
def src(title,outlet,date,url): return {'title':title,'outlet':outlet,'date':date,'url':url}
def addsrc(x,*ss):
    have={s['url'] for s in x['sources']}
    for s in ss:
        if s['url'] not in have: x['sources'].append(s)
NYA=src('S10642 actions (signed, Chapter 595; Approval Memo 110)','New York State Assembly','2026-12-23','https://nyassembly.gov/leg/?Actions=Y&Summary=Y&bn=S10642&term=2025')
NYG=src('Governor Hochul signs nation\'s strongest data center protections law','Office of the Governor','2026-12-24','https://www.governor.ny.gov/news/governor-hochul-signs-nations-strongest-data-center-protections-law')
NYS=src('Statement from Senator Kristen Gonzalez on the signing','New York State Senate','2026-12-24','https://www.nysenate.gov/newsroom/press-releases/2026/kristen-gonzalez/statement-senator-kristen-gonzalez-signing')
FL1=src('Hochul signs data center law: what it protects, and what it leaves open','FingerLakes1','2026-12-24','https://www.fingerlakes1.com/2026/12/24/hochul-signs-data-center-law-protections-limitations/')
WWNY=src('No data: Massena project not happening for now after Gov. signs new law','WWNY','2026-12-24','https://www.wwnytv.com/2026/12/24/no-data-massena-project-not-happening-now-after-gov-signs-new-law/')
WENY=src('Town of Lansing rescinds data center ban','WENY','2026-12-16','https://www.weny.com/news/town-of-lansing-rescinds-data-center-ban/article_4a21e748-4839-484a-a512-8a68c3e7ac5c.html')
ITC=src('Lansing rescinds data center ban','Ithaca Times','2026-12-17','https://www.ithaca.com/news/lansing-rescinds-data-center-ban/article_8f1be86e-8aee-4c50-ba48-2a4fd55bafd4.html')
LYS=src('Town Board meeting agenda, November 5, 2026','Town of Lysander','2026-11-05','https://lysanderny.gov/sites/default/files/2026-11/11-5-2026_agenda.pdf')
PLA=src('Plattsburgh officials pass data center moratorium','WCAX','2026-12-18','https://www.wcax.com/2026/12/18/plattsburgh-officials-pass-data-center-moratorium/')
PLA2=src('Town of Plattsburgh passes data center moratorium','Press-Republican','2026-12-18','https://www.pressrepublican.com/news/town-of-plattsburgh-passes-data-center-moratorium/article_8914a6cd-831a-45f5-a2b3-09e7bee53dad.html')
CRW1=src('Cromwell considers ban on tax incentives for data centers','WFSB','2026-12-15','https://www.wfsb.com/2026/12/15/cromwell-considers-ban-tax-incentives-data-centers/')
CRW2=src('Cromwell Planning and Zoning to consider ban on data centers','NBC Connecticut','2026-12-15','https://www.nbcconnecticut.com/news/local/cromwell-planning-and-zoning-to-consider-ban-on-data-centers/3806233/')
CRW3=src('Amid data center moratorium, Cromwell council votes not to give future facilities tax incentives','WTNH','2026-12-16','https://www.wtnh.com/news/connecticut/middlesex/amid-data-center-moratorium-cromwell-council-votes-not-to-give-future-facilities-tax-incentives/')
CTM=src('CT lawmakers say they must confront data center issues in 2027','CT Mirror','2026-12-24','https://ctmirror.org/2026/12/24/data-center-legislation-ct-2027/')
ELL=src('Ellington approves one-year pause on data center applications','Patch','2026-11-30','https://patch.com/connecticut/ellington-somers/ellington-approves-one-year-pause-data-center-applications')
NSM=src('Recap: North Smithfield pauses data center permits','Uprise RI','2026-12-22','https://upriseri.com/article/recap-north-smithfield-pauses-data-center-permits-conditionally-licenses-flea-market/')
NKI=src('Recap: North Kingstown Council bans data centers','Uprise RI','2026-12-15','https://upriseri.com/article/recap-north-kingstown-council-bans-data-centers-advances-immigrant-protection-rule/')
PVD=src('Providence order keeps data centers out under current zoning','Uprise RI','2026-11-24','https://upriseri.com/article/providence-order-keeps-data-centers-out-under-current-zoning/')
PVD2=src('Providence seeks to put guardrails on data center development','ecoRI News','2026-12-01','https://ecori.org/providence-seeks-to-put-guardrails-on-data-center-development/')
WES=src('Land Court pauses Servistar appeal over Westfield data center permit','MassLive','2026-12-17','https://www.masslive.com/westfieldnews/2026/12/land-court-pauses-servistar-appeal-over-westfield-data-center-permit.html')
WES2=src('Land Court pauses Servistar permit appeal for Westfield data center','The Reminder','2026-12-18','https://thereminder.com/local-news/land-court-pauses-servistar-permit-appeal-for-westfield-data-center/')
SUT1=src('Sutton select board votes to move ahead with moratorium on data center','Boston Globe','2026-12-08','https://www.bostonglobe.com/2026/12/08/business/sutton-kraft-data-center-moratorium/')
SUT2=src('Jonathan Kraft: Data center will not be built if town doesn\'t want it','Worcester Telegram & Gazette','2026-12-22','https://www.yahoo.com/news/articles/jonathan-kraft-data-center-not-123115023.html')
SWA=src('\'Tenant\' would run Swansea AI facility. Petition could stall project','The Herald News','2026-12-16','https://www.heraldnews.com/story/news/2026/12/16/swansea-inference-point-ai-data-center-firm-holds-public-meeting/93248851007/')
MAR=src('Marlborough joins data center debate with proposed one-year moratorium','Community Advocate','2026-12-22','https://www.communityadvocate.com/marlborough/marlborough-joins-data-center-debate-with-proposed-one-year-moratorium-before-planning-board/article_87ea8428-6d6b-4feb-87ec-5cf13a89ded0.html')
HUD=src('Hudson voters approve one-year moratorium on data center development','Community Advocate','2026-11-18','https://www.yahoo.com/news/articles/hudson-voters-approve-one-moratorium-095905616.html')
GRA=src('Grafton voters crush data centers 114-12','Hoodline','2026-10','https://hoodline.com/2026/10/grafton-voters-crush-data-centers-114-12-joining-mass-towns-fighting-back/')
STO=src('October 19, 2026 Town Meeting motions and recommendations','Town of Stoneham','2026-10-19','https://www.stoneham-ma.gov/DocumentCenter/View/12729/Booklet-STM-26---FAB-comments-final-pdf')
SHR=src('Large data centers banned: Shrewsbury Town Meeting recap','Patch','2026-12-09','https://patch.com/massachusetts/shrewsbury/large-data-centers-banned-shrewsbury-town-meeting-recap')
SOU=src('Notice of Attorney General approval of by-law changes','Town of Southborough','2026-08-28','https://www.southboroughma.gov/DocumentCenter/View/6297/Notice-of-AG-approval-of-by-law-changes-and-AG-decision-as-posted-82826')
NAN=src('A gap in data center rules has Massachusetts town considering an 18-month pause','Eagle-Tribune','2026-12-13','https://www.newsbreak.com/news/5067410649683-a-gap-in-data-center-rules-has-massachusetts-town-considering-an-18-month-pause')
PIT=src('Pittsfield Council to see 2-year moratorium on data centers','iBerkshires','2026-10-23','https://www.iberkshires.com/story/84257/Pittsfield-Council-to-See-2-Year-Moratorium-on-Data-Centers.html')
KEE=src('01/07/2027 public hearing, Ordinance O-2026-17-A (moratorium on large-scale data center uses)','City of Keene','2026-12-21','https://keenenh.gov/news/01-07-2027-public-hearing-ordinance-o-2026-17-a-relating-to-establishing-a-moratorium-on-large-scale-data-center-uses/')
PET=src('Peterborough barrels toward a data center ban','Monadnock Ledger-Transcript','2026-12-16','https://ledgertranscript.com/2026/12/16/residents-support-data-center-ban/')
BOW=src('Bow tweaks its data center pause ordinance to allow other development','Concord Monitor','2026-12-18','https://www.concordmonitor.com/2026/12/18/bow-tweaks-its-data-center-pause-ordinance-to-allow-other-development/')
POW=src('Pownal petition seeks town vote on a data center moratorium','Bennington Banner','2026-12-22','https://www.benningtonbanner.com/local-news/pownal-petition-seeks-town-vote-on-a-data-center-moratorium/5706317')
MEM=src('Maine advisory council recommends data center regulations','The Maine Monitor','2026-12-22','https://themainemonitor.org/advisory-council-recommends-data-center-regulations/')
MEP=src('Maine panel offers regulations for new Maine data centers','Maine Public','2026-12-17','https://www.mainepublic.org/climate/2026-12-17/maine-panel-offers-regulations-for-new-maine-data-centers')
JAY=src('$1B Jay data center proposal draws large crowd','Central Maine','2026-12-10','https://www.centralmaine.com/2026/12/10/1b-jay-data-center-proposal-draws-large-crowd/')
PPH=src('Which Maine towns and cities have banned data centers?','Portland Press Herald','2026-11-19','https://www.pressherald.com/2026/11/19/which-maine-towns-and-cities-have-banned-data-centers-2/')
BRU=src('Agenda item backup: moratorium extension','Town of Brunswick','2026-11-02','https://www.brunswickme.gov/AgendaCenter/ViewFile/Item/4394?fileID=37339')
WEL=src('Wells Select Board meeting, December 8, 2026 (meeting summary)','MyTownView','2026-12-08','https://mytownview.com/maine/york/wells/meetings/19661-wells-select-board-2026-12-08')
SBW=src('South Berwick council considers 180-day data center moratorium extension (meeting summary)','Citizen Portal','2026-12-22','https://citizenportal.ai/articles/13219463/maine/york-county/south-berwick/south-berwick-council-considers-180-day-data-center-moratorium-extension')
CON=src('Letter: Proposed micro data center hiding in the dark','Concord Monitor (letter)','2026-12-15','https://www.concordmonitor.com/2026/12/15/letter-proposed-micro-data-center-hiding-in-the-dark/')

# --- New York
P['pol-72'].update(status='signed into law 2026-12-23 (Chapter 595 of 2026); chapter amendments announced, not yet passed',adopted=True,date='2026-12-23',
  summary=P['pol-72']['summary'].split(' Delivered to the Governor on 2026-12-11.')[0]+' Delivered to the Governor on 2026-12-11 and signed on 2026-12-23 as Chapter 595 of the Laws of 2026, with Approval Memo 110. As signed, the law pauses DEC permits for data centers of 20 MW or more for one year. The Governor also announced a chapter amendment, which is not law until the Legislature passes it, expected in January 2027. Its announced terms include a 36 MW hyperscale threshold for the pause and hearings, a pause lasting until six months after the state finishes its generic environmental impact statement (described by the administration as through 2027), an end to state sales tax breaks at 20 MW or more, and at least $1 million per megawatt from hyperscale data centers to a community investment fund.')
addsrc(P['pol-72'],NYA,NYG,NYS,FL1)
P['pol-57']['summary']+=' On 2026-12-23 the Governor signed S10642/A11560 (Chapter 595), which sets its own one-year pause on DEC permits for data centers of 20 MW or more.'
addsrc(P['pol-57'],NYA)
for a,b in (('pol-58','pol-57'),('pol-28','pol-27')):
    addsrc(P[b],*P[a]['sources'])
D['policy']=[x for x in D['policy'] if x['id'] not in ('pol-58','pol-28')]
P['pol-23'].update(status='rescinded 2026-12-16; moratorium language requested',adopted=False,action='Town Board zoning ban on data centers (voted 3-2 on 2026-11-18), rescinded 2026-12-16',
  summary=P['pol-23']['summary']+' On 2026-12-16 the board voted 4-1 to rescind the ban after the protest petition was found valid, and asked town attorneys to draft moratorium language. A one-year pause has been proposed and the supervisor said she would support it; no moratorium has been adopted or scheduled for a hearing.')
addsrc(P['pol-23'],WENY,ITC)
P['pol-81'].update(status='adopted (extended to 2027-05-05)',adopted=True,action=P['pol-81']['action']+', extended to 2027-05-05',
  summary=P['pol-81']['summary'].replace(' The six-month term ran to about 2026-11-07, and no local extension has been reported; later coverage describes the proposal under the state pause (New York Executive Order 62).','')+' On 2026-11-05, after a public hearing, the Town Board extended the moratorium to 2027-05-05.',extended_to='2027-05-05')
addsrc(P['pol-81'],LYS)
# --- Connecticut
P['pol-0']['summary']=P['pol-0']['summary'].replace(' A hearing on a zoning text amendment that would narrow the definition of a data center and limit size and location was continued to 2026-12-17.','')+' On 2026-12-15 the Town Council unanimously passed an ordinance barring tax abatements and incentives for data centers. A resident\'s zoning text amendment application was withdrawn and the 2026-12-17 hearing was canceled. Commissioners asked for draft language treating data storage as a space of no more than 400 sq ft inside an existing building, by special permit, for discussion on 2027-01-05; nothing has been adopted.'
addsrc(P['pol-0'],CRW1,CRW2,CRW3)
P['pol-10']['summary']+=' In December 2026, House Speaker Matt Ritter floated a five- or six-month statewide moratorium starting in January 2027. A spokesperson for Gov. Lamont said he supports repealing the 2021 data center tax incentives, but stopped short of endorsing a statewide moratorium.'
addsrc(P['pol-10'],CTM)
# --- Massachusetts
P['pol-113']['summary']=P['pol-113']['summary'].replace('a moratorium proposed by the Select Board, reported as 18 months by WBUR','a Select Board moratorium (Article 1) running through 2028-08-16, a date the Select Board backed 4-0 on 2026-12-08')+' In an interview aired 2026-12-21, Kraft Group president Jonathan Kraft said: "We\'re not gonna build a data center in Sutton unless the town invites us to do it."'
P['pol-113']['summary']=P['pol-113']['summary'].replace('(7 pm, Romasco Gym;','(7 pm;')
addsrc(P['pol-113'],SUT1,SUT2)
# --- Maine
P['pol-114'].update(action='Data Center Advisory Council recommendations',status='final recommendations agreed 2026-12-17 (report due 2027-01-29)',date='2026-12-17',
  summary=P['pol-114']['summary'].replace('The draft has 39 recommendations, including','At its final meeting on 2026-12-17 the council settled on 50 recommendations, up from 39 in the draft. The draft included')+' Lawmakers have until 2027-01-07 to submit bill titles.')
addsrc(P['pol-114'],MEM,MEP)
P['pol-18'].update(action='180-day data center moratorium retroactive to 2026-07-14 (ends about 2027-01-10)',summary=P['pol-18']['summary']+'. Counted from the retroactive start, the term ends about 2027-01-10. A 180-day extension to 2027-07-09 has been proposed; no vote on it has been reported.')
addsrc(P['pol-18'],PPH,SBW)
P['pol-75'].update(status='adopted (extended)',extended_to='about 2027-05-27',summary=P['pol-75']['summary']+'. On 2026-11-16 the Town Council unanimously extended the moratorium by 180 days from its 2026-11-28 expiry, to about 2027-05-27.')
addsrc(P['pol-75'],BRU)
P['pol-4'].update(status='adopted (extended)',extended_to='about 2027-06-11',summary=P['pol-4']['summary']+'. A meeting summary reports that the Select Board voted 5-0 on 2026-12-08 to extend the moratorium by 180 days past its mid-December expiry; town minutes were not yet posted.')
addsrc(P['pol-4'],WEL)
P['pol-74']['summary']=P['pol-74']['summary'].replace('maximum allowed Town officials','maximum allowed. Town officials')
P['pol-92']['summary']=P['pol-92']['summary'].replace('data center requests The City Council','data center requests. The City Council')
# --- New Hampshire and Vermont
P['pol-1']['summary']+=' On 2026-12-17 the Planning Board raised the power threshold from 1 MW to 5 MW, after concern that 1 MW would catch small manufacturers.'
P['pol-1']['status']='proposed (second hearing 2027-01-07, on a 5 MW threshold; voters decide at March 2027 Town Meeting)'
addsrc(P['pol-1'],BOW)
P['pol-11'].update(action='Proposed data center moratorium; petition for a March 2027 advisory vote',status='proposed (petition for a 2027-03-02 advisory article)',
  summary=P['pol-11']['summary'].replace('; no vote scheduled','')+' On 2026-12-10 a Select Board motion to advance an interim bylaw pausing data centers died for lack of a second. Supporters are petitioning to put an advisory article on the 2027-03-02 Town Meeting ballot asking whether the Select Board should adopt a two-year interim zoning moratorium on data centers capable of using more than 1 MW.')
addsrc(P['pol-11'],POW)
# --- new rows
def new(id,st,j,action,summary,status,date,adopted,sources,lat,lng):
    D['policy'].append(dict(id=id,state=st,jurisdiction=j,action=action,summary=summary,status=status,date=date,sources=sources,lat=lat,lng=lng,adopted=adopted))
new('pol-117','NY','Town of Plattsburgh (Clinton County)','One-year moratorium on data centers above 2 MW','The Town Board unanimously passed a one-year moratorium on data centers above 2 MW on 2026-12-17. (The City of Plattsburgh has its own rules; see the separate entry.)','adopted (in effect)','2026-12-17',True,[PLA,PLA2],44.6995,-73.4529)
new('pol-118','CT','Town of Ellington','One-year pause on data center and battery storage applications','The Planning and Zoning Commission unanimously approved a one-year pause on accepting, reviewing and processing applications for data centers and battery energy storage systems on 2026-11-23.','adopted (in effect)','2026-11-23',True,[ELL],41.9043,-72.4698)
new('pol-119','RI','Town of North Smithfield','Emergency 120-day hold on data center permits and approvals','The Town Council approved an emergency ordinance on 2026-12-21 holding data center permits and approvals for 120 days while the town writes zoning rules. The council was told 120 days is the longest allowed and cannot be extended.','adopted (in effect)','2026-12-21',True,[NSM],41.9668,-71.5495)
new('pol-120','RI','Town of North Kingstown','Zoning ban on data centers in all town zones','The Town Council approved a zoning amendment on 2026-12-14 prohibiting data centers in all town zones. It does not change what Quonset Business Park\'s own rules allow.','adopted (in effect)','2026-12-14',True,[NKI],41.5501,-71.4662)
new('pol-121','RI','City of Providence','Mayoral executive order: current zoning prohibits data centers','Mayor Brett Smiley signed an executive order on 2026-11-23 reaffirming that current zoning prohibits data centers as a principal use citywide, and directing city departments to draft a data center policy.','adopted (executive order)','2026-11-23',True,[PVD,PVD2],41.824,-71.4128)
new('pol-122','MA','Town of Hudson','Data center moratorium through 2027-12-31','A Special Town Meeting on 2026-11-16 unanimously approved a data center moratorium running through 2027-12-31.','adopted by Town Meeting','2026-11-16',True,[HUD],42.3918,-71.5662)
new('pol-123','MA','Town of Grafton','Zoning ban on data centers in all districts','Town Meeting voted 114-12 on 2026-10-19 to prohibit data centers in all zoning districts. As of 2026-12-22 the bylaw was awaiting Attorney General approval.','adopted by Town Meeting (Attorney General approval pending)','2026-10-19',True,[GRA,MAR],42.207,-71.6856)
new('pol-124','MA','Town of Stoneham','Data center moratorium until 2028-07-01','Town Meeting in October 2026 approved, by a near-unanimous vote, a moratorium on data centers lasting until 2028-07-01 or until Town Meeting enacts data center zoning, whichever comes first.','adopted by Town Meeting','2026-10-19',True,[STO],42.4801,-71.0995)
new('pol-125','MA','Town of Shrewsbury','Zoning cap: data centers above 6 MW prohibited','Town Meeting voted 153-14 on 2026-12-07 to prohibit data centers with maximum electrical demand above 6 MW. Facilities above 500 kW and up to 6 MW need a special permit; those under 500 kW are allowed by right.','adopted by Town Meeting','2026-12-07',True,[SHR],42.2959,-71.7128)
new('pol-126','MA','Town of Southborough','Data center zoning: special permit and 50,000 sq ft building cap','The 2026-04-11 Annual Town Meeting adopted Article 17, requiring a Planning Board special permit for data centers in the Industrial Park district, with a 50,000 sq ft building cap, noise and screening rules and neighborhood meetings. The Attorney General approved it on 2026-08-28, cautioning that the neighborhood-meeting step cannot limit an applicant\'s right to file.','adopted (in effect)','2026-04-11',True,[SOU],42.3057,-71.5245)
new('pol-127','MA','City of Marlborough','Proposed one-year data center moratorium','On 2026-12-07 the City Council voted 11-0 to refer a proposed moratorium to its Urban Affairs Committee and the Planning Board and to advertise a public hearing, set for 2027-01-11 at 8 pm. The pause would last one year or until the council adopts data center zoning, with one possible extension of up to 180 days.','proposed (public hearing 2027-01-11)','2027-01-11',False,[MAR],42.3459,-71.5523)
new('pol-128','MA','Town of North Andover','Proposed 18-month data center pause','The Planning Board discussed a draft 18-month moratorium on 2026-12-01 and 2026-12-15. Nothing has been adopted.','proposed','2026-12-15',False,[NAN],42.6987,-71.1351)
new('pol-129','MA','City of Pittsfield','Proposed data center moratorium to 2028-12-31','The Community Development Board petitioned for a moratorium running to 2028-12-31 or until the City Council adopts data center rules, and endorsed it in October 2026. It was before a council committee in November; no final council vote has been reported.','proposed','2026-10-23',False,[PIT],42.4501,-73.2454)
new('pol-130','NH','City of Keene','Proposed one-year moratorium on large-scale data centers (Ordinance O-2026-17-A)','The City Council holds a public hearing on 2027-01-07 at 7 pm. The draft covers facilities over 20,000 sq ft needing more than 5 MW at peak.','proposed (public hearing 2027-01-07)','2027-01-07',False,[KEE],42.9337,-72.2781)
new('pol-131','NH','Town of Peterborough','Proposed zoning ban on data centers (May 2027 warrant)','The Planning Board unanimously approved zoning language banning data centers in all districts, for the May 2027 Town Meeting. A public hearing on the final wording is still ahead.','proposed (May 2027 Town Meeting)','2026-12-16',False,[PET],42.8707,-71.9518)
# --- projects
for x in D['projects']:
    i_=x['id']
    if i_=='ny-massena-nydig-alcoa-east':
        x.update(status='on_hold',latest_event_date='2026-12-24',latest_event='WWNY reported that the chair of Massena\'s data center focus group said the project is "no longer happening at this time," after the state law was signed. The developer had not confirmed this; NYDIG\'s CFO did not respond to WWNY.'); addsrc(x,WWNY)
    if i_=='ny-lansing-terawulf-cayuga-data':
        x.update(latest_event_date='2026-12-16',latest_event='The Town Board voted 4-1 to rescind its November ban after a valid protest petition, and asked attorneys to draft moratorium language. TeraWulf plans one building of about 332,000 sq ft, up to about 300 MW, with updated plans due in February 2027.'); addsrc(x,WENY,ITC)
    if i_=='ct-cromwell-global-common-geer-st':
        x['status_detail']='No formal application filed. The Planning and Zoning Commission adopted a six-month moratorium on 2026-12-03, and the Town Council barred tax incentives for data centers on 2026-12-15. A 400 sq ft accessory-use limit is to be discussed 2027-01-05.'
        x.update(latest_event_date='2026-12-15',latest_event='The Town Council unanimously passed an ordinance barring tax abatements and incentives for data centers. The resident text amendment was withdrawn and the 2026-12-17 hearing canceled.'); addsrc(x,CRW1,CRW3)
    if i_=='ma-westfield-servistar':
        x['status_detail']=x['status_detail'].split(' Servistar had 20 days to appeal.')[0]+' Servistar appealed to the Land Court on 2026-11-04. On 2026-12-16 the court paused the case so the Zoning Board of Appeals can act first, with a hearing tentatively set for 2027-01-06. A one-year city moratorium (July 2026) bars new applications until July 2027.'
        x.update(latest_event_date='2026-12-16',latest_event='The Land Court paused Servistar\'s appeal so the Zoning Board of Appeals can act first (hearing tentatively 2027-01-06). Eight residents living within a quarter mile have moved to intervene; the parties must state their positions by 2027-01-15.'); addsrc(x,WES,WES2)
    if i_=='ma-sutton-kraft-data-center':
        x.update(latest_event_date='2026-12-21',latest_event='Jonathan Kraft said in an interview that the company will not build in Sutton unless the town invites it. The Special Town Meeting on 2027-01-04 takes up a moratorium through 2028-08-16 (Article 1) and a citizen-petition ban (Article 2).'); addsrc(x,SUT1,SUT2)
    if i_=='me-jay-androscoggin-mill-sentinel':
        x.update(latest_event_date='2026-12-10',latest_event='A permit application sent to the Maine DEP in November was accepted for processing; there is no final approval. A 2026-12-10 open house drew more than 100 people. The site has an existing 82 MW substation; developers describe about 80 MW and about $1 billion.'); addsrc(x,JAY,MEM)
    if i_=='ma-swansea-edge-inference-point':
        x.update(latest_event_date='2026-12-14',latest_event='Edge Inference held a public information session on 2026-12-14 for a data center inside the Prime Storage building at 262 Swansea Mall Drive (about 2.5 MW at first, 20 MW at most). The CEO said a tenant he is barred from naming would run it. A petition with about 250 signatures seeks a special Town Meeting on a moratorium.'); addsrc(x,SWA)
    if i_=='nh-concord-locke-road-micro':
        x['status_detail']='Planning Board review postponed again. A reader letter in the Concord Monitor (2026-12-15) says the item is on the January 2027 agenda; the Record has not confirmed a date. Mayor Byron Champlin has said the city is not considering a moratorium or ban.'
        x.update(latest_event_date='2026-12-15',latest_event='Review reported postponed to the January 2027 Planning Board agenda (reader letter; date not confirmed).'); addsrc(x,CON)
m2=json.dumps(D,ensure_ascii=False,separators=(',',':'))
r=r[:m.start(2)]+m2+r[m.end(2):]
# --- clock
i=r.find('id="clock"'); cm=re.search(r'<script type="application/json">(.*?)</script>',r[i:],re.S); C=json.loads(cm.group(1))
rows=C['rows']
def crow(j,st,action,ad,term,exp,basis,url): return dict(jurisdiction=j,state=st,action=action,adopted_date=ad,term_days=term,expires_estimate=exp,expiry_basis=basis,source_url=url)
for x in rows:
    j=x['jurisdiction']
    if j=='Town of South Berwick': x.update(expires_estimate='2027-01-10',expiry_basis='180 days from the retroactive start, 2026-07-14; a 180-day extension has been proposed',source_url=PPH['url'])
    if j=='Town of Brunswick': x.update(action=x['action']+', extended 180 days',expires_estimate='2027-05-27',expiry_basis='first term to 2026-11-28 plus a 180-day extension approved 2026-11-16',source_url=BRU['url'])
    if j=='Town of Wells': x.update(action='180-day data center moratorium, extended 180 days (reported)',expires_estimate='2027-06-11',expiry_basis='first term to 2026-12-13 plus a 180-day extension reported in a 2026-12-08 meeting summary',source_url=WEL['url'])
rows+=[crow('Town of Lysander','NY','Six-month moratorium on data storage centers, extended','2026-05-07','','2027-05-05','end date of the extension approved 2026-11-05',LYS['url']),
 crow('State of New York (Legislature and Governor)','NY','S10642/A11560 (Chapter 595 of 2026): one-year pause on DEC permits for data centers of 20 MW or more','2026-12-23','365','','one year from the law\'s effective date, which the Record has not confirmed; announced chapter amendments would change it',NYA['url']),
 crow('Town of Plattsburgh','NY','One-year moratorium on data centers above 2 MW','2026-12-17','365','2027-12-17','adopted date plus stated term',PLA['url']),
 crow('Town of Ellington','CT','One-year pause on data center and battery storage applications','2026-11-23','365','2027-11-23','adopted date plus stated term',ELL['url']),
 crow('Town of North Smithfield','RI','Emergency 120-day hold on data center permits','2026-12-21','120','2027-04-20','adopted date plus stated term; the council was told it cannot be extended',NSM['url']),
 crow('Town of North Kingstown','RI','Zoning ban on data centers','2026-12-14','','','permanent rule; no term',NKI['url']),
 crow('City of Providence','RI','Executive order: current zoning prohibits data centers','2026-11-23','','','permanent rule; no term',PVD['url']),
 crow('Town of Hudson','MA','Data center moratorium','2026-11-16','','2027-12-31','end date stated in the measure',HUD['url']),
 crow('Town of Grafton','MA','Zoning ban on data centers (Attorney General approval pending)','2026-10-19','','','permanent rule; no term',GRA['url']),
 crow('Town of Stoneham','MA','Data center moratorium','2026-10-19','','2028-07-01','end date stated in the measure; ends sooner if zoning is enacted',STO['url']),
 crow('Town of Shrewsbury','MA','Zoning cap: data centers above 6 MW prohibited','2026-12-07','','','permanent rule; no term',SHR['url']),
 crow('Town of Southborough','MA','Data center zoning: special permit, 50,000 sq ft cap','2026-04-11','','','permanent rule; no term',SOU['url'])]
C['rows']=rows
r=r[:i]+r[i:].replace(cm.group(1),json.dumps(C,separators=(',',':')),1)
open(p,'w').write(r)
# --- definitions and the Data Workshop table
dp=R+'/definitions.json'; defs=json.load(open(dp))
NEW=[('NY','Lysander','Moratorium','2026-05-07','None stated','None stated',LYS['url'],'Six months, extended on 2026-11-05 to 2027-05-05.'),
('NY','Plattsburgh (Town)','Moratorium','2026-12-17','Above 2 MW','Data centers of 2 MW or less',PLA['url'],'One year.'),
('CT','Ellington','Moratorium','2026-11-23','None stated','None stated',ELL['url'],'One year; also covers battery energy storage.'),
('RI','North Smithfield','Moratorium','2026-12-21','None stated','None stated',NSM['url'],'Emergency ordinance, 120 days; cannot be extended.'),
('RI','North Kingstown','Ban','2026-12-14','None stated','Quonset Business Park rules unchanged',NKI['url'],'All town zones.'),
('RI','Providence','Ban (existing zoning)','2026-11-23','None stated','None stated',PVD['url'],'Executive order reaffirming that current zoning prohibits data centers as a principal use.'),
('MA','Hudson','Moratorium','2026-11-16','None stated','None stated',HUD['url'],'Through 2027-12-31.'),
('MA','Grafton','Ban','2026-10-19','None stated','None stated',GRA['url'],'All districts; vote 114-12; Attorney General approval pending.'),
('MA','Stoneham','Moratorium','2026-10-19','None stated','None stated',STO['url'],'Until 2028-07-01 or data center zoning.'),
('MA','Shrewsbury','Zoning (limits use)','2026-12-07','Above 6 MW prohibited; 500 kW to 6 MW by special permit','Under 500 kW allowed by right',SHR['url'],'Vote 153-14.'),
('MA','Southborough','Zoning (limits use)','2026-04-11','50,000 sq ft building cap','None stated',SOU['url'],'Special permit in the Industrial Park district; Attorney General approved 2026-08-28.')]
have={(x['state'],x['municipality']) for x in defs}
for st,t,me,ad,sz,ex,u,note in NEW:
    if (st,t) not in have: defs.append(dict(state=st,municipality=t,measure=me,adopted=ad,definition='',size_trigger=sz,exemptions=ex,source_type='Municipal' if '.gov' in u else 'News report',source_url=u,notes=note))
defs.sort(key=lambda x:(x['state'],x['municipality'])); json.dump(defs,open(dp,'w'),indent=1)
with open(R+'/definitions.csv','w',newline='') as f:
    keys=['state','municipality','measure','adopted','definition','size_trigger','exemptions','source_type','source_url','notes']
    w=csv.DictWriter(f,fieldnames=keys,extrasaction='ignore'); w.writeheader(); w.writerows(defs)
dw=R+'/data-workshop.html'; s=open(dw).read()
def row(st,town,measure,date,sz,ex,u,note,label):
    return f'<tr><td>{st}</td><td><b>{E(town)}</b></td><td>{E(measure)}<br><span class="legend">{date}</span></td><td><span class="doc no">Not quoted</span><br><span class="legend">{E(note)}</span></td><td>{E(sz)}</td><td>{E(ex)}</td><td class="src"><a href="{E(u)}" rel="noopener" style="white-space:nowrap">{label}</a></td></tr>\n'
for st,t,me,ad,sz,ex,u,note in NEW:
    if re.search(rf'<tr><td>{st}</td><td><b>{re.escape(E(t))}</b>',s): continue
    rows_=list(re.finditer(r'<tr><td>(\w\w)</td><td><b>(.*?)</b>.*?</tr>\n?',s,re.S))
    pos=next((x.start() for x in rows_ if (x.group(1),html.unescape(x.group(2)))>(st,t)),rows_[-1].end())
    s=s[:pos]+row(st,t,me,ad,sz,ex,u,note,'Municipal' if '.gov' in u else 'News')+s[pos:]
open(dw,'w').write(s)
# --- text fixes elsewhere
for f in ['agreements.html','data/agreements.csv','data/agreements.json']:
    t=open(R+'/'+f).read().replace('Servistar Realities','Servistar Realties'); open(R+'/'+f,'w').write(t)
print('policy',len(D['policy']),'clock',len(rows),'defs',len([x for x in defs if not x.get('not_counted')]))
