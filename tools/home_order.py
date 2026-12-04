# Reorders the homepage: public record first, advisory pitch after.
import re,os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site')
p=ROOT+'/index.html'; h=open(p).read()
assert 'id="advisory"' not in h, 'already reordered'
def sect(marker):
    i=h.find(marker); assert i>0,marker
    j=h.find('</section>',i)+len('</section>'); return i,j
i,j=sect('<section class="hero"'); hero=h[i:j]; h=h[:i]+'@@HERO@@'+h[j:]
i,j=sect('<section class="who" id="doors"'); doors=h[i:j]; h=h[:i]+'@@DOORS@@'+h[j:]
i,j=sect('<section class="tracker-home" id="tracker"'); trk=h[i:j]; h=h[:i]+'@@TRK@@'+h[j:]
# week band out of research
i=h.find('<div class="week">'); j=h.find('<div class="rr-grid">',i); week=h[i:j].rstrip(); 
assert week.endswith('</div></div>'),week[-40:]
h=h[:i]+h[j:]
# tracker becomes the lead, with the page's h1
trk=trk.replace('<h2 class="tk-title" id="tracker-heading">The Data Center <span>Tracker</span></h2>','<h1 class="tk-title" id="tracker-heading">The Data Center <span>Tracker</span></h1>')
trk=trk.replace('The record · updated 2026-11-09','The Regional Record · New England and New York')
assert '<h1 class="tk-title"' in trk
# old hero becomes the opener of the advisory part
hero=hero.replace('<section class="hero" aria-labelledby="hero-title">','<section class="hero hero-adv" id="advisory" aria-labelledby="hero-title">')
hero=hero.replace('<h1 id="hero-title">','<h2 class="hero-h" id="hero-title">').replace('understand the town.</em></h1>','understand the town.</em></h2>')
hero=hero.replace('</span> New England infrastructure advisory</p>','</span> For project teams · New England infrastructure advisory</p>')
assert '<h1' not in hero
# new card: What is a data center?
card='<a class="wk" href="record/what-is-a-data-center.html"><img class="wk-img" src="images/desk.jpg" alt="" width="1100" height="1100" loading="lazy" style="object-position:center 62%"><span class="wk-k">The definition</span><h3>What is a data center?</h3><p><b>Where would you draw the line?</b> A computer on a desk is not one. A 300-megawatt campus is. Of 49 local rules, 40 never say where one becomes the other.</p><p style="margin-top:auto"><span class="cl-go">See the ladder <span aria-hidden="true">→</span></span></p></a>\n'
k=week.find('<a class="wk" href="record/roundup.html">'); assert k>0
week=week[:k]+card+week[k:]
week=week.replace('<div class="wk"><img class="wk-img" src="images/research-card.jpg"','<div class="wk wk-wide"><img class="wk-img" src="images/research-card.jpg"')
weeksec='<section class="week-lead" aria-label="New this week"><div class="container">\n'+week+'\n</div></section>'
h=h.replace('@@HERO@@','').replace('@@DOORS@@','').replace('@@TRK@@',trk+'\n\n'+weeksec+'\n\n'+doors)
k=h.find('<section class="section section-intro" id="approach"'); assert k>0
h=h[:k]+hero+'\n\n    '+h[k:]
# nav
h=h.replace('<a href="#approach">Approach</a>','<a href="#advisory">Advisory</a>\n        <a href="#approach">Approach</a>',1)
# head
T='Civic Landing | The Data Center Tracker for New England and New York'
D='Every data center proposal, local moratorium, host agreement and candidate site across New England and New York, mapped and sourced. Find your town.'
h=h.replace('<title>Civic Landing | Big infrastructure. Local understanding.</title>',f'<title>{T}</title>')
h=re.sub(r'(<meta name="description" content=")[^"]*"',lambda m:m.group(1)+D+'"',h,1)
h=re.sub(r'(og:title" content=")[^"]*"',lambda m:m.group(1)+T+'"',h,1)
h=re.sub(r'(og:description" content=")[^"]*"',lambda m:m.group(1)+D+'"',h,1)
assert h.count('<h1')==1
open(p,'w').write(h)
s=open(ROOT+'/style.css').read()
s+='''
/* homepage order: record first */
.tracker-home:first-child,main>.tracker-home{border-top:0}
.week-lead{background:#1F2B35;padding:44px 0 26px}
.wk-wide{grid-column:1/-1}
.wk-wide .wk-img{height:150px}
.hero-adv{border-top:1px solid #DBDAD3}
.hero .hero-h{font-family:var(--serif);font-weight:400;max-width:780px;font-size:clamp(44px,4.6vw,72px);line-height:1.07;letter-spacing:-.05em;margin-bottom:34px}
.hero .hero-h em{font-weight:400;color:var(--olive);font-style:italic}
@media(max-width:700px){.hero .hero-h{font-size:clamp(38px,9.5vw,56px);margin-bottom:25px}}
'''
open(ROOT+'/style.css','w').write(s)
