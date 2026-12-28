# Recomputes the measure counts from the data and writes them into every page that states them.
import re,json,os,glob
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site'); R=ROOT+'/record'
WORDS={i:w for i,w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split())}
def word(n): return WORDS.get(n,str(n))
r=open(R+'/index.html').read()
D=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',r,re.S).group(1))
STATE=('State of','Commonwealth','Massachusetts Department','Multiple ','New York State')
local=[p for p in D['policy'] if p.get('adopted') and not p['jurisdiction'].startswith(STATE)]
N=len(local)
i=r.find('id="clock"'); rows=json.loads(re.search(r'<script type="application/json">(.*?)</script>',r[i:],re.S).group(1))['rows']
SA=len(rows)-sum(1 for x in rows if not x['jurisdiction'].startswith(STATE))
defs=[x for x in json.load(open(R+'/definitions.json')) if not x.get('not_counted')]
assert len(defs)==N, (len(defs),N)
mw=sum(1 for x in defs if re.search(r'\bMW\b',x['size_trigger']))
sq=sum(1 for x in defs if 'sq ft' in x['size_trigger'] and 'drafted' not in x['size_trigger'])
SIZE=mw+sq; NOLINE=N-SIZE
P=len(D['projects']); WR=sum(1 for x in D['projects'] if x['status'] in ('withdrawn','rejected')); PA=len(D['policy']); SI=len(D['sites'])
TOWNS=len([f for f in os.listdir(R+'/towns') if not f.startswith(('index','state-'))])
print(dict(TOWNS=TOWNS,N=N,state_actions=SA,clock_rows=len(rows),mw=mw,sq=sq,noline=NOLINE))
SUBS=[
 ('record/index.html',r'(<b>)\d+(</b><span>Proposals tracked</span></div><div class="stat"><b>)\d+(</b><span>Withdrawn or rejected</span></div><div class="stat"><b>)\d+(</b><span>Policy actions</span></div><div class="stat"><b>)\d+(</b><span>Candidate sites)',rf'\g<1>{P}\g<2>{WR}\g<3>{PA}\g<4>{SI}\5'),
 ('record/index.html',r'(background:#33424E"></i>)(?:Reference date: [^<]*|Today)',r'\g<1>Today'),
 ('index.html',r'Find your town: \d+ pages',f'Find your town: {TOWNS} pages'),
 ('record/contents.html',r'a page for each of \d+ towns',f'a page for each of {TOWNS} towns'),
 ('record/contents.html',r'(towns/index\.html"><span class="cl-num">)\d+',rf'\g<1>{TOWNS}'),
 ('record/press.html',r'(<b>)\d+(</b><span>municipalities with a page)',rf'\g<1>{TOWNS}\2'),
 ('index.html',r'(<div><b>)\d+(</b><span>Towns and cities with a moratorium)',rf'\g<1>{N}\2'),
 ('index.html',r'(<h3>How did towns answer\?</h3>\s*<span class="rr-num">)\d+',rf'\g<1>{N}'),
 ('index.html',r'Of \d+ local rules, \d+ never say',f'Of {N} local rules, {NOLINE} never say'),
 ('record/contents.html',r'(index\.html#clock"><span class="cl-num">)\d+',rf'\g<1>{N}'),
 ('record/for-*.html',r'(index\.html#clock"><span class="cl-num">)\d+',rf'\g<1>{N}'),
 ('record/index.html',r'counts as adopted: \d+ local measures and \d+ state actions',f'counts as adopted: {N} local measures and {SA} state actions'),
 ('record/new-haven.html',r'Of the \d+ local measures the Record counts as adopted across New England and New York, \w+ draw',f'Of the {N} local measures the Record counts as adopted across New England and New York, {word(SIZE)} draw'),
 ('record/open-questions.html',r'Of \d+ local measures adopted across the region, \w+ draw',f'Of {N} local measures adopted across the region, {word(SIZE)} draw'),
 ('record/open-questions.html',r'How \d+ measures define',f'How {N} measures define'),
 ('record/open-questions.html',r'\d+ towns (?:and cities )?in the region have (?:adopted )?a moratorium, ban, or zoning limit(?: in effect)?',f'{N} towns and cities in the region have adopted a moratorium, ban, or zoning limit'),
 ('record/press.html',r'Of \d+ local measures adopted, \w+ distinguish',f'Of {N} local measures adopted, {word(SIZE)} distinguish'),
 ('record/press.html',r'(<b>)\d+(</b><span>local measures adopted)',rf'\g<1>{N}\2'),
 ('record/data-workshop.html',r'(<b>)\d+(</b><span>local measures adopted</span></div><div class="stat"><b>)\d+(</b><span>set a size line)',rf'\g<1>{N}\g<2>{SIZE}\3'),
 ('record/data-workshop.html',r'Of the \d+ local measures counted below, \d+ draw any line by size\. \(The table has \d+ rows;',f'Of the {N} local measures counted below, {SIZE} draw any line by size. (The table has {{ROWS}} rows;'),
]
for pat,a,b in SUBS:
    for f in glob.glob(ROOT+'/'+pat):
        s=open(f).read()
        if '{ROWS}' in b: b=b.replace('{ROWS}',str(s.count('<tr><td>')))
        s2,k=re.subn(a,b,s)
        if k==0 and '*' not in pat: print('NO MATCH',pat,a[:50])
        open(f,'w').write(s2)
json.dump(dict(N=N,size=SIZE,mw=mw,sq=sq,noline=NOLINE),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'counts.json'),'w'))
