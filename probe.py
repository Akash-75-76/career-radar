"""Try a list of career sites and say which hiring system each one uses. Temporary test."""
import concurrent.futures as cf, json, re, urllib.parse, sys
import radar as r
r.SEARCHES = (("", "Pune"),)
HOSTS = open("probe.txt").read().split()
def one(h):
    res = []
    try:
        p = r.get(f"https://{h}/search/?q=&locationsearch=Pune&sortColumn=referencedate&sortDirection=desc", raw=True, tries=1); code = r.last.code
        if p and "jobTitle-link" in p: res.append(("successfactors", p.lower().count("jobtitle-link"), p.lower().count("pune")))
        elif p and "jobs2web" in p: res.append(("successfactors", 0, p.lower().count("pune")))
        p = r.get(f"https://{h}/search-jobs/Pune", raw=True, tries=1)
        if p and "search-results" in p and "/job/" in p: res.append(("radancy", len(set(re.findall(r'/job/[^/"]+/[^/"]+/\d+/\d+', p))), p.lower().count("/job/pune")))
        d = r.get(f"https://{h}/api/jobs?location=Pune%2C%20India&page=1&limit=20", tries=1)
        if isinstance(d, dict) and "jobs" in d: res.append(("jibe", d.get("totalCount") or len(d["jobs"]), 0))
        for path in ("global/en", "in/en", "us/en"):
            p = r.get(f"https://{h}/{path}/search-results?keywords=Pune", raw=True, tries=1)
            if p and "eagerLoadRefineSearch" in p:
                m = re.search(r'"eagerLoadRefineSearch":\{"status":\d+,"hits":(\d+),"totalHits":(\d+)', p)
                res.append((f"phenom {path}", int(m[2]) if m else -1, p.lower().count("pune"))); break
        dom = ".".join(h.split(".")[-2:]) if not h.endswith(".co.in") else ".".join(h.split(".")[-3:])
        for u in (f"https://{h}/api/apply/v2/jobs?domain={dom}&query=&location=Pune&num=10", f"https://{h}/api/pcsx/search?domain={dom}&query=&location=Pune&num=10"):
            d = r.get(u, tries=1)
            n = isinstance(d, dict) and (d.get("count") or (d.get("data") or {}).get("count"))
            if n: res.append((f"eightfold {dom}", n, 0)); break
        return h, res, code
    except Exception as e:
        return h, res, repr(e)[:80]
with cf.ThreadPoolExecutor(40) as ex:
    for h, res, code in ex.map(one, HOSTS):
        print("PROBE", h, res or f"nothing ({code})", flush=True)
