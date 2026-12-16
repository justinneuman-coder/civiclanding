# Makes every copy of the Record data agree with the master copy embedded in record/index.html:
# the homepage map, the public JSON and CSV downloads, and the "last verified" date.
import re,json,csv,os,sys,datetime
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site'); R=ROOT+'/record'
TODAY=datetime.date.today().isoformat()
p=R+'/index.html'; r=open(p).read()
m=re.search(r'(<script id="data" type="application/json">)(.*?)(</script>)',r,re.S); D=json.loads(m.group(2))
STATE=('State of','Commonwealth','Massachusetts Department','Multiple ','ISO New England','New York State','New York Public')
for x in D['policy']:
    if x['jurisdiction'].startswith(STATE) and x['id'] in ('pol-114','pol-115','pol-116'): x['lat']=None; x['lng']=None
r=r[:m.start(2)]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+r[m.end(2):]
r=re.sub(r'last verified \d{4}-\d{2}-\d{2}, updated \d{4}-\d{2}-\d{2}',f'last verified {TODAY}, updated {TODAY}',r)
open(p,'w').write(r)
# homepage map
h=open(ROOT+'/index.html').read()
hm=re.search(r'(<script id="hmap" type="application/json">)(.*?)(</script>)',h,re.S)
AK=['id','state','jurisdiction','action','status','date','summary','lat','lng','adopted']
PK=['id','state','municipality','project_name','status','size_mw','developer','latest_event','lat','lng']
H={'projects':[{k:x.get(k) for k in PK} for x in D['projects']],'actions':[{k:x.get(k) for k in AK} for x in D['policy'] if x.get('lat') is not None]}
h=h[:hm.start(2)]+json.dumps(H,ensure_ascii=False,separators=(',',':'))+h[hm.end(2):]
h=re.sub(r'(Town actions</[^>]+>\s*<[^>]+>)\d+',lambda mm:mm.group(1)+str(len(H['actions'])),h)
open(ROOT+'/index.html','w').write(h)
# downloads
for k in ['policy','projects','sites']:
    json.dump({'generated':TODAY,k:D[k]},open(f'{R}/data/{k}.json','w'),indent=1,ensure_ascii=False)
def flat(v):
    if isinstance(v,list): return ' | '.join(x['url'] if isinstance(x,dict) and 'url' in x else (json.dumps(x,ensure_ascii=False) if isinstance(x,dict) else str(x)) for x in v)
    if isinstance(v,dict): return json.dumps(v,ensure_ascii=False)
    return '' if v is None else v
for k in ['projects','sites']:
    fn=f'{R}/data/{k}.csv'; head=open(fn).readline().strip().split(',')
    with open(fn,'w',newline='') as f:
        w=csv.writer(f); w.writerow(head)
        for x in D[k]:
            w.writerow([flat(x.get('sources' if c=='source_urls' and 'source_urls' not in x else c)) for c in head])
with open(f'{R}/data/policy.csv','w',newline='') as f:
    head=['id','state','jurisdiction','action','status','adopted','date','summary','extended_to','lat','lng','source_urls']
    w=csv.writer(f); w.writerow(head)
    for x in D['policy']: w.writerow([flat(x.get('sources' if c=='source_urls' else c)) for c in head])
print('policy',len(D['policy']),'map actions',len(H['actions']),'verified',TODAY)
