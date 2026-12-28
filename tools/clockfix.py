# Keeps the moratorium clock's labels in step with today's date. Rerunnable.
import os,re
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site','record','index.html'); r=open(p).read()
r=r.replace("svg,'3 Dec 2026');","svg,today.toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'}));")
r=r.replace('and extensions have not been checked.','and extensions are shown where a source reports them.')
r=r.replace("${prior.length===1?'One estimate falls':prior.length+' estimates fall'} before today, so ${prior.length===1?'that term':'those terms'} may have run.","${prior.length===0?'None falls before today.':(prior.length===1?'One estimate falls':prior.length+' estimates fall')+' before today, so '+(prior.length===1?'that term':'those terms')+' may have run.'}")
open(p,'w').write(r)
