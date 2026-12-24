"""Career Radar: reads company career pages every day and keeps only the
early-career software and DevOps jobs that are worth a look.

  python radar.py discover   find which hiring system each company in candidates.txt uses
  python radar.py scan       read every known career page and write data/
"""
import concurrent.futures as cf
import datetime as dt
import html
import json
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).parent
TODAY = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)).date()
UA = "career-radar (+https://github.com/Akash-75-76/career-radar)"
gates = defaultdict(lambda: threading.Semaphore(8))
gates["apply.workable.com"] = threading.Semaphore(2)


def get(url, body=None, tries=2, raw=False):
    host = urllib.parse.urlsplit(url).netloc
    headers = {"User-Agent": UA, "Accept": "text/html" if raw else "application/json"}
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    for n in range(tries):
        try:
            with gates[host]:
                req = urllib.request.Request(url, data=data, headers=headers)
                with urllib.request.urlopen(req, timeout=25) as r:
                    text = r.read().decode("utf-8", "replace")
            return text if raw else json.loads(text)
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503) and n + 1 < tries:
                time.sleep(4 * (n + 1))
                continue
            return None
        except Exception:
            if n + 1 == tries:
                return None
            time.sleep(1)


def strip(text):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(html.unescape(text or ""))))


def job(title, place, url, date="", text="", intern=False):
    return dict(title=(title or "").strip(), place=place or "", url=url or "", posted=(date or "")[:10],
                text=strip(text), intern=intern)


# ---------- one reader per hiring system; each returns a list of jobs, or None if the page is missing ----------

def greenhouse(s, full=True):
    d = get(f"https://boards-api.greenhouse.io/v1/boards/{s}/jobs" + ("?content=true" if full else ""))
    if not d or "jobs" not in d:
        return None
    out = []
    for j in d["jobs"]:
        places = [(j.get("location") or {}).get("name") or ""] + [o.get("name") or "" for o in j.get("offices") or []]
        out.append(job(j["title"], "; ".join(dict.fromkeys(p for p in places if p)), j["absolute_url"],
                       j.get("first_published") or j.get("updated_at"), j.get("content")))
    return out


def lever(s, full=True):
    d = get(f"https://api.lever.co/v0/postings/{s}?mode=json")
    if not isinstance(d, list) or not d:
        return None
    out = []
    for j in d:
        c = j.get("categories") or {}
        places = c.get("allLocations") or [c.get("location") or ""]
        if j.get("country") == "IN":
            places = places + ["India"]
        if j.get("workplaceType") == "remote":
            places = places + ["Remote"]
        text = (j.get("descriptionPlain") or "") + " ".join(l.get("content", "") for l in j.get("lists") or [])
        day = dt.datetime.fromtimestamp((j.get("createdAt") or 0) / 1000, dt.timezone.utc).date().isoformat()
        out.append(job(j["text"], "; ".join(p for p in places if p), j["hostedUrl"], day, text,
                       "intern" in (c.get("commitment") or "").lower()))
    return out


def ashby(s, full=True):
    d = get(f"https://api.ashbyhq.com/posting-api/job-board/{s}")
    if not d or not d.get("jobs"):
        return None
    out = []
    for j in d["jobs"]:
        places = [j.get("location")] + [x.get("location") for x in j.get("secondaryLocations") or []]
        places.append(((j.get("address") or {}).get("postalAddress") or {}).get("addressCountry"))
        if j.get("isRemote"):
            places.append("Remote")
        out.append(job(j["title"], "; ".join(p for p in places if p), j["jobUrl"], j.get("publishedAt"),
                       j.get("descriptionPlain"), j.get("employmentType") == "Intern"))
    return out


def smartrecruiters(s, full=True):
    out, offset = [], 0
    while offset < 500:
        d = get(f"https://api.smartrecruiters.com/v1/companies/{s}/postings?country=in&limit=100&offset={offset}")
        if not d or not d.get("totalFound"):
            return out or None
        for j in d["content"]:
            loc = j.get("location") or {}
            label = " ".join(str((j.get(k) or {}).get("label", "")) for k in ("typeOfEmployment", "experienceLevel"))
            out.append(job(j["name"], f"{loc.get('city', '')}, India" + ("; Remote" if loc.get("remote") else ""),
                           f"https://jobs.smartrecruiters.com/{s}/{j['id']}", j.get("releasedDate"), "",
                           "intern" in label.lower()))
        offset += 100
        if offset >= d["totalFound"]:
            break
    return out


def workable(s, full=True):
    d = get(f"https://apply.workable.com/api/v1/widget/accounts/{s}?details=true")
    if not d or not d.get("jobs"):
        return None
    return [job(j["title"], ", ".join(filter(None, [j.get("city"), j.get("country")])) + ("; Remote" if j.get("telecommuting") else ""),
                j.get("url"), j.get("published_on"), j.get("description"), "intern" in (j.get("employment_type") or "").lower())
            for j in d["jobs"]]


def recruitee(s, full=True):
    d = get(f"https://{s}.recruitee.com/api/offers/")
    if not d or not d.get("offers"):
        return None
    return [job(j["title"], f"{j.get('location') or ''}, {j.get('country') or ''}" + ("; Remote" if j.get("remote") else ""),
                j.get("careers_url"), j.get("published_at"), (j.get("description") or "") + (j.get("requirements") or ""),
                "intern" in (j.get("employment_type_code") or "")) for j in d["offers"]]


def breezy(s, full=True):
    d = get(f"https://{s}.breezy.hr/json")
    if not isinstance(d, list) or not d:
        return None
    return [job(j.get("name"), (j.get("location") or {}).get("name", "") + " " + (((j.get("location") or {}).get("country") or {}).get("name") or ""),
                j.get("url"), j.get("published_date"), "", "intern" in str((j.get("type") or {}).get("name")).lower()) for j in d]


def zoho(s, full=True):
    """Zoho Recruit pages carry their jobs as JSON inside a hidden input."""
    for tld in ("in", "com"):
        page = get(f"https://{s}.zohorecruit.{tld}/jobs/Careers", raw=True, tries=1)
        m = page and re.search(r'id="jobs"[^>]*value="([^"]*)"|value="([^"]*)"[^>]*id="jobs"', page)
        if not m:
            continue
        try:
            rows = json.loads(html.unescape(m[1] or m[2]))
        except ValueError:
            continue
        return [job(j.get("Posting_Title") or j.get("Job_Opening_Name"),
                    ", ".join(filter(None, [j.get("City"), j.get("Country")])) + ("; Remote" if j.get("Remote_Job") else ""),
                    f"https://{s}.zohorecruit.{tld}/jobs/Careers/{j.get('id')}", j.get("Date_Opened"),
                    j.get("Job_Description"), "intern" in str(j.get("Job_Type")).lower()) for j in rows] or None
    return None


READERS = dict(greenhouse=greenhouse, lever=lever, ashby=ashby, smartrecruiters=smartrecruiters,
               workable=workable, recruitee=recruitee, breezy=breezy, zoho=zoho)


def workday(c):
    base = f"https://{c['host']}/wday/cxs/{c['host'].split('.')[0]}/{c['site']}"
    seen, ok = {}, False
    for words in ("intern india", "software engineer intern", "graduate india", "associate software engineer india"):
        for offset in (0, 20):
            d = get(base + "/jobs", {"appliedFacets": {}, "limit": 20, "offset": offset, "searchText": words})
            if d is None:
                break
            ok = True
            for p in d.get("jobPostings") or []:
                if p.get("externalPath") and p.get("title"):
                    seen[p["externalPath"]] = p
            if len(d.get("jobPostings") or []) < 20:
                break
    if not ok:
        return None
    out = []
    for path, p in seen.items():
        place = (p.get("locationsText") or "") + " " + path.split("/")[2].replace("-", " ") if path.count("/") > 2 else p.get("locationsText") or ""
        item = job(p["title"], place, f"https://{c['host']}/{c['site']}{path}")
        if title_level(item) and not NOT_ROLE.search(item["title"]) and (INDIA.search(place) or "ocations" in place):
            info = (get(base + path) or {}).get("jobPostingInfo") or {}
            if info:
                places = [info.get("location") or ""] + (info.get("additionalLocations") or [])
                places.append(((info.get("country") or {}).get("descriptor")) or "")
                item = job(p["title"], "; ".join(x for x in places if x), info.get("externalUrl") or item["url"],
                           info.get("startDate"), info.get("jobDescription"))
        out.append(item)
    return out


def eightfold(c):
    out, ok = {}, False
    for words in ("intern", "software engineer intern", "graduate"):
        q = urllib.parse.urlencode(dict(domain=c["domain"], query=words, location="India", start=0, num=50, sort_by="timestamp"))
        d = get(f"https://{c['host']}/api/apply/v2/jobs?{q}")
        rows = (d or {}).get("positions")
        if rows is None:
            d = get(f"https://{c['host']}/api/pcsx/search?{q}")
            rows = ((d or {}).get("data") or {}).get("positions")
        if rows is None:
            continue
        ok = True
        for j in rows:
            when = j.get("t_create") or j.get("postedTs") or 0
            url = j.get("canonicalPositionUrl") or j.get("positionUrl") or f"/careers/job/{j['id']}"
            if url.startswith("/"):
                url = f"https://{c['host']}{url}"
            out[j["id"]] = job(j.get("name"), "; ".join(j.get("locations") or [j.get("location") or ""]), url,
                               dt.datetime.fromtimestamp(when, dt.timezone.utc).date().isoformat() if when else "",
                               j.get("job_description"))
    return list(out.values()) if ok else None


def oracle(c):
    out, ok = {}, False
    for words in ("intern", "software engineer", "graduate"):
        finder = f"findReqs;siteNumber={c['site']},keyword={urllib.parse.quote(words)},location=India,limit=50,sortBy=POSTING_DATES_DESC"
        d = get(f"https://{c['host']}/hcmRestApi/resources/latest/recruitingCEJobRequisitions?onlyData=true&expand=requisitionList.secondaryLocations&finder={finder}")
        if not d or not d.get("items"):
            continue
        ok = True
        for j in d["items"][0].get("requisitionList") or []:
            places = [j.get("PrimaryLocation") or ""] + [x.get("Name") or "" for x in j.get("secondaryLocations") or []]
            out[j["Id"]] = job(j.get("Title"), "; ".join(places),
                               f"https://{c['host']}/hcmUI/CandidateExperience/en/sites/{c['site']}/job/{j['Id']}",
                               j.get("PostedDate"), j.get("ShortDescriptionStr"))
    return list(out.values()) if ok else None


def amazon(c):
    out, ok = [], False
    for words in ("intern", "software development engineer", "graduate"):
        q = urllib.parse.urlencode({"normalized_country_code[]": "IND", "base_query": words, "result_limit": 100, "sort": "recent"})
        d = get(f"https://www.amazon.jobs/en/search.json?{q}")
        if not d or "jobs" not in d:
            continue
        ok = True
        for j in d["jobs"]:
            try:
                day = dt.datetime.strptime(re.sub(r"\s+", " ", j.get("posted_date") or ""), "%B %d, %Y").date().isoformat()
            except ValueError:
                day = ""
            out.append(job(j["title"], j.get("normalized_location") or j.get("location"), "https://www.amazon.jobs" + j["job_path"], day,
                           (j.get("basic_qualifications") or "") + " " + (j.get("description") or "")))
    return out if ok else None


BIG = dict(workday=workday, eightfold=eightfold, oracle=oracle, amazon=amazon)

# ---------- what is worth a look ----------

INDIA = re.compile(r"\bindia\b|bengaluru|bangalore|\bpune\b|mumbai|chennai|hyderabad|delhi|gurgaon|gurugram|noida|kolkata|ahmedabad|kochi|jaipur|\bIND\b|, IN\b", re.I)
PUNE = re.compile(r"\bpune\b", re.I)
BLR = re.compile(r"bengaluru|bangalore", re.I)
REMOTE = re.compile(r"remote|work from home|anywhere", re.I)
CITY = re.compile(r"mumbai|chennai|hyderabad|delhi|gurgaon|gurugram|noida|kolkata|ahmedabad|kochi|jaipur|coimbatore|indore|trivandrum|thiruvananthapuram|chandigarh|mohali|nagpur|vadodara", re.I)

INTERN = re.compile(r"\bintern(ship|s)?\b|\bco-?op\b|\bapprentice", re.I)
ENTRY = re.compile(r"\bfresher|new ?grad|graduate|university|campus|early career|entry[ -]level|junior|\bjr\b|\btrainee|"
                   r"\bsde[ -]*(1|i)\b|(engineer|developer|programmer)[ ,-]*(1|i)\b|associate (software|developer|engineer|devops|cloud|full|back|front|sde|member of technical)|"
                   r"software (engineer|developer)[ ,-]*associate|member of technical staff[ ,-]*(1|i)\b", re.I)
SENIOR = re.compile(r"senior|\bsr\b|\blead\b|principal|\bstaff\b|manager|director|architect|head of|\bvp\b|(engineer|developer|sde)[ ,-]*(2|3|4|ii|iii|iv)\b|experienced|specialist", re.I)
PLAIN = re.compile(r"^(software (development )?engineer|software developer|sde|backend (engineer|developer)|back[- ]end engineer|frontend (engineer|developer)|front[- ]end engineer|"
                   r"full[- ]?stack (engineer|developer)|devops engineer|cloud engineer|web developer|member of technical staff)\b", re.I)
ROLE = re.compile(r"software|developer|\bsde\b|\bswe\b|full[ -]?stack|back[ -]?end|front[ -]?end|\bweb\b|devops|cloud|site reliability|\bsre\b|platform engineer|"
                  r"infrastructure|programmer|engineering intern|intern[ ,-]*engineering|member of technical|\bmern\b|react|node|technology (intern|graduate|analyst)|tech(nical)? intern|"
                  r"^(engineer|engineering|it|technology)?[ -]*(intern(ship)?|graduate|trainee)( program(me)?)?( 2027)?$|engineer(ing)? (intern|trainee|graduate)|intern[ ,(-]+(engineer|r&d)", re.I)
NOT_ROLE = re.compile(r"data (scien|analy|engineer|entry|annot)|machine learning|\bml\b|\bai\b|artificial|deep learning|research|scientist|analyst(?!.*(software|developer))|sales|marketing|account|"
                      r"finance|\bhr\b|human resource|recruit|talent|legal|customer|support|success|design(er)? intern|graphic|\bux\b|\bui/ux\b|content|copywrit|operations intern|supply|"
                      r"\bqa\b|quality|\btest(er|ing)?\b|sdet|hardware|mechanical|electrical|electronic|civil|silicon|asic|rtl|vlsi|\bsoc\b|physical design|verification|validation|firmware|embedded|"
                      r"\bphd\b|trader|trading|quant|product manage|program manage|project manage|business|solutions? (engineer|consult)|pre-?sales|android|\bios\b|salesforce|\bsap\b|mainframe|manufactur|audit|\btax\b", re.I)
FRESH = re.compile(r"\b0 ?(-|–|to) ?[1-3] ?(\+ )?y|fresher|202[67] (batch|grad|pass)|(class|batch) of 2027|graduating in 2027|final[- ]year|recent graduate|new grad|no (prior )?experience", re.I)
YEARS = re.compile(r"(\d{1,2}) ?(?:\+|(?:-|–|to) ?\d{1,2} ?\+?)? ?(?:years?|yrs?)", re.I)
OLD = re.compile(r"\b(2024|2025|2026) (?:batch|grad|pass|summer)|summer (2024|2025|2026)|(fall|winter|spring) (2024|2025|2026)\b|(class|batch) of (2024|2025|2026)", re.I)


def title_level(j):
    t = j["title"]
    if SENIOR.search(t) and not INTERN.search(t):
        return None
    if INTERN.search(t) or j["intern"]:
        return "internship"
    if ENTRY.search(t):
        return "fresher"
    if PLAIN.search(t):
        return "open level"
    return None


def area(place):
    """Where he can work: Pune, work from home in India, Bengaluru. Other Indian cities are kept in a separate list."""
    if PUNE.search(place):
        return "Pune"
    if REMOTE.search(place) and INDIA.search(place) and not (CITY.search(place) and not re.search(r"remote", place, re.I)):
        return "Remote"
    if BLR.search(place):
        return "Bengaluru"
    if CITY.search(place):
        return "Other city"
    if INDIA.search(place):
        return "India"
    return None


def judge(j):
    level = title_level(j)
    where = area(j["place"])
    if not level or not where or not ROLE.search(j["title"]) or NOT_ROLE.search(j["title"]):
        return None
    if OLD.search(j["title"]) and "2027" not in j["title"]:
        return None
    years = [int(y) for y in YEARS.findall(j["text"]) if int(y) < 20]
    need = min(years) if years else None
    fresh = bool(FRESH.search(j["text"]))
    if level == "fresher" and need is not None and need >= 2 and not fresh:
        return None
    if level == "open level" and not (fresh or need == 0):
        return None
    return dict(title=j["title"], level=level, area=where, place=j["place"][:120], posted=j["posted"],
                years=need, mentions_2027="2027" in j["title"] + j["text"], url=j["url"])


# ---------- commands ----------

def load(name, default):
    p = ROOT / name
    return json.loads(p.read_text()) if p.exists() else default


def save(name, value):
    (ROOT / name).write_text(json.dumps(value, indent=1, ensure_ascii=False) + "\n")


def candidates():
    out = []
    for line in (ROOT / "companies/candidates.txt").read_text().splitlines():
        line = line.split("#")[0].strip()
        out += line.split()
    return list(dict.fromkeys(out))


def discover():
    known = {(c["system"], c["slug"].lower()): c for c in load("companies/found.json", [])}

    def probe(a):
        system, slug = a
        jobs = READERS[system](slug, False)
        n = sum(bool(INDIA.search(j["place"])) for j in jobs or [])
        return dict(system=system, slug=slug, india_jobs=n) if n else None

    todo = [(s, c) for c in candidates() for s in READERS]
    with cf.ThreadPoolExecutor(48) as ex:
        for r in ex.map(probe, todo):
            if r:
                known[(r["system"], r["slug"].lower())] = r
    rows = sorted(known.values(), key=lambda c: (c["slug"].lower(), c["system"]))
    save("companies/found.json", rows)
    print(f"tried {len(candidates())} names, {len(rows)} career pages with jobs in India")


def scan():
    small = load("companies/found.json", [])
    big = load("companies/big.json", [])
    tasks = [(c["slug"], c["system"], lambda c=c: READERS[c["system"]](c["slug"])) for c in small]
    tasks += [(c["name"], c["system"], lambda c=c: BIG[c["system"]](c)) for c in big]
    old = {j["url"]: j for j in load("data/open.json", [])}
    first_run = not old
    found, unread, total = {}, [], 0

    def run(t):
        try:
            return t, t[2]()
        except Exception as e:
            print("error", t[0], t[1], repr(e))
            return t, None

    with cf.ThreadPoolExecutor(32) as ex:
        for (name, system, _), jobs in ex.map(run, tasks):
            if jobs is None:
                unread.append(f"{name} ({system})")
                # keep what we knew for a page that could not be read today
                found.update({u: j for u, j in old.items() if j["company"] == name})
                continue
            total += len(jobs)
            for j in jobs:
                r = judge(j)
                if r:
                    seen = old.get(r["url"], {}).get("first_seen") or TODAY.isoformat()
                    found[r["url"]] = dict(company=name, **r, first_seen=seen)

    order = {"Pune": 0, "Remote": 1, "India": 2, "Bengaluru": 3, "Other city": 4}
    jobs = sorted(found.values(), key=lambda j: (order[j["area"]], j["level"], j["company"].lower(), j["title"]))
    cut = (TODAY - dt.timedelta(days=2)).isoformat()
    new = [j for j in jobs if j["first_seen"] >= cut and (not first_run or not j["posted"] or j["posted"] >= (TODAY - dt.timedelta(days=30)).isoformat())]
    save("data/open.json", jobs)
    save("data/new.json", new)
    save("data/status.json", dict(date=TODAY.isoformat(), career_pages=len(tasks), read=len(tasks) - len(unread),
                                  jobs_read=total, matching=len(jobs), new_last_2_days=len(new), not_read=unread))
    readme(jobs, len(tasks), total)
    print((ROOT / "data/status.json").read_text())


def readme(jobs, pages, total):
    path = ROOT / "README.md"
    text = path.read_text()
    rows = ["| Company | Role | Place | Posted |", "|---|---|---|---|"]
    clean = lambda s: s.replace("|", "/")
    for j in jobs:
        if j["area"] != "Other city":
            rows.append(f"| {clean(j['company'])} | [{clean(j['title'])}]({j['url']}) | {j['area']} | {j['posted'] or 'not shown'} |")
    block = f"<!-- jobs -->\n{TODAY.isoformat()}: {pages} career pages, {total:,} jobs read, {len(rows) - 2} worth a look.\n\n" + "\n".join(rows) + "\n<!-- /jobs -->"
    path.write_text(re.sub(r"<!-- jobs -->.*<!-- /jobs -->", lambda _: block, text, flags=re.S))


if __name__ == "__main__":
    {"discover": discover, "scan": scan}[sys.argv[1]]()
