"""Look at company career pages and print which hiring system they link to. Temporary test."""
import concurrent.futures as cf, re, json, sys
import radar as r
PAT = re.compile(r"""https?:\\?/\\?/([a-z0-9.-]+\.(?:myworkdayjobs\.com|myworkdaysite\.com)[a-zA-Z0-9_/.-]*|[a-z0-9.-]+\.oraclecloud\.com/hcmUI/CandidateExperience[a-zA-Z0-9_/-]*|[a-z0-9.-]+\.(?:icims\.com|eightfold\.ai|avature\.net|darwinbox\.in|darwinbox\.com|keka\.com|zohorecruit\.(?:com|in)|ripplehire\.com|turbohire\.co|bamboohr\.com|recruitee\.com|workable\.com|freshteam\.com|jobvite\.com|taleo\.net|successfactors\.(?:com|eu)|peoplestrong\.com|jobs2web\.com)|(?:jobs|careers)\.smartrecruiters\.com/[A-Za-z0-9_-]+|(?:job-)?boards\.(?:eu\.)?greenhouse\.io/[a-z0-9_-]+|jobs\.(?:eu\.)?lever\.co/[a-z0-9_-]+|jobs\.ashbyhq\.com/[A-Za-z0-9_.-]+|apply\.workable\.com/[a-z0-9_-]+)""")
WORDS = ["phenompeople", "tbcdn.talentbrew", "jobs2web", "jibeapply", "vscdn.net", "rmkcdn", "attrax", "ttcportals", "clinch"]
def one(u):
    if not u.startswith("http"): u = "https://" + u
    try:
        p = r.get(u, raw=True, tries=1)
        code = r.last.code
        if not p: return u, code
        found = {}
        for m in PAT.findall(p.replace("\\/", "/")): found[m[:110]] = found.get(m[:110], 0) + 1
        return u, sorted(found, key=lambda k: -found[k])[:5], [w for w in WORDS if w in p], len(p)
    except Exception as e: return u, repr(e)[:80]
def unify(h):
    out = []
    for loc in ("en_US", "en_GB"):
        c = dict(host=h, locale=loc)
        d = r.get(f"https://{h}/services/recruiting/v1/jobs", dict(locale=loc, pageNumber=0, sortBy="date", keywords="", location="Pune", facetFilters={}, brand="", skills=[], categoryId=0, alertId="", rcmCandidateId=""), tries=1)
        out.append((loc, r.last.code, json.dumps(d)[:600] if d else None))
    return h, out
S = open("probe.txt").read().split("\n")
urls = [x for l in S if not l.startswith("SF ") for x in l.split()]
sf = [x for l in S if l.startswith("SF ") for x in l[3:].split()]
with cf.ThreadPoolExecutor(30) as ex:
    for x in ex.map(unify, sf): print("PROBE SF", *x, flush=True)
    for x in ex.map(one, urls): print("PROBE", *x, flush=True)
