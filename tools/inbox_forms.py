# Replaces every mailto link with the contact form, and points the two existing
# forms (Your Town, Research Your Town) at /api/submit.
import re,os,glob,html,urllib.parse
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site'); R=ROOT+'/record'
def kind(subj):
    s=subj.lower()
    if 'town brief' in s: return 'town-brief'
    if 'press' in s: return 'press'
    if any(k in s for k in ['correction','what worked','where are the watts','your town entry','data center definition','new haven file','open questions','anchor losses','cost of the fights','data workshop','regional record']): return 'correction'
    return 'contact'
# 1. contact page, built from the record template
src=open(R+'/open-questions.html').read()
L=src.split('\n'); ni=[i for i,l in enumerate(L) if 'record-subnav' in l][0]
head='\n'.join(L[:ni]); nav=re.sub(r' class="on"',' class=""',L[ni]).replace('<details class="rs-g on">','<details class="rs-g">')
tail=src[src.find('</main>'):]
T='Contact Civic Landing'; D='Send a correction, a source, a press question, or a request to Civic Landing.'
h=re.sub(r'<title>.*?</title>',f'<title>{T}</title>',head,flags=re.S)
for k in ['<meta name="description" content="','<meta property="og:description" content="']:
    h=re.sub('('+re.escape(k)+')[^"]*"',lambda m:m.group(1)+D+'"',h)
h=re.sub(r'(<meta property="og:title" content=")[^"]*"',lambda m:m.group(1)+T+'"',h)
for k in ['<link rel="canonical" href="','<meta property="og:url" content="']:
    h=re.sub('('+re.escape(k)+')[^"]*"',lambda m:m.group(1)+'https://civiclanding.com/record/contact.html"',h)
h=h.replace('</head>','<meta name="robots" content="noindex">\n</head>',1)
body='''<style>
.cf{max-width:680px;margin:26px 0 10px}.cf label{display:block;font-weight:600;color:#1F2B35;margin:18px 0 6px}.cf .hint{font-weight:400;color:#656D69;font-size:.86rem}
.cf input[type=text],.cf input[type=email],.cf select,.cf textarea{width:100%;box-sizing:border-box;font:inherit;padding:11px 12px;border:1px solid #B8B5AA;background:#FCFBF8;color:#1F2B35}
.cf textarea{min-height:190px;resize:vertical}.cf button{margin-top:22px;font:inherit;font-weight:600;padding:13px 22px;background:#1F2B35;color:#fff;border:0;cursor:pointer}
.cf button[disabled]{opacity:.6;cursor:default}.cf-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.cf-status{margin-top:16px;min-height:1.4em}.cf-status.ok{color:#33424E}.cf-status.err{color:#8E3B33}
.cf-sent{border:1px solid #DBDAD3;background:#FCFBF8;padding:22px;max-width:680px}
</style>
<p class="eyebrow"><a href="../#research">The Regional Record</a> · Contact</p>
<h1>Write to <em>Civic Landing.</em></h1>
<p class="sub">Corrections, sources, press questions, Town Brief requests, and project inquiries all come here. A person reads every message.</p>
<div class="cf-sent" id="cf-sent" hidden><p><b>Received.</b> Thank you. A person will read it. If you asked for a reply and left an address, expect one; corrections that hold up appear in the Record with a note.</p><p><a class="text-link" href="contact.html">Send another <span aria-hidden="true">→</span></a></p></div>
<form class="cf" id="cf" action="/api/submit" method="post">
<input type="hidden" name="return" value="/record/contact.html">
<label for="cf-type">What is this about?</label>
<select id="cf-type" name="type">
<option value="correction">A correction or a source for the Record</option>
<option value="contact">A question, or a project or site inquiry</option>
<option value="press">A press question</option>
<option value="town-brief">A Town Brief request (for organizations)</option>
</select>
<label for="cf-subject">Subject</label>
<input type="text" id="cf-subject" name="subject" maxlength="160">
<label for="cf-message">Message <span class="hint">For a correction, name the page and include a link to the public source.</span></label>
<textarea id="cf-message" name="message" required maxlength="20000"></textarea>
<label for="cf-name">Name <span class="hint">Optional</span></label>
<input type="text" id="cf-name" name="name" maxlength="120" autocomplete="name">
<label for="cf-email">Email <span class="hint">Optional. Needed only if you want a reply.</span></label>
<input type="email" id="cf-email" name="email" maxlength="200" autocomplete="email">
<label for="cf-org">Organization or town <span class="hint">Optional</span></label>
<input type="text" id="cf-org" name="org" maxlength="160">
<div class="cf-hp" aria-hidden="true"><label for="cf-website">Leave this empty</label><input type="text" id="cf-website" name="website" tabindex="-1" autocomplete="off"></div>
<button type="submit">Send</button>
<p class="cf-status" id="cf-status" role="status" aria-live="polite"></p>
</form>
<p class="meta">Messages are stored privately and are not shared or sold. Civic Landing does not publish names or contact details. Published corrections cite public sources, not the person who sent them, unless that person asks to be credited.</p>
<script>(function(){var q=new URLSearchParams(location.search),f=document.getElementById('cf'),st=document.getElementById('cf-status');
if(q.get('sent')){f.hidden=true;document.getElementById('cf-sent').hidden=false;return}
var t=q.get('type');if(t){var s=document.getElementById('cf-type');for(var i=0;i<s.options.length;i++)if(s.options[i].value===t)s.value=t}
var sj=q.get('subject');if(sj)document.getElementById('cf-subject').value=sj.slice(0,160);
f.addEventListener('submit',function(e){e.preventDefault();var b=f.querySelector('button');
if(f.message.value.trim().length<5){st.className='cf-status err';st.textContent='Write a message before sending.';return}
b.disabled=true;st.className='cf-status ok';st.textContent='Sending\\u2026';
fetch('/api/submit',{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)}).then(function(r){return r.json().then(function(j){return{ok:r.ok&&j.ok,j:j}})}).then(function(x){
if(x.ok){f.hidden=true;document.getElementById('cf-sent').hidden=false;window.scrollTo(0,0)}else{st.className='cf-status err';st.textContent=(x.j&&x.j.error)||'Something went wrong. Please try again.';b.disabled=false}
}).catch(function(){st.className='cf-status err';st.textContent='No connection. Please try again.';b.disabled=false})})})();</script>'''
open(R+'/contact.html','w').write(h+'\n'+nav+'\n'+body+'\n'+tail)
# 3. Your Town form posts to the inbox
p=R+'/your-town.html'; s=open(p).read()
a="if(!live){location.href='mailto:info@civiclanding.com?subject='+encodeURIComponent('Your town: '+zip)+'&body='+encodeURIComponent(p.p_prompt+'\\n\\n'+ans+'\\n\\nTown: '+p.p_town+' '+zip);return}"
b=r"""if(!live){const fd=new FormData(f);fd.set('type','your-town');fd.set('subject','Your town: '+zip);const bt=f.querySelector('button');bt.disabled=true;say('Sending…',true);
  try{const r=await fetch('/api/submit',{method:'POST',headers:{'Accept':'application/json'},body:fd});const j=await r.json().catch(()=>({}));
   if(r.ok&&j.ok){say('Received. A person will read it before anything appears. Another answer is welcome.',true);f.answer.value=''}else say(j.error||'Something went wrong. Please try again.')}
  catch(_){say('No connection. Please try again.')} bt.disabled=false;return}"""
s=s.replace(a,b) if a in s else s
s=s.replace("Try again, or write to info@civiclanding.com.","Please try again.")
if 'name="website"' not in s:
    s=s.replace('</form>','<div style="position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"></div></form>',1)
open(p,'w').write(s)
# 4. Research Your Town: submit the report through a form
p=R+'/research-your-town.html'; s=open(p).read()
a='<p>When the report is done, email it to Civic Landing. Paste it into the message or attach it as a file. Say how you would like to be credited, or ask to stay anonymous.</p>\n<p><a id="ryt-mail" class="ryt-btn" href="mailto:info@civiclanding.com?subject=Town%20report">Email my town report</a></p>'
b='''<p>When the report is done, paste it below and send it. Say how you would like to be credited, or leave the credit blank to stay anonymous.</p>
<form id="ryt-send" class="ryt-send">
<input type="hidden" name="type" value="town-report"><input type="hidden" name="subject" id="ryt-subj" value="Town report">
<label for="ryt-report">The report</label><textarea id="ryt-report" name="report" rows="12" required maxlength="60000" style="width:100%;box-sizing:border-box;font:inherit;padding:11px 12px;border:1px solid #B8B5AA;background:#FCFBF8"></textarea>
<label for="ryt-credit">Credit me as <span style="font-weight:400;color:#656D69">(optional)</span></label><input id="ryt-credit" name="credit" maxlength="120" style="width:100%;box-sizing:border-box;font:inherit;padding:11px 12px;border:1px solid #B8B5AA;background:#FCFBF8">
<label for="ryt-tie">My tie to this town <span style="font-weight:400;color:#656D69">(optional)</span></label><input id="ryt-tie" name="tie" maxlength="200" style="width:100%;box-sizing:border-box;font:inherit;padding:11px 12px;border:1px solid #B8B5AA;background:#FCFBF8">
<label for="ryt-email">Email <span style="font-weight:400;color:#656D69">(optional, to hear which facts held up)</span></label><input id="ryt-email" name="email" type="email" maxlength="200" style="width:100%;box-sizing:border-box;font:inherit;padding:11px 12px;border:1px solid #B8B5AA;background:#FCFBF8">
<div style="position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"></div>
<p style="margin-top:18px"><button type="submit" class="ryt-btn">Send my town report</button></p>
<p id="ryt-sent" role="status" aria-live="polite"></p>
</form>'''
s=s.replace(a,b) if a in s else s
a2="""$('ryt-mail').href='mailto:info@civiclanding.com?subject='+encodeURIComponent('Town report: '+label)+'&body='+encodeURIComponent('Town report for '+label+'\\n\\nCredit me as (or write "anonymous"):\\nMy tie to this town:\\n\\n[Paste the report below, or attach it as a file.]\\n');"""
s=s.replace(a2,"$('ryt-subj').value='Town report: '+label;")
js="""<script>(function(){var f=document.getElementById('ryt-send');if(!f)return;var st=document.getElementById('ryt-sent');
f.addEventListener('submit',function(e){e.preventDefault();var b=f.querySelector('button');if(f.report.value.trim().length<20){st.textContent='Paste the report before sending.';return}
b.disabled=true;st.textContent='Sending\\u2026';fetch('/api/submit',{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)}).then(function(r){return r.json().then(function(j){return{ok:r.ok&&j.ok,j:j}})}).then(function(x){
if(x.ok){st.textContent='Received. Thank you. Every fact will be checked before anything is published.';f.report.value=''}else{st.textContent=(x.j&&x.j.error)||'Something went wrong. Please try again.'}b.disabled=false}).catch(function(){st.textContent='No connection. Please try again.';b.disabled=false})})})();</script>"""
s=s.replace('</main>',js+'\n</main>',1) if 'ryt-send\')' not in s else s
open(p,'w').write(s)
# 2. rewrite mailto links everywhere
pat=re.compile(r'href="mailto:info@civiclanding\.com(?:\?([^"]*))?"')
n=0
for f in glob.glob(ROOT+'/**/*.html',recursive=True):
    s=open(f).read(); o=s
    rel=os.path.relpath(R+'/contact.html',os.path.dirname(f))
    def rep(m):
        q=urllib.parse.parse_qs(html.unescape(m.group(1) or ''))
        subj=(q.get('subject',[''])[0]).replace('Civic Landing — ','').replace('Civic Landing — ','').strip()
        if subj in ('Inquiry','Civic Landing Inquiry'): subj=''
        k=kind(subj)
        if subj.startswith('Send me the Weekly Roundup'): k='contact'
        qs=urllib.parse.urlencode({k2:v for k2,v in (('type',k),('subject',subj)) if v})
        return f'href="{rel}?{html.escape(qs)}"'
    s=pat.sub(rep,s)
    s=s.replace('>info@civiclanding.com</a>','>the contact form</a>')
    s=s.replace('<p class="contact-address"><a href="'+rel,'<p class="contact-address"><a href="'+rel)
    if s!=o: open(f,'w').write(s); n+=1
print('files rewritten',n)
# 5. sitemap: contact page excluded (noindex); nothing to add
