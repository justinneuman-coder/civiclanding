# Weekly Roundup issue: November 24 to December 14, 2026. Archives the previous issue.
import re,os,html
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site'); R=ROOT+'/record'
E=html.escape
old=open(R+'/roundup.html').read()
if 'December 14, 2026' in old: raise SystemExit('already built')
# 1. archive the previous issue
arch=old.replace('https://civiclanding.com/record/roundup.html','https://civiclanding.com/record/roundup-2026-11-23.html')
arch=re.sub(r'<title>[^<]*</title>','<title>Weekly Roundup, November 16 to 23, 2026 | Civic Landing</title>',arch,1)
arch=arch.replace('<p class="ru-date">','<p class="meta"><a class="text-link" href="roundup.html">Latest issue <span aria-hidden="true">→</span></a></p>\n<p class="ru-date">',1)
open(R+'/roundup-2026-11-23.html','w').write(arch)
def item(when,place,text,srcs,cls=''):
    s=' · '.join(f'<a href="{E(u)}" rel="noopener">{E(l)}</a>' for l,u in srcs)
    c=f' {cls}' if cls else ''
    return f'<article class="ru-item"><div class="ru-when{c}">{E(when)}</div><div><h3>{E(place)}</h3><p>{text}</p>'+(f'<p class="ru-src">{s}</p>' if s else '')+'</div></article>\n'
DECIDED=[
('Monday, November 30','Athol, Massachusetts','A Special Town Meeting approved a one-year moratorium on data centers, 156 to 5. It expires December 31, 2027, or sooner if the town adopts bylaws.',[('Athol Daily News, December 1','https://atholdailynews.com/2026/12/01/athol-voters-approve-data-center-moratorium/')]),
('Thursday, December 3','Cromwell, Connecticut','The Planning and Zoning Commission voted unanimously for a six-month moratorium, reversing its September rejection of a one-year pause. It takes effect 15 days after publication in a local newspaper. Global Common, which has proposed a 550,000-square-foot facility along a gas pipeline, has not filed a formal application.',[('CT Mirror, December 4','https://ctmirror.org/2026/12/04/cromwell-enacts-six-month-moratorium-on-data-centers/')]),
('Thursday, December 3','Bow, New Hampshire','The Planning Board held a hearing on a one-year moratorium on large resource-consuming uses, including data centers. The draft thresholds are 1 MW, averaged over an hour, or more than 10,000 hundred cubic feet of water a month; one member suggested considering about 5 MW. The board took no vote to place it on the warrant and set a second hearing for January 7. Voters decide in March.',[('Bow Planning Board minutes','https://bownh.gov/AgendaCenter/ViewFile/Minutes/_12032026-2806')]),
('Reported December 9','Hollis, Maine','A special town meeting approved a 180-day moratorium, 98 to 1. It took effect immediately and gives the town time to write regulations.',[('WGME, December 9','https://wgme.com/news/local/hollis-voters-overwhelmingly-approve-6-month-data-center-moratorium')]),
('Tuesday, December 8','Brewer, Maine','The City Council held off on changes that would allow data centers of up to 50 MW, more than double the 20 MW the city approved in May, until the state Data Center Advisory Council reports by January 29.',[('Bangor Daily News, December 9','https://www.bangordailynews.com/2026/12/09/bangor/bangor-government/brewer-maine-data-center-vote-dani-ohalloran/')]),
('Reported December 12','Acton, Massachusetts','Town Meeting passed a temporary moratorium on data centers, 296 to 46. It runs through May 3, 2028.',[('The Acton Exchange, December 12','https://www.actonexchange.org/town-meeting-article-2-temporary-moratorium-on-data-centers/')]),
]
COMING=[
('Wednesday, December 16','Concord, New Hampshire','The Planning Board takes up the micro data center proposed at 52 Locke Road, continued from November 18 at the applicant\'s request. The applicant is Granite Municipal Manufacturing &amp; Sales; Levitate designed the project.',[('Concord Planning Board minutes','https://www.concordnh.gov/ArchiveCenter/ViewFile/Item/9771')]),
('Wednesday, December 16','Massena, New York','A second public hearing on a town data center law, set for this date, was canceled for lack of a large enough room; no new date has been set. The regular board meeting goes ahead.',[('NCNow, December 9','https://www.northcountrynow.com/stories/town-of-massena-cancels-second-public-hearing-on-data-center-regulations-due-to-venue-issues,404110')]),
('Thursday, December 17','Cromwell, Connecticut','The Planning and Zoning Commission continues its hearing on a zoning text amendment that would narrow the definition of a data center and limit size and location near homes and schools.',[('CT Mirror, December 4','https://ctmirror.org/2026/12/04/cromwell-enacts-six-month-moratorium-on-data-centers/')]),
('By December 23','New York State','The Responsible Data Center Development Act (S10642/A11560), a one-year moratorium on permits for data centers of 20 MW and up, was delivered to Governor Hochul on December 11. By the Record\'s count under the ten-day rule, which excludes Sundays, she must act by December 23.',[('New York State Assembly','https://nyassembly.gov/leg/?Actions=Y&Summary=Y&bn=S10642&term=2025'),('New York Focus','https://nysfocus.com/interactives/2026-veto-watch/bills/A11560/')]),
('Monday, January 4','Sutton, Massachusetts','A Special Town Meeting at 7 p.m. takes up a citizen petition to prohibit data centers in every zoning district and a moratorium from the Select Board. The Kraft Group and Unified Global Packaging have proposed about ten buildings, roughly $16 billion and up to 900 MW.',[('Town of Sutton','https://www.suttonma.gov/470/Special-Town-Meeting'),('WBUR, December 8','https://www.wbur.org/news/2026/12/08/massachusetts-sutton-kraft-group-ai-data-center-complex-ban')]),
('Thursday, January 29','Maine','The state Data Center Advisory Council\'s final report is due to Governor-elect Pingree and lawmakers.',[('Bangor Daily News, December 5','https://www.bangordailynews.com/2026/12/05/politics/state-politics/maines-proposed-data-center-rules-joam40zk0w/')]),
]
PROPOSED=[
('December 5','Maine','The Data Center Advisory Council\'s draft carries 39 recommendations, among them that data centers over 20 MW need a state-approved plan to meet Maine\'s goal of 100 percent clean electricity by 2040, and that public officials not sign nondisclosure agreements with developers. Sen. Grohoski has refiled a bill to ban data centers through November 1, 2027.',[('Bangor Daily News, December 5','https://www.bangordailynews.com/2026/12/05/politics/state-politics/maines-proposed-data-center-rules-joam40zk0w/')]),
('Filed for 2027','New Hampshire','LSR 2027-0002, sponsored by Rep. Thomas Cormen, would establish a temporary moratorium on data centers.',[('New Hampshire General Court','https://gc.nh.gov/lsr_search/LSR_Results.aspx?lsr=2027-0002')]),
('December 2','Lansing, New York','TeraWulf now plans one building of about 332,000 square feet, still for up to about 300 MW, and expects to file updated plans in February. The town\'s 3-2 ban remains on hold while a protest petition with 71 signers covering 202 tax parcels is reviewed.',[('FingerLakes1, December 2','https://www.fingerlakes1.com/2026/12/02/lansing-residents-press-terawulf-on-cayuga-lake-data-center/'),('Ithaca Times, December 9','https://www.ithaca.com/news/lansing/lansing-data-center-ban-could-be-void-if-landowners-petition-succeeds/article_dad87224-047f-4798-9f5d-d89a53d5fdc2.html')]),
]
CHANGES=[
('Correction','Templeton, Massachusetts','The Record listed a 60-day moratorium that had expired. The town adopted a 360-day moratorium at its May 13 Town Meeting and lengthened it to 480 days on October 21, according to the town\'s own document. The entry has been corrected.','ru-correction'),
('Correction','Massena, New York','The Record cited 316 backup generators. An August revision cut them to 64 and the plan to two buildings of about 870,000 square feet, according to the Watertown Post.','ru-correction'),
('Correction','Westfield, Massachusetts','The Record said the developer could still appeal the denial of its permit extension. Servistar Realities filed an appeal in Land Court on November 4.','ru-correction'),
('Updated','Northampton, Easthampton and Greenfield, Massachusetts','Changed from pending to adopted. Northampton adopted a yearlong moratorium on November 5, Easthampton an 18-month moratorium on October 7, and Greenfield a 365-day moratorium on September 16.','ru-updated'),
('Updated','Gorham and Bangor, Maine','Both moratoria were extended: Gorham by 180 days in November, reported as running to May 2027, and Bangor by six months on September 28. The moratorium clock now shows the extended terms.','ru-updated'),
('Added','Athol, Acton, Hollis, Old Town and Brewer','Added to the Record. Old Town adopted a six-month moratorium in its industrial zones on October 5, retroactive to September 8. Brewer\'s 20 MW limit adds one more local rule that draws a line by size.','ru-added'),
('Count','The Regional Record','The Record now counts 59 local measures adopted across New England and New York, up from 49. Ten of them draw a line by size.','ru-updated'),
('Checked, not changed','Wells, Brunswick and Lysander','Reports that these moratoria were extended could not be confirmed from minutes or local news. The entries stand until a source confirms them.','ru-to'),
]
body=f'''<p class="ru-date">November 24 to December 14, 2026 · Pauses Spread, and a Line at 20 Megawatts</p>'''
s=old
s=re.sub(r'<p class="ru-date">.*?</p>',body.replace('\\','\\\\'),s,1)
s=s.replace('<p class="meta" style="margin:14px 0 0"><a class="text-link" href="feed.xml">','<p class="meta" style="margin:14px 0 0"><a class="text-link" href="roundup-2026-11-23.html">Previous issue: November 16 to 23 <span aria-hidden="true">→</span></a> &nbsp; <a class="text-link" href="feed.xml">',1)
s=re.sub(r'<div class="stats">.*?</div></div>',f'<div class="stats"><div class="stat"><b>{len(DECIDED)}</b><span>decided</span></div><div class="stat"><b>{len(COMING)}</b><span>coming up</span></div><div class="stat"><b>{len(PROPOSED)}</b><span>proposed or filed</span></div><div class="stat"><b>{len(CHANGES)}</b><span>changes to the Record</span></div></div>',s,1,flags=re.S)
s=re.sub(r'(<div class="note">).*?(</div>)',r'\1This issue covers three weeks. Athol, Acton and Hollis voted moratoria by wide margins, and Cromwell reversed itself to adopt one. Brewer, Maine, kept its 20-megawatt limit rather than raise it to 50 until the state reports. In New York, the statewide moratorium bill reached the governor\'s desk.\2',s,1,flags=re.S)
a=s.find('<h2 id="decided">'); b=s.find('<h2 id="about">')
sec='<h2 id="decided">Decided</h2>\n'+''.join(item(*x) for x in DECIDED)+'<h2 id="coming">Coming up</h2>\n'+''.join(item(*x) for x in COMING)+'<h2 id="proposed">Proposed and filed</h2>\n'+''.join(item(*x) for x in PROPOSED)+'<h2 id="record">Changes to the Record</h2>\n'+''.join(item(w,p,t,[],c) for w,p,t,c in CHANGES)+'<p><a href="index.html">Open the project tracker</a> for every measure and proposal on file.</p>\n'
s=s[:a]+sec+s[b:]
s=s.replace('No battery storage decisions were found this week.','No battery storage decisions were found in these three weeks.')
open(R+'/roundup.html','w').write(s)
# 2. feed
f=open(R+'/feed.xml').read()
U='https://civiclanding.com/record/roundup.html'
strip=lambda t: E(re.sub(r'<[^>]+>','',html.unescape(t)))
items=f'<item><title>Weekly Roundup: November 24 to December 14, 2026</title><link>{U}</link><guid isPermaLink="false">roundup-2026-12-14</guid><pubDate>Tue, 15 Dec 2026 22:00:00 -0500</pubDate><description>Athol, Acton and Hollis voted moratoria; Cromwell reversed itself to adopt one; Brewer kept its 20 MW limit; New York\'s moratorium bill reached the governor.</description></item>\n'
for i,(w,p,t,_) in enumerate(DECIDED):
    items+=f'<item><title>{strip(p)}: {strip(w)}</title><link>{U}#decided</link><guid isPermaLink="false">roundup-2026-12-14-{i+1}</guid><pubDate>Tue, 15 Dec 2026 22:00:00 -0500</pubDate><description>{strip(t)}</description></item>\n'
f=f.replace('https://civiclanding.com/record/roundup.html</link><guid isPermaLink="false">roundup-2026-11-23','https://civiclanding.com/record/roundup-2026-11-23.html</link><guid isPermaLink="false">roundup-2026-11-23')
f=re.sub(r'(<lastBuildDate>)[^<]*',r'\1Tue, 15 Dec 2026 22:00:00 -0500',f)
k=f.find('<item>'); f=f[:k]+items+f[k:]
open(R+'/feed.xml','w').write(f)
# 3. homepage card
h=open(ROOT+'/index.html').read()
i=h.find('<a class="wk" href="record/roundup.html">'); j=h.find('</a>',h.find('Read the Roundup',i))+4
li=''.join(f'<li><b>{E(p)} · {E(w)}</b>{t.split(". ")[0].rstrip(".")}.</li>' for w,p,t,_ in [DECIDED[1],DECIDED[0],DECIDED[4]])
card=f'<a class="wk" href="record/roundup.html"><img class="wk-img" src="images/roundup-card.jpg" alt="" width="900" height="760" loading="lazy"><span class="wk-k">Weekly Roundup · November 24 to December 14, 2026</span><h3>What towns decided</h3><ol>{li}</ol><span class="cl-go">Read the Roundup <span aria-hidden="true">→</span></span></a>'
h=h[:i]+card+h[j:]
open(ROOT+'/index.html','w').write(h)
print('built')
