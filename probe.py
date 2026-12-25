"""Measure how Workday answers, so that the reader can stay within what it accepts. Temporary test."""
import json, time, urllib.request, urllib.error, collections, random
import radar as r
b=[c for c in json.load(open('companies/big.json')) if c['system']=='workday']
for c in json.load(open('companies/found.json')):
    if c['system']=='workday':
        t,w,s=c['slug'].split('|'); b.append(dict(name=t,host=f'{t}.{w}.myworkdayjobs.com',site=s))
random.seed(4); random.shuffle(b)
def ask(c, body):
    u=f"https://{c['host']}/wday/cxs/{c['host'].split('.')[0]}/{c['site']}/jobs"
    t=time.monotonic()
    try:
        with urllib.request.urlopen(urllib.request.Request(u,json.dumps(body).encode(),{"User-Agent":r.UA,"Accept":"application/json","Content-Type":"application/json"}),timeout=25) as x:
            d=json.loads(x.read()); return 200, d.get('total'), bool(r.india_filter(d.get('facets'))), [f.get('facetParameter') for f in d.get('facets') or []], round(time.monotonic()-t,1)
    except urllib.error.HTTPError as e: return e.code, dict((k,v) for k,v in e.headers.items() if k.lower() in('retry-after','server','x-ratelimit-remaining','cf-ray','via')), e.read()[:120], round(time.monotonic()-t,1)
    except Exception as e: return repr(e)[:60], round(time.monotonic()-t,1)
begin=time.monotonic()
for gap,part in ((0.7,b[:90]),(0.3,b[90:200])):
    n=collections.Counter()
    for c in part:
        a=ask(c,{"appliedFacets":{},"limit":20,"offset":0,"searchText":""}); pod=c['host'].split('.')[1]
        n[(a[0],pod)]+=1
        print("PROBE",round(time.monotonic()-begin),gap,c['host'],*a,flush=True)
        if a[0]==429:
            time.sleep(3); a=ask(c,{"appliedFacets":{},"limit":20,"offset":0,"searchText":""}); print("PROBE   again after 3s",a[0],flush=True); n[('again',a[0])]+=1
        time.sleep(gap)
    print("PROBE SUM",gap,dict(n),flush=True)
