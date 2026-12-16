# Builds site/record/what-is-a-data-center.html and wires it into menus, contents and sitemap.
import re,json,html,os,glob,math,sys
from PIL import Image
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site'); R=ROOT+'/record'
PH=sys.argv[1:]  # optional: racks photo, selfie
E=html.escape
defs=[x for x in json.load(open(R+'/definitions.json')) if not x.get('not_counted')]
N=len(defs)
quoted=[x for x in defs if x['definition'].strip()]
prim=[x for x in quoted if re.search(r'primar',x['definition'])]
mw=[x for x in defs if re.search(r'\bMW\b',x['size_trigger'])]
sq=[x for x in defs if 'sq ft' in x['size_trigger'] and 'drafted' not in x['size_trigger']]
SZ=len(mw)+len(sq); SZW={8:'Eight',9:'Nine',10:'Ten',11:'Eleven',12:'Twelve'}.get(SZ,str(SZ))
print(N,len(quoted),len(prim),[x['municipality'] for x in mw],[x['municipality'] for x in sq])
noline=N-len(mw)-len(sq)
src=open(R+'/open-questions.html').read()
L=src.split('\n'); ni=[i for i,l in enumerate(L) if 'record-subnav' in l][0]
head='\n'.join(L[:ni]); nav=re.sub(r' class="on"',' class=""',L[ni]).replace('<details class="rs-g on">','<details class="rs-g">')
tail=src[src.find('</main>'):]
FN='what-is-a-data-center.html'; TITLE='What is a data center?'
DESC='A phone is not a data center. A 300-megawatt campus is. Nobody agrees where one becomes the other. How 49 local rules in New England and New York draw the line, and what each choice catches.'
def a(u,t): return f'<a href="{u}" rel="noopener">{t}</a>'
APPLE='https://support.apple.com/en-us/103253'; PHONE='https://support.apple.com/en-us/102574'
NV='https://docs.nvidia.com/dgx/dgxh100-user-guide/introduction-to-dgxh100.html'
NHI='https://www.newhavenindependent.org/2026/09/23/12-month-pause-approved-for-data-center-development/'
# ladder: (label, watts, value text, note, kind)
lad=[('A phone, fast charging',20,'20 W',f'Charger rating ({a(PHONE,"Apple")})','t'),
('One Mac mini, flat out',70,'70 W',f'Maximum draw, M6 model ({a(APPLE,"Apple")})','t'),
('Twenty Mac minis on a shelf',1400,'1.4 kW','Twenty times the figure above','t'),
('One AI server',10200,'10.2 kW',f'NVIDIA DGX H100, eight GPUs, maximum ({a(NV,"NVIDIA")})','t'),
('Everything a house can draw',48000,'48 kW','A 200-amp service at 240 volts, the common size for a newer home','t'),
('A room of ten AI servers',102000,'102 kW','Ten times the server above, before cooling','t'),
('Brunswick, Maine: the pause starts here',1e6,'1 MW','Moratorium covers 1 MW or more','r'),
('Mansfield, Massachusetts: the cap',2e6,'2 MW','Larger is prohibited','r'),
('Northborough, Massachusetts: the cap',5e6,'5 MW','By special permit, industrial district','r'),
('Morristown, Vermont: the pause starts here',1e7,'10 MW','More than 10 MW, among other triggers','r'),
('Tonawanda and East Fishkill, New York',2e7,'20 MW','Tonawanda pauses 20 MW and up; East Fishkill exempts smaller ancillary uses','r'),
('Two campuses proposed in the region',3e8,'300 MW','Tonawanda, New York and Waterford, Connecticut, as stated in <a href="index.html">the tracker</a>','t')]
def pos(w): return round((math.log10(w)-1)/(9-1)*100,1)
rows=''.join(f'<div class="wl-row wl-k{k}"><div class="wl-l"><b>{E(l)}</b><span>{n}</span></div><div class="wl-t"><i style="left:{pos(w)}%"></i></div><div class="wl-v">{v}</div></div>' for l,w,v,n,k in lad)
css='''<style>
.wl{margin:22px 0 8px;border-top:1px solid #DBDAD3}
.wl-row{display:grid;grid-template-columns:minmax(220px,1.1fr) 1.4fr 84px;gap:18px;align-items:center;padding:11px 0;border-bottom:1px solid #DBDAD3}
.wl-l b{display:block;font-weight:600;color:#1F2B35}.wl-l span{display:block;font-size:.8rem;color:#656D69;line-height:1.35}
.wl-t{position:relative;height:2px;background:#B8B5AA}.wl-t i{position:absolute;top:-6px;width:14px;height:14px;margin-left:-7px;border-radius:50%;background:#1F2B35}
.wl-kr .wl-t i{background:#8E3B33;border-radius:0;width:4px;margin-left:-2px;top:-9px;height:20px}.wl-kr .wl-l b{color:#8E3B33}
.wl-v{font-family:Georgia,serif;font-size:1.15rem;text-align:right;white-space:nowrap}
.wl-axis{display:grid;grid-template-columns:minmax(220px,1.1fr) 1.4fr 84px;gap:18px;font-size:.72rem;color:#656D69;letter-spacing:.06em;text-transform:uppercase;padding-top:6px}
.wl-axis div:nth-child(2){display:flex;justify-content:space-between}
.wq{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:20px 0}.wq div{background:#FCFBF8;border:1px solid #DBDAD3;padding:18px}.wq b{display:block;font-family:Georgia,serif;font-size:2.2rem;font-weight:400;line-height:1}.wq span{display:block;margin-top:8px;font-size:.9rem;color:#33424E}
.wpair{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:24px 0 8px}.wpair figure{margin:0}.wpair img{display:block;width:100%;height:400px;object-fit:cover;object-position:center 30%;border:1px solid #DBDAD3}.wpair figcaption{font-size:.82rem;color:#656D69;margin-top:8px;line-height:1.4}
.wtrip{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:26px 0 30px}.wtrip figure{margin:0}.wtrip img{display:block;width:100%;height:auto;border:1px solid #DBDAD3}.wtrip figcaption{font-size:.84rem;color:#656D69;margin-top:8px;line-height:1.4}.wtrip figcaption b{color:#1F2B35}
.wc td:first-child{font-weight:600;min-width:170px}
@media(max-width:760px){.wl-row{grid-template-columns:1fr 64px;gap:6px 12px}.wl-t{grid-column:1/-1;order:3;margin:8px 0 6px}.wl-axis{display:none}.wq{grid-template-columns:1fr 1fr}.wpair{grid-template-columns:1fr}.wtrip{grid-template-columns:1fr}.wpair img{height:260px}}
</style>'''
photos=''
if len(PH)==2:
    os.makedirs(ROOT+'/images',exist_ok=True)
    im=Image.open(PH[0]).convert('RGB'); w,h=im.size; im.crop((0,int(h*.12),w,int(h*.12)+int(w*0.9))).save(ROOT+'/images/racks.jpg',quality=84,optimize=True)
    ch=int(w*630/1200); im.crop((0,int(h*.2),w,int(h*.2)+ch)).resize((1200,630),Image.LANCZOS).save(ROOT+'/images/what-is-og.jpg',quality=84,optimize=True)
    im=Image.open(PH[1]).convert('RGB'); w,h=im.size; im.crop((int(w*.04),int(h*.05),int(w*.80),int(h*.90))).save(ROOT+'/images/server-room.jpg',quality=84,optimize=True)
    photos='''<div class="wpair"><figure><img src="../images/server-room.jpg" alt="A person in a patterned shirt stands in front of racks of network equipment and cabling." loading="lazy"><figcaption>Justin Neuman, who compiles the Record, in a building's server room. Under a primary-use test, a room like this is part of the building it serves.</figcaption></figure><figure><img src="../images/racks.jpg" alt="The back of a server rack, dense with cables and green and blue indicator lights." loading="lazy"><figcaption>The back of one rack. Whether it counts depends on which of the four tests a town picked.</figcaption></figure></div>'''
body=css+f'''<p class="eyebrow"><a href="../#research">Research · The Regional Record</a> · The definition</p>
<h1>What is a <em>data center?</em></h1>
<p class="sub">A phone is not one. A 300-megawatt campus is. Nobody agrees where one becomes the other, and most local rules never say. This page shows how {N} measures in New England and New York draw the line, and what each choice catches.</p>
<div class="wtrip"><figure><img src="../images/desk.jpg" alt="Illustration of a desk by a window with a monitor and two small computers on a shelf." width="1100" height="1100"><figcaption><b>Not a data center.</b> Two small computers on a desk.</figcaption></figure><figure><img src="../images/neighborhood.jpg" alt="Conceptual illustration of a neighborhood street with a cafe, a market, and a small building labeled Data Workshop, cut away to show a room of server racks." width="1100" height="1100"><figcaption><b>The middle.</b> A room of servers on a neighborhood street. Conceptual illustration.</figcaption></figure><figure><img src="../images/colossus.jpg" alt="Editorial illustration of a very large windowless building with cooling towers and an electrical substation." width="1100" height="1100"><figcaption><b>A data center.</b> xAI's Colossus in Memphis. Editorial illustration, not a photograph.</figcaption></figure></div>
<div class="note"><b>Short answers.</b> Is a phone a data center? No, under every rule in the Record. A home computer that rents out its idle time? Almost certainly not, though no rule here says so in words. Twenty Mac minis on a shelf? It depends on which town, and on which of four tests the town chose. That last answer is the subject of this page.</div>

<h2 id="heap">The heap problem</h2>
<p>One grain of sand is not a heap. Adding one grain to something that is not a heap never makes it one. Yet heaps exist. Philosophers have argued over this since ancient Greece, and computing has the same shape: one computer is not a data center, adding one more never seems to make one, and yet a building that draws as much power as a small city plainly is.</p>
<p>The law cannot leave it there. A rule has to say what it covers, so someone has to draw a line. The ladder below shows why any line is a choice: the steps run from 20 watts to 300 million with no natural break between them.</p>

<h2 id="ladder">The ladder</h2>
<p>The steps climb by multiples, not additions. Dark dots are things. Red marks are lines that towns have drawn.</p>
<div class="wl">{rows}</div>
<div class="wl-axis"><div></div><div><span>10 W</span><span>1 kW</span><span>100 kW</span><span>10 MW</span><span>1 GW</span></div><div></div></div>
<p class="meta">The scale is logarithmic: equal distances are equal multiples. Device figures are maximum ratings from the makers. The house figure is arithmetic, 200 amps times 240 volts. A megawatt (MW) is a million watts.</p>
<p>The largest thing on the ladder draws fifteen million times what the smallest does. The word "data center" is used for most of the top half.</p>

<h2 id="four">Four ways to draw the line</h2>
<p>Of the {N} local measures the Record counts as adopted, here is what each uses to say what it covers.</p>
<div class="wq"><div><b>{len(mw)}</b><span>draw a line by <b style="display:inline;font:inherit;font-weight:700">power</b>, from 1 MW to 20 MW</span></div><div><b>{len(sq)}</b><span>draw a line by <b style="display:inline;font:inherit;font-weight:700">floor area</b>, from 5,000 to 100,000 square feet</span></div><div><b>{noline}</b><span>draw <b style="display:inline;font:inherit;font-weight:700">no line by size</b></span></div><div><b>{len(prim)} of {len(quoted)}</b><span>definitions the Record could quote turn on <b style="display:inline;font:inherit;font-weight:700">primary use</b></span></div></div>
<p><b>By what the place is for.</b> The most common wording asks whether a facility is "primarily used" to store and process data. Gill, Massachusetts and Morris, Connecticut use nearly those words. New Haven's older code asks whether an establishment is "primarily involved" in data processing using, in its phrase, a "main frame computer" ({a(NHI,"New Haven Independent")}). This test ignores size. It asks what the main activity is.</p>
<p><b>By power.</b> Mansfield, Massachusetts allows 2 MW or less by special permit and prohibits anything larger. Tonawanda, New York pauses projects of 20 MW or more. Power is what the grid and the neighbors feel, but a town cannot read it off a building; it has to be declared or metered.</p>
<p><b>By floor area.</b> South Burlington, Vermont treats 5,000 square feet or less as not a data center at all, as reported. North Berwick, Maine bans 25,000 square feet or more. Floor area is easy to measure and familiar to planning boards, but dense equipment can put a great deal of power in a small room.</p>
<p><b>By nothing.</b> Most measures name "data centers" and stop. The Record could quote a definition for {len(quoted)} of the {N}. Where a rule has no definition and no size, the question goes to whoever enforces the zoning, case by case.</p>
<p><a class="text-link" href="data-workshop.html#definitions">Every measure, with its definition and size line <span aria-hidden="true">→</span></a></p>

<h2 id="cases">Seven hard cases</h2>
<p>How each kind of test would likely treat the same thing. These are readings of the rules' words, offered to show how the tests differ. They are not legal advice, and a zoning officer could read a rule differently.</p>
{photos}
<div class="tablewrap"><table class="wc"><thead><tr><th>Case</th><th>Primary-use test</th><th>Power line (Mansfield's 2 MW)</th><th>Floor-area line (South Burlington's 5,000 sq ft)</th></tr></thead><tbody>
<tr><td>A phone</td><td>No</td><td>No</td><td>No</td></tr>
<tr><td>A home computer renting out its idle time</td><td>Probably not. The home is still a home. Gray if renting compute becomes the main activity on the property.</td><td>Far under. A house cannot draw more than about 48 kW.</td><td>Under</td></tr>
<tr><td>Twenty Mac minis in a storefront</td><td>Likely yes, if running them is the business. Size does not matter to this test.</td><td>Far under, at 1.4 kW</td><td>Under</td></tr>
<tr><td>A server room inside an office, lab, or school</td><td>No. It serves the building's main use.</td><td>Under in nearly every case</td><td>Depends on the room</td></tr>
<tr><td>A 1 MW workshop in an old mill</td><td>Yes</td><td>Under the cap. Allowed by special permit.</td><td>Under. The Record's <a href="data-workshop.html">own estimate</a> puts 1 MW in 1,140 to 4,620 square feet, so by this test it is not a data center.</td></tr>
<tr><td>A quantum computer in a research building</td><td>Unclear. New Haven settled it by exempting quantum research by name.</td><td>No public figure found</td><td>Depends on the building</td></tr>
<tr><td>A 300 MW campus</td><td>Yes</td><td>Yes, 150 times over</td><td>Yes</td></tr>
</tbody></table></div>
<p>Two things stand out. A primary-use test catches the storefront of Mac minis and the 300 MW campus alike, and treats them the same. A size test tells them apart but needs a number, and every number on the ladder is someone's choice.</p>

<h2 id="matters">Why the definition decides the fight</h2>
<p>People who oppose data centers and people who want to build them are often picturing different things. One side sees a campus that draws as much power as a city. The other may be describing a room of servers in a mill. A ban written with no definition stops both. A permit rule written with no size line allows both.</p>
<p>A town that defines its terms can say yes to one and no to the other. {SZW} of {N} have drawn a line by size so far.</p>

<h2 id="ask">Questions a town can ask before it writes the word</h2>
<ol>
<li>Is the rule about what a building is for, how much power it draws, how big it is, or some mix?</li>
<li>If by power: declared by the applicant, or metered? Measured at the peak, or on average?</li>
<li>Does equipment that serves the building it sits in count? Most definitions that say "primarily" leave it out.</li>
<li>May a household or a business rent out idle computing it already owns, on the electrical service it already has?</li>
<li>What happens to a use that starts under the line and grows past it?</li>
</ol>
<p style="margin-top:32px"><a class="text-link" href="data-workshop.html">The Power Line, and a model bylaw for 0.5 to 10 MW <span aria-hidden="true">→</span></a> &nbsp; <a class="text-link" href="new-haven.html">New Haven: twelve months to write the rule <span aria-hidden="true">→</span></a></p>
<p class="meta">Compiled December 4, 2026. Civic Landing takes no position on where a town should draw its line. Know of a definition the Record has not quoted? <a href="mailto:info@civiclanding.com?subject=Data%20center%20definition">Send it</a>.</p>'''
h=head
h=re.sub(r'<title>.*?</title>',f'<title>{E(TITLE)} | Civic Landing</title>',h,flags=re.S)
for k in ['<meta name="description" content="','<meta property="og:description" content="']:
    h=re.sub('('+re.escape(k)+')[^"]*"',lambda m:m.group(1)+E(DESC)+'"',h)
h=re.sub(r'(<meta property="og:title" content=")[^"]*"',lambda m:m.group(1)+E(TITLE)+' | Civic Landing"',h)
for k in ['<link rel="canonical" href="','<meta property="og:url" content="']:
    h=re.sub('('+re.escape(k)+')[^"]*"',lambda m:m.group(1)+'https://civiclanding.com/record/'+FN+'"',h)
if True: h=re.sub(r'(<meta property="og:image" content=")[^"]*"',r'\1https://civiclanding.com/images/what-is-og.jpg"',h)
open(R+'/'+FN,'w').write(h+'\n'+nav+'\n'+body+'\n'+tail)
# menus
c=0
for f in glob.glob(R+'/**/*.html',recursive=True):
    s=open(f).read()
    if FN+'" class' in s: continue
    m=re.search(r'<a href="((?:\.\./)?)data-workshop\.html" class="(on)?">',s)
    if not m: continue
    on=' class="on"' if os.path.basename(f)==FN else ' class=""'
    s=s.replace(m.group(0),f'<a href="{m.group(1)}{FN}"{on}>What is a data center?</a>'+m.group(0),1)
    if os.path.basename(f)==FN:
        i=s.find(FN+'" class="on"'); j=s.rfind('<details class="rs-g">',0,i); s=s[:j]+'<details class="rs-g on">'+s[j+len('<details class="rs-g">'):]
    open(f,'w').write(s); c+=1
print('menus',c)
# contents card
p=R+'/contents.html'; s=open(p).read()
if FN not in s.split('</nav>')[-1]:
    card=f'<a class="cl-card" href="{FN}"><span class="cl-num">20 W</span><h3>What is a data center?</h3><p>to 300 MW with no natural break. Four ways towns draw the line, and seven hard cases.</p><span class="cl-go">Open <span aria-hidden="true">→</span></span></a>'
    k=s.find('<div class="cl-group" id="weigh">'); k=s.find('<div class="cl-grid">',k)+len('<div class="cl-grid">'); s=s[:k]+card+s[k:]
    s=s.replace('Sixteen pages in five groups','Seventeen pages in five groups'); open(p,'w').write(s)
# cross-links
p=R+'/new-haven.html'; s=open(p).read()
t='When the pause ends, that is the rule that returns unless the city replaces it.</p>'
if FN not in s.split(t)[1][:300]: s=s.replace(t,t+f'\n<p><a class="text-link" href="{FN}">What is a data center? Four ways towns draw the line <span aria-hidden="true">→</span></a></p>',1); open(p,'w').write(s)
p=ROOT+'/sitemap.xml'; s=open(p).read()
if FN not in s: open(p,'w').write(s.replace('</urlset>',f'<url><loc>https://civiclanding.com/record/{FN}</loc><lastmod>2026-12-04</lastmod></url></urlset>'))
