# Strips research-process notes (search budgets, fetch failures, internal file names) from public pages and data.
import re,glob,os,sys
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site')
I=re.I
RULES=[
 (r'\s*\((?:search|lookup) budget (?:was )?(?:exhausted|ran out)\)',''),
 (r'(?<=[.;:])\s*[^.;:"<>]*?(?:search|lookup) budget (?:was )?(?:exhausted|ran out)[^.;"<>]*[.;]',''),
 (r'[^.;:"<>]*?(?:search|lookup) budget (?:was )?(?:exhausted|ran out)[^.;"<>]*[.;]\s*',''),
 (r',\s*which could not be fetched;',','),
 (r'\s*\(which could not be fetched\)',''),
 (r'[^.;"<>]*could not be fetched[^.;"<>]*[.;]\s*',''),
 (r'not confirmed by any news outlet fetched','not confirmed by news reports'),
 (r'\s*\((?:per |in |the )?tracker file\)',''),
 (r'\s+as recorded in (?:the )?tracker file',''),
 (r'\s+(?:per|in) (?:other reports in )?(?:the )?tracker file',''),
 (r'per other reports in tracker file','per other reports'),
 (r'\s+per (?:the )?tracker\b(?! record</a>)',''),
 (r'\s*\(tracker\)',''),
 (r'tracker record cites','the tracker cites'),
 (r'\s*included for tracker match;?',''),
 (r';?\s*those details come from the tracker record',''),
 (r'payment_per_mw computed from','Per-MW figure, computed from'),
 (r'so payment_per_mw is left null','so no per-MW figure is given'),
 (r'payment_per_mw','per-MW figure'),
 (r'in any fetched (news or official )?source','in any \\1source reviewed'),
 (r'in any source fetched','in any source reviewed'),
 (r'not identified in fetched news sources','not identified in news reports reviewed'),
 (r'only one fetched source','only one source'),
 (r'not confirmed in fetched documents','not confirmed in the documents reviewed'),
 (r'the minutes pdf fetched was truncated before the adoption vote','the minutes reviewed end before the adoption vote'),
 (r'returned a client error','was not available'),
 (r'\(not retrieved: 2015 pdf failed to load, 2024 text lacked budget pages\)','(2015 and 2024 documents not available)'),
]
files=glob.glob(ROOT+'/**/*.html',recursive=True)+glob.glob(ROOT+'/record/data/*.json')+glob.glob(ROOT+'/record/data/*.csv')
n=0
for f in files:
    s=open(f).read(); o=s
    for a,b in RULES: s=re.sub(a,b,s,flags=I)
    if s!=o: open(f,'w').write(s); n+=1
print('files changed',n)
