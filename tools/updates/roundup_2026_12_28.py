# Weekly Roundup issue: December 15 to 28, 2026. Archives the previous issue.
import re,os,html
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site'); R=ROOT+'/record'
E=html.escape
old=open(R+'/roundup.html').read()
if 'December 15 to 28, 2026' in old: raise SystemExit('already built')
old=old.replace("governor\\'s","governor's")
# 1. archive the previous issue
arch=old.replace('https://civiclanding.com/record/roundup.html','https://civiclanding.com/record/roundup-2026-12-14.html')
arch=re.sub(r'<title>[^<]*</title>','<title>Weekly Roundup, November 24 to December 14, 2026 | Civic Landing</title>',arch,1)
arch=arch.replace('<p class="ru-date">','<p class="meta"><a class="text-link" href="roundup.html">Latest issue <span aria-hidden="true">→</span></a></p>\n<p class="ru-date">',1)
arch=arch.replace('Servistar Realities','Servistar Realties')
open(R+'/roundup-2026-12-14.html','w').write(arch)
def item(when,place,text,srcs,cls=''):
    s=' · '.join(f'<a href="{E(u)}" rel="noopener">{E(l)}</a>' for l,u in srcs)
    c=f' {cls}' if cls else ''
    return f'<article class="ru-item"><div class="ru-when{c}">{E(when)}</div><div><h3>{E(place)}</h3><p>{text}</p>'+(f'<p class="ru-src">{s}</p>' if s else '')+'</div></article>\n'
DECIDED=[
('Wednesday, December 23','New York State','Governor Hochul signed the Responsible Data Center Development Act (S10642/A11560) as Chapter 595 of the Laws of 2026. As signed, it pauses state environmental permits for data centers of 20 MW or more for one year. She also announced a chapter amendment that the Legislature is expected to take up in January: a 36 MW threshold for the pause, a pause lasting until six months after the state finishes its environmental review (described as through 2027), an end to state sales tax breaks at 20 MW and up, and at least $1 million per megawatt for host communities. None of the amendment is law yet.',[('NY Assembly bill record','https://nyassembly.gov/leg/?Actions=Y&Summary=Y&bn=S10642&term=2025'),('Office of the Governor, December 24','https://www.governor.ny.gov/news/governor-hochul-signs-nations-strongest-data-center-protections-law')]),
('Monday, December 21','North Smithfield, Rhode Island','The Town Council passed an emergency ordinance holding data center permits and approvals for 120 days while the town writes zoning rules. The council was told 120 days is the longest allowed and cannot be extended.',[('Uprise RI, December 22','https://upriseri.com/article/recap-north-smithfield-pauses-data-center-permits-conditionally-licenses-flea-market/')]),
('Thursday, December 17','Town of Plattsburgh, New York','The Town Board unanimously passed a one-year moratorium on data centers above 2 MW.',[('WCAX, December 18','https://www.wcax.com/2026/12/18/plattsburgh-officials-pass-data-center-moratorium/')]),
('Thursday, December 17','Bow, New Hampshire','The Planning Board raised the power threshold in its proposed one-year pause from 1 MW to 5 MW, after concern that 1 MW would catch small manufacturers. A second hearing is set for January 7.',[('Concord Monitor, December 18','https://www.concordmonitor.com/2026/12/18/bow-tweaks-its-data-center-pause-ordinance-to-allow-other-development/')]),
('Thursday, December 17','Maine','The state Data Center Advisory Council held its final meeting and settled on 50 recommendations, up from 39 in the draft. Its report is due January 29.',[('Maine Public, December 17','https://www.mainepublic.org/climate/2026-12-17/maine-panel-offers-regulations-for-new-maine-data-centers'),('The Maine Monitor, December 22','https://themainemonitor.org/advisory-council-recommends-data-center-regulations/')]),
('Wednesday, December 16','Lansing, New York','The Town Board voted 4 to 1 to rescind the data center ban it passed in November, after a landowner protest petition was found valid. It asked town attorneys to draft moratorium language; a one-year pause has been proposed, and none has been adopted.',[('WENY, December 16','https://www.weny.com/news/town-of-lansing-rescinds-data-center-ban/article_4a21e748-4839-484a-a512-8a68c3e7ac5c.html'),('Ithaca Times, December 17','https://www.ithaca.com/news/lansing-rescinds-data-center-ban/article_8f1be86e-8aee-4c50-ba48-2a4fd55bafd4.html')]),
('Wednesday, December 16','Westfield, Massachusetts','The Land Court paused Servistar Realties\' appeal of its permit-extension denial so the Zoning Board of Appeals can act first. Eight neighbors within a quarter mile have moved to intervene.',[('MassLive, December 17','https://www.masslive.com/westfieldnews/2026/12/land-court-pauses-servistar-appeal-over-westfield-data-center-permit.html')]),
('Tuesday, December 15','Cromwell, Connecticut','The Town Council unanimously barred tax abatements and incentives for data centers. A resident\'s zoning text amendment was withdrawn, and the December 17 hearing on it was canceled.',[('WFSB, December 15','https://www.wfsb.com/2026/12/15/cromwell-considers-ban-tax-incentives-data-centers/'),('WTNH','https://www.wtnh.com/news/connecticut/middlesex/amid-data-center-moratorium-cromwell-council-votes-not-to-give-future-facilities-tax-incentives/')]),
('Monday, December 14','North Kingstown, Rhode Island','The Town Council banned data centers in all town zones. The ban does not change what Quonset Business Park\'s own rules allow.',[('Uprise RI, December 15','https://upriseri.com/article/recap-north-kingstown-council-bans-data-centers-advances-immigrant-protection-rule/')]),
]
COMING=[
('Thursday, December 31','Massachusetts','Deadline under Executive Order 658 for the state to publish municipal guidance on data center development. No guidance had been published as of December 28.',[('Mass.gov, Executive Order 658','https://www.mass.gov/executive-orders/no-658-establishing-requirements-for-responsible-data-center-development-and-operations-in-massachusetts-to-protect-and-support-ratepayers-communities-and-the-environment')]),
('Monday, January 4','Sutton, Massachusetts','A Special Town Meeting at 7 p.m. takes up a Select Board moratorium through August 16, 2028 (Article 1) and a citizen petition to ban data centers in every zoning district (Article 2). On December 21, Kraft Group president Jonathan Kraft said the company won\'t build "unless the town invites us to do it."',[('Boston Globe, December 8','https://www.bostonglobe.com/2026/12/08/business/sutton-kraft-data-center-moratorium/'),('Worcester Telegram, December 22','https://www.yahoo.com/news/articles/jonathan-kraft-data-center-not-123115023.html')]),
('Tuesday, January 5','Cromwell, Connecticut','The Planning and Zoning Commission discusses draft language limiting data storage to 400 square feet inside an existing building, by special permit.',[('NBC Connecticut, December 15','https://www.nbcconnecticut.com/news/local/cromwell-planning-and-zoning-to-consider-ban-on-data-centers/3806233/')]),
('Wednesday, January 6 (tentative)','Westfield, Massachusetts','The Zoning Board of Appeals hearing on the Servistar matter. Parties must state their positions on the neighbors\' motion to intervene by January 15.',[('The Reminder, December 18','https://thereminder.com/local-news/land-court-pauses-servistar-permit-appeal-for-westfield-data-center/')]),
('Thursday, January 7','Keene, New Hampshire','The City Council holds a public hearing at 7 p.m. on a one-year moratorium on data centers over 20,000 square feet needing more than 5 MW at peak.',[('City of Keene','https://keenenh.gov/news/01-07-2027-public-hearing-ordinance-o-2026-17-a-relating-to-establishing-a-moratorium-on-large-scale-data-center-uses/')]),
('Thursday, January 7','Bow, New Hampshire','The Planning Board\'s second hearing on the one-year pause, now with a 5 MW threshold. Residents can weigh in on whether it goes on the March ballot.',[('Concord Monitor, December 18','https://www.concordmonitor.com/2026/12/18/bow-tweaks-its-data-center-pause-ordinance-to-allow-other-development/')]),
('Thursday, January 7','Maine','Deadline for lawmakers to submit bill titles for the session.',[('The Maine Monitor, December 22','https://themainemonitor.org/advisory-council-recommends-data-center-regulations/')]),
('About January 10','South Berwick, Maine','The 180-day moratorium, retroactive to July 14, runs out. A 180-day extension to July 9 has been proposed; no vote has been reported.',[('Portland Press Herald, November 19','https://www.pressherald.com/2026/11/19/which-maine-towns-and-cities-have-banned-data-centers-2/')]),
('Monday, January 11','Marlborough, Massachusetts','The City Council holds a public hearing at 8 p.m. on a one-year moratorium. On December 7 it voted 11 to 0 to send the proposal to committee and the Planning Board.',[('Community Advocate, December 22','https://www.communityadvocate.com/marlborough/marlborough-joins-data-center-debate-with-proposed-one-year-moratorium-before-planning-board/article_87ea8428-6d6b-4feb-87ec-5cf13a89ded0.html')]),
('January, no date set','New York State','The Legislature is expected to take up the chapter amendment to the new data center law.',[('FingerLakes1, December 24','https://www.fingerlakes1.com/2026/12/24/hochul-signs-data-center-law-protections-limitations/')]),
('Thursday, January 29','Maine','The Data Center Advisory Council\'s final report is due to the governor and lawmakers.',[('The Maine Monitor, December 22','https://themainemonitor.org/advisory-council-recommends-data-center-regulations/')]),
]
PROPOSED=[
('December 24','Connecticut','House Speaker Matt Ritter floated a five- or six-month statewide moratorium starting in January. A spokesperson for Governor Lamont said he supports repealing the 2021 data center tax incentives, but stopped short of backing a statewide pause.',[('CT Mirror, December 24','https://ctmirror.org/2026/12/24/data-center-legislation-ct-2027/')]),
('December 24','Massena, New York','The chair of the town\'s data center focus group told WWNY the NYDIG project is "no longer happening at this time," after the state law was signed. The developer has not confirmed this.',[('WWNY, December 24','https://www.wwnytv.com/2026/12/24/no-data-massena-project-not-happening-now-after-gov-signs-new-law/')]),
('December 22','Pownal, Vermont','A Select Board motion to advance a data center pause died for lack of a second on December 10. Supporters are petitioning for an advisory article on the March 2 Town Meeting ballot on a two-year moratorium for data centers able to use more than 1 MW.',[('Bennington Banner, December 22','https://www.benningtonbanner.com/local-news/pownal-petition-seeks-town-vote-on-a-data-center-moratorium/5706317')]),
('December 16','Peterborough, New Hampshire','The Planning Board unanimously approved zoning language banning data centers in all districts, for the May Town Meeting.',[('Monadnock Ledger-Transcript, December 16','https://ledgertranscript.com/2026/12/16/residents-support-data-center-ban/')]),
('December 14','Swansea, Massachusetts','Edge Inference held an information session on a data center inside the Prime Storage building on Swansea Mall Drive, about 2.5 MW at first and 20 MW at most. Its CEO said a tenant he cannot name would run it. A petition with about 250 signatures seeks a special Town Meeting on a moratorium.',[('The Herald News, December 16','https://www.heraldnews.com/story/news/2026/12/16/swansea-inference-point-ai-data-center-firm-holds-public-meeting/93248851007/')]),
('December 10','Jay, Maine','More than 100 people came to an open house on the data center proposed at the former Androscoggin Mill, which has an existing 82 MW substation. A permit application is under review at the Maine DEP.',[('Central Maine, December 10','https://www.centralmaine.com/2026/12/10/1b-jay-data-center-proposal-draws-large-crowd/')]),
]
CHANGES=[
('Correction','South Berwick, Maine','The moratorium clock showed an end date of April 11, counting from adoption. The moratorium is retroactive to July 14, so it ends about January 10. The clock now uses the retroactive start.','ru-correction'),
('Correction','Westfield, Massachusetts','The developer is Servistar Realties LLC, as in its own filings. The Record had also spelled it "Realities."','ru-correction'),
('Updated','Lysander, New York; Brunswick and Wells, Maine','All three moratoria were extended: Lysander to May 5, 2027 (town agenda), Brunswick by 180 days from November 28 (town documents), and Wells by 180 days on December 8 (a meeting summary; minutes not yet posted).','ru-updated'),
('Added','Ellington, Providence, Hudson, Grafton, Stoneham, Shrewsbury and Southborough','Measures adopted earlier this fall that the Record had missed. Shrewsbury prohibits data centers above 6 MW, and Southborough caps buildings at 50,000 square feet. Grafton\'s ban awaits the Attorney General.','ru-added'),
('Added','Marlborough, North Andover, Pittsfield, Keene and Peterborough','Proposed measures, now on the Record as pending.','ru-added'),
('Fixed','The Regional Record','Duplicate entries for New York\'s Executive Order 62 and the PSC proceeding were merged. Town pages that named state bodies rather than towns were removed, and two summaries that ran sentences together were fixed.','ru-updated'),
('Count','The Regional Record','The Record now counts 70 local measures adopted across New England and New York, up from 59. Thirteen of them draw a line by size.','ru-updated'),
('Checked, not changed','Chelmsford and Lanesborough, Massachusetts; Wilton, New Hampshire','Reports of a Chelmsford ban and of moratoria under discussion in Lanesborough and Wilton could not be confirmed from minutes or local news. They will be added when a source confirms them.','ru-to'),
]
body='<p class="ru-date">December 15 to 28, 2026 · New York Signs, and Towns Keep Pausing</p>'
s=old
s=re.sub(r'<p class="ru-date">.*?</p>',body,s,1)
s=re.sub(r'<a class="text-link" href="roundup-2026-11-23.html">Previous issue: November 16 to 23 <span aria-hidden="true">→</span></a>','<a class="text-link" href="roundup-2026-12-14.html">Previous issue: November 24 to December 14 <span aria-hidden="true">→</span></a>',s)
s=re.sub(r'<div class="stats">.*?</div></div>',f'<div class="stats"><div class="stat"><b>{len(DECIDED)}</b><span>decided</span></div><div class="stat"><b>{len(COMING)}</b><span>coming up</span></div><div class="stat"><b>{len(PROPOSED)}</b><span>proposed or reported</span></div><div class="stat"><b>{len(CHANGES)}</b><span>changes to the Record</span></div></div>',s,1)
NOTE='New York made its pause law on December 23, and the state\'s fight now moves to the January amendments. Lansing stepped back from its ban, Plattsburgh and North Smithfield stepped forward with pauses, and Bow moved its line from 1 to 5 megawatts. Sutton votes January 4.'
s=re.sub(r'(<div class="note">).*?(</div>)',lambda m:m.group(1)+NOTE+m.group(2),s,1)
a=s.find('<h2 id="decided">'); b=s.find('<h2 id="about">')
sec='<h2 id="decided">Decided</h2>\n'+''.join(item(*x) for x in DECIDED)+'<h2 id="coming">Coming up</h2>\n'+''.join(item(*x) for x in COMING)+'<h2 id="proposed">Proposed and reported</h2>\n'+''.join(item(*x) for x in PROPOSED)+'<h2 id="record">Changes to the Record</h2>\n'+''.join(item(w,p,t,[],c) for w,p,t,c in CHANGES)
s=s[:a]+sec+s[b:]
s=re.sub(r'(Week|Issue) of [A-Z][^."]*2026\.','Issue of December 15 to 28, 2026.',s)
s=s.replace('No battery storage decisions were found in these three weeks.','Ellington, Connecticut, paused battery storage applications along with data centers on November 23; it is added in this issue.')
open(R+'/roundup.html','w').write(s)
# 2. feed
f=open(R+'/feed.xml').read()
U='https://civiclanding.com/record/roundup.html'
strip=lambda t: E(re.sub(r'<[^>]+>','',html.unescape(t)))
PD='Mon, 28 Dec 2026 18:00:00 -0500'
items=f'<item><title>Weekly Roundup: December 15 to 28, 2026</title><link>{U}</link><guid isPermaLink="false">roundup-2026-12-28</guid><pubDate>{PD}</pubDate><description>New York signed its data center law; Lansing rescinded its ban; Plattsburgh and North Smithfield adopted pauses; Bow moved its line to 5 MW.</description></item>\n'
for i,(w,p,t,_) in enumerate(DECIDED):
    items+=f'<item><title>{strip(p)}: {strip(w)}</title><link>{U}#decided</link><guid isPermaLink="false">roundup-2026-12-28-{i+1}</guid><pubDate>{PD}</pubDate><description>{strip(t)}</description></item>\n'
f=f.replace('https://civiclanding.com/record/roundup.html</link><guid isPermaLink="false">roundup-2026-12-14','https://civiclanding.com/record/roundup-2026-12-14.html</link><guid isPermaLink="false">roundup-2026-12-14')
f=re.sub(r'(<lastBuildDate>)[^<]*',r'\g<1>'+PD,f)
k=f.find('<item>'); f=f[:k]+items+f[k:]
open(R+'/feed.xml','w').write(f)
# 3. homepage card
h=open(ROOT+'/index.html').read()
i=h.find('<a class="wk" href="record/roundup.html">'); j=h.find('</a>',h.find('Read the Roundup',i))+4
li=''.join(f'<li><b>{E(p)} · {E(w)}</b>{t.split(". ")[0].rstrip(".")}.</li>' for w,p,t,_ in [DECIDED[0],DECIDED[5],DECIDED[1]])
card=f'<a class="wk" href="record/roundup.html"><img class="wk-img" src="images/roundup-card.jpg" alt="" width="900" height="760" loading="lazy"><span class="wk-k">Weekly Roundup · December 15 to 28, 2026</span><h3>What towns decided</h3><ol>{li}</ol><span class="cl-go">Read the Roundup <span aria-hidden="true">→</span></span></a>'
h=h[:i]+card+h[j:]
open(ROOT+'/index.html','w').write(h)
print('built')
