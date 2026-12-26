"""Career Radar: reads company career pages every day and keeps only the
early-career software and DevOps jobs that are worth a look.

  python radar.py discover   find which hiring system each company in candidates.txt uses (a quarter of the list each day)
  python radar.py scan       read every known career page and write data/
"""
import concurrent.futures as cf
import datetime as dt
import html
import json
import os
import random
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).parent
TODAY = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)).date()
UA = "career-radar (+https://github.com/Akash-75-76/career-radar)"
# Requests per second for each service. A service that says "too many requests" is slowed down further by itself.
PACE = {"wd1.myworkdayjobs.com": 1, "wd3.myworkdayjobs.com": 1, "wd5.myworkdayjobs.com": 1, "myworkdayjobs.com": 1.5, "greenhouse.io": 9, "ashbyhq.com": 10, "lever.co": 12, "workable.com": 1, "rippling.com": 8, "smartrecruiters.com": 8,
        "bamboohr.com": 12, "keka.com": 8, "zohorecruit.in": 8, "zohorecruit.com": 8, "recruitee.com": 8, "breezy.hr": 8}
trouble = defaultdict(int)   # why pages could not be read, shown at the end of a run
slot_lock = threading.Lock()
next_slot = defaultdict(float)
last = threading.local()


def wait_turn(service):
    with slot_lock:
        now = time.monotonic()
        at = max(now, next_slot[service])
        next_slot[service] = at + 1 / PACE.get(service, 5)
    time.sleep(at - now)


FULL = dict(PACE)
eased = defaultdict(float)


def slow_down(service):
    """At most once every 8 seconds: pause, then go a little slower, never below a third of the normal pace."""
    with slot_lock:
        now = time.monotonic()
        if now - eased[service] > 8:
            eased[service] = now
            PACE[service] = max(PACE.get(service, 5) * 0.8, FULL.get(service, 5) / 3)
            next_slot[service] = max(next_slot[service], now + 5)


def speed_up(service):
    with slot_lock:
        PACE[service] = min(PACE.get(service, 5) * 1.004, FULL.get(service, 5))


def get(url, body=None, tries=2, raw=False, cookies=False):
    host = urllib.parse.urlsplit(url).netloc
    service = next((d for d in PACE if host.endswith(d)), host)
    headers = {"User-Agent": UA, "Accept": "text/html" if raw else "application/json"}
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    opener = urllib.request.build_opener(*([urllib.request.HTTPCookieProcessor()] if cookies else []))
    left = tries
    if service == "myworkdayjobs.com":           # every Workday server has its own limit
        service = host.split(".", 1)[1]
        PACE.setdefault(service, 1.5)
    busy = "myworkdayjobs" in service             # its big servers turn away most requests, however slowly they come
    for n in range(14 if busy else 7):
        wait_turn(service)
        last.code = None
        try:
            with opener.open(urllib.request.Request(url, data=data, headers=headers), timeout=25) as r:
                text = r.read().decode("utf-8", "replace")
            last.code = 200
            speed_up(service)
            return text if raw else json.loads(text)
        except urllib.error.HTTPError as e:
            last.code = e.code
            trouble[f"{service} {e.code}"] += 1
            if e.code == 429:                    # wait as long as the site asks, or a little longer each time
                if not busy:
                    slow_down(service)
                asked = e.headers.get("Retry-After") or ""
                time.sleep(min(int(asked) if asked.isdigit() else random.uniform(4, 9) if busy else 5 * (n + 1), 60))
                continue
            left -= 1
            if e.code < 500 or not left:
                return None
        except Exception as e:
            last.code = last.code or type(e).__name__
            trouble[f"{service} {type(e).__name__}"] += 1
            left -= 1
            if not left or last.code == 200:
                return None
    return None


def strip(text):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(html.unescape(text or ""))))


def job(title, place, url, date="", text="", intern=False, **more):
    """more: detail = address of the full job text, pay = pay as shown, need = years asked for"""
    return dict(title=(title or "").strip(), place=place or "", url=url or "", posted=(date or "")[:10],
                text=strip(text), intern=intern, **more)


# ---------- one reader per hiring system; each returns a list of jobs, or None if the page is missing ----------

def greenhouse(s):
    d = get(f"https://boards-api.greenhouse.io/v1/boards/{s}/jobs")
    if not d or "jobs" not in d:
        return None
    out = []
    for j in d["jobs"]:
        place = (j.get("location") or {}).get("name") or ""
        out.append(job(j["title"], place, j["absolute_url"], j.get("first_published") or j.get("updated_at"),
                       company=j.get("company_name"), detail=f"https://boards-api.greenhouse.io/v1/boards/{s}/jobs/{j['id']}"))
    return out


def lever(s):
    d = get(f"https://api.lever.co/v0/postings/{s}?mode=json")
    if not isinstance(d, list) or not d:         # companies in Europe use a second address
        d = get(f"https://api.eu.lever.co/v0/postings/{s}?mode=json", tries=1)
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
                       "intern" in (c.get("commitment") or "").lower(), pay=money(j.get("salaryRange"))))
    return out


def ashby(s):
    d = get(f"https://api.ashbyhq.com/posting-api/job-board/{s}?includeCompensation=true")
    if not d or not d.get("jobs"):
        return None
    out = []
    for j in d["jobs"]:
        places = [j.get("location")] + [x.get("location") for x in j.get("secondaryLocations") or []]
        places.append(((j.get("address") or {}).get("postalAddress") or {}).get("addressCountry"))
        if j.get("isRemote"):
            places.append("Remote")
        out.append(job(j["title"], "; ".join(p for p in places if p), j["jobUrl"], j.get("publishedAt"),
                       j.get("descriptionPlain"), j.get("employmentType") == "Intern",
                       pay=(j.get("compensation") or {}).get("compensationTierSummary") or ""))
    return out


def smartrecruiters(s):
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
                           "intern" in label.lower(), company=(j.get("company") or {}).get("name"),
                           detail=f"https://api.smartrecruiters.com/v1/companies/{s}/postings/{j['id']}"))
        offset += 100
        if offset >= d["totalFound"]:
            break
    return out


def workable(s):
    d = get(f"https://apply.workable.com/api/v1/widget/accounts/{s}?details=true")
    if not d or not d.get("jobs"):
        return None
    return [job(j["title"], ", ".join(filter(None, [j.get("city"), j.get("country")])) + ("; Remote" if j.get("telecommuting") else ""),
                j.get("url"), j.get("published_on"), j.get("description"), "intern" in (j.get("employment_type") or "").lower())
            for j in d["jobs"]]


def recruitee(s):
    d = get(f"https://{s}.recruitee.com/api/offers/")
    if not d or not d.get("offers"):
        return None
    return [job(j["title"], f"{j.get('location') or ''}, {j.get('country') or ''}" + ("; Remote" if j.get("remote") else ""),
                j.get("careers_url"), j.get("published_at"), (j.get("description") or "") + (j.get("requirements") or ""),
                "intern" in (j.get("employment_type_code") or "")) for j in d["offers"]]


def breezy(s):
    d = get(f"https://{s}.breezy.hr/json")
    if not isinstance(d, list) or not d:
        return None
    return [job(j.get("name"), (j.get("location") or {}).get("name", "") + " " + (((j.get("location") or {}).get("country") or {}).get("name") or ""),
                j.get("url"), j.get("published_date"), "", "intern" in str((j.get("type") or {}).get("name")).lower()) for j in d]


def zoho(s):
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


def keka(s):
    page = get(f"https://{s}.keka.com/careers/", raw=True, tries=1)
    m = page and re.search(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}", page)
    d = m and get(f"https://{s}.keka.com/careers/api/embedjobs/default/active/{m[0]}")
    if not isinstance(d, list) or not d:
        return None
    out = []
    for j in d:
        places = [", ".join(filter(None, [p.get("city") or p.get("name"), p.get("countryName")])) for p in j.get("jobLocations") or []]
        years = re.match(r"\s*(\d+)", j.get("experience") or "")
        r = j.get("salaryRange") or {}
        out.append(job(j["title"], "; ".join(places) or "India", f"https://{s}.keka.com/careers/jobdetails/{j['id']}", j.get("publishedOn"),
                       j.get("description"), pay=j.get("salaryRangeFormat") or "", need=int(years[1]) if years else None,
                       top=r.get("maximum") if r.get("currency") in (None, "INR") else None))
    return out


def rippling(s):
    d = get(f"https://api.rippling.com/platform/api/ats/v1/board/{s}/jobs")
    if not isinstance(d, list) or not d:
        return None
    return [job(j.get("name"), (j.get("workLocation") or {}).get("label") or "", j.get("url"), page=j.get("url")) for j in d]


def bamboohr(s):
    d = get(f"https://{s}.bamboohr.com/careers/list", tries=1)
    if not d or not d.get("result"):
        return None
    out = []
    for j in d["result"]:
        a, b = j.get("atsLocation") or {}, j.get("location") or {}
        place = ", ".join(filter(None, [a.get("city") or b.get("city"), a.get("state") or b.get("state"), a.get("country")]))
        out.append(job(j.get("jobOpeningName"), place + ("; Remote" if j.get("isRemote") else ""), f"https://{s}.bamboohr.com/careers/{j['id']}",
                       intern="intern" in (j.get("employmentStatusLabel") or "").lower(), detail=f"https://{s}.bamboohr.com/careers/{j['id']}/detail"))
    return out


READERS = dict(greenhouse=greenhouse, lever=lever, ashby=ashby, smartrecruiters=smartrecruiters, workable=workable, recruitee=recruitee,
               breezy=breezy, zoho=zoho, keka=keka, rippling=rippling, bamboohr=bamboohr)


def money(r):
    if not r or not r.get("max"):
        return ""
    return f"{r.get('currency', '')} {r.get('min', '')}-{r['max']} {r.get('interval', '')}".strip()


def india_filter(facets):
    """Workday lists its own search filters in every answer; find the one for India.
    Returns [filter, [values]], or [] when the places are listed and none is in India, or None when places are not listed."""
    places, listed, region = defaultdict(list), False, False
    todo = list(facets or [])
    while todo:
        f = todo.pop()
        name = f.get("facetParameter") or ""
        for v in f.get("values") or []:
            if v.get("facetParameter") or v.get("values"):       # filters inside filters
                todo.append(v)
                continue
            if not re.search(r"countr|location", name, re.I) or not v.get("id"):
                continue
            listed = True
            text = (v.get("descriptor") or "").strip()
            if re.fullmatch(r"india|ind|in - india|india, republic of", text, re.I):
                return [name, [v["id"]]]
            if re.search(r"asia|apac|global|worldwide", text, re.I):
                region = True
            if (INDIA.search(text) or CITY.search(text)) and not re.search(r"remote(?!.*ind)|indiana", text, re.I):
                places[name].append(v["id"])
    if places:
        return max(([n, v] for n, v in places.items()), key=lambda x: len(x[1]))
    return [] if listed and not region else None


FILTERS = {}       # career page -> its India filter, kept from day to day
NO_INDIA = {}      # career page -> the day it was seen without any job in India; looked at again a week later
CHECKED = {}       # jobs read in full on an earlier day and found unsuitable


def workday(c):
    base = f"https://{c['host']}/wday/cxs/{c['host'].split('.')[0]}/{c['site']}"
    key = f"{c['host'].split('.')[0]}|{c['site']}"
    seen, ok = {}, False

    def page(words="", offset=0, facet=None):
        nonlocal ok
        d = get(base + "/jobs", {"appliedFacets": {facet[0]: facet[1] if isinstance(facet[1], list) else [facet[1]]} if facet else {}, "limit": 20, "offset": offset, "searchText": words})
        if d is None:
            return None
        ok = True
        for p in d.get("jobPostings") or []:
            if p.get("externalPath") and p.get("title"):
                seen[p["externalPath"]] = p
        return d

    if NO_INDIA.get(key, "") > (TODAY - dt.timedelta(days=5 + zlib.crc32(key.encode()) % 4)).isoformat():
        return []
    facet = FILTERS.get(key)
    first = page(facet=facet)
    if first is None and facet:                  # the filter has changed
        FILTERS.pop(key, None)
        facet, first = None, page()
    if first is None:
        return None
    if not facet:
        facet = india_filter(first.get("facets"))
        if facet == []:
            NO_INDIA[key] = TODAY.isoformat()
            return []
        if facet:
            if facet[0].lower().find("countr") >= 0:      # lists of cities change, so only a country is kept for tomorrow
                FILTERS[key] = facet
            seen.clear()
            first = page(facet=facet)
            if first is None:
                return None
    if facet:                                    # newest first, until the posts are a month old
        rows, total = first.get("jobPostings") or [], first.get("total") or 0
        for offset in (20, 40, 60):
            if len(rows) < 20 or total <= offset or "30+" in (rows[-1].get("postedOn") or ""):
                break
            rows = (page(offset=offset, facet=facet) or {}).get("jobPostings") or []
        if total > len(seen) and "30+" not in (rows[-1].get("postedOn") or "" if rows else ""):      # a long list: ask for the early-career jobs and Pune by name as well
            for words in ("intern", "graduate", "2027", "software engineer Pune", "software engineer", "full stack", "frontend", "backend"):
                page(words, facet=facet)
    else:
        for words in ("Pune", "intern india", "software engineer india"):
            page(words)
    out = []
    for path, p in seen.items():
        place = (p.get("locationsText") or "") + " " + path.split("/")[2].replace("-", " ") if path.count("/") > 2 else p.get("locationsText") or ""
        item = job(p["title"], place + (", India" if facet else ""), f"https://{c['host']}/{c['site']}{path}")
        old_post = "30+" in (p.get("postedOn") or "")
        if old_post and title_level(item) == "open level":
            continue                             # an ordinary job that has been up for over a month
        if (title_level(item) and ROLE.search(item["title"]) and not NOT_ROLE.search(PURE_AI.sub("", item["title"]) if SOFTWARE.search(item["title"]) else item["title"])
                and (INDIA.search(item["place"]) or "ocations" in place) and not checked(item["url"])):
            info = (get(base + path) or {}).get("jobPostingInfo") or {}
            if info:
                places = [info.get("location") or ""] + (info.get("additionalLocations") or [])
                places.append(((info.get("country") or {}).get("descriptor")) or "")
                item = job(p["title"], "; ".join(x for x in places if x), item["url"], info.get("startDate"), info.get("jobDescription"))
        out.append(item)
    return out


def eightfold(c):
    out, ok = {}, False
    for words, city in (("software engineer", "Pune, India"), ("software engineer", "India"), ("full stack developer", "India"), ("frontend developer", "India"), ("backend developer", "India"), ("intern", "India"), ("graduate", "India")):
        q = urllib.parse.urlencode(dict(domain=c["domain"], query=words, location=city, start=0, num=50, sort_by="timestamp"))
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
                               j.get("job_description"), page=url)      # some lists come without the job text, then the job's own page is read
    return list(out.values()) if ok else None


def oracle(c):
    out, ok = {}, False
    for words in ("intern", "software engineer", "graduate", "software engineer Pune", "associate software engineer", "developer Pune", "full stack", "frontend", "backend", "2027"):
        finder = f"findReqs;siteNumber={c['site']},keyword={urllib.parse.quote(words)},location=India,limit=50,sortBy=POSTING_DATES_DESC"
        d = get(f"https://{c['host']}/hcmRestApi/resources/latest/recruitingCEJobRequisitions?onlyData=true&expand=requisitionList.secondaryLocations&finder={finder}", cookies=True)
        if not d or not d.get("items"):
            continue
        ok = True
        for j in d["items"][0].get("requisitionList") or []:
            places = [j.get("PrimaryLocation") or ""] + [x.get("Name") or "" for x in j.get("secondaryLocations") or []]
            out[j["Id"]] = job(j.get("Title"), "; ".join(places),
                               f"https://{c['host']}/hcmUI/CandidateExperience/en/sites/{c['site']}/job/{j['Id']}",
                               j.get("PostedDate"), "", detail=f"https://{c['host']}/hcmRestApi/resources/latest/recruitingCEJobRequisitionDetails?expand=all&onlyData=true"
                               f"&finder=ById;Id=%22{j['Id']}%22,siteNumber={c['site']}")
    return list(out.values()) if ok else None


def field(block, *names):
    for n in names:
        m = re.search(r'class="[^"]*\b' + n + r'\b[^"]*"[^>]*>(.*?)</(?:span|div|td|h2|h3|p|li)>', block, re.S | re.I)
        if m and strip(m[1]).strip():
            return strip(m[1]).strip()
    return ""


def any_date(text, day_first=False):
    for form in (*(("%d/%m/%Y", "%d/%m/%y") if day_first else ()), "%b %d, %Y", "%B %d, %Y", "%d %b %Y", "%d %B %Y", "%d-%b-%Y", "%m/%d/%Y", "%m/%d/%y"):
        try:
            return dt.datetime.strptime(text.strip(), form).date().isoformat()
        except ValueError:
            pass
    return text[:10] if re.match(r"20\d\d-\d\d-\d\d", text) else ""


SEARCHES = (("", "Pune"), ("intern", "India"), ("graduate", "India"), ("software engineer", "India"), ("full stack", "India"), ("frontend", "India"), ("backend", "India"))


def successfactors(c):
    """SAP career sites: a plain search page."""
    out, ok = {}, False
    for words, city in SEARCHES:
        for start in (0, 25):
            q = urllib.parse.urlencode(dict(q=words, locationsearch=city, sortColumn="referencedate", sortDirection="desc", startrow=start))
            page = get(f"https://{c['host']}/search/?{q}", raw=True)
            if not page or not re.search(r"jobTitle-link|jobs2web|rmkcdn", page, re.I):
                break
            ok = True
            links = list(re.finditer(r'<a\b(?=[^>]*jobTitle-link)[^>]*href="([^"]+)"[^>]*>(.*?)</a>', page, re.S))
            for n, m in enumerate(links):
                block = page[m.end():links[n + 1].start() if n + 1 < len(links) else m.end() + 3000]
                url = urllib.parse.urljoin(f"https://{c['host']}/", html.unescape(m[1]))
                place = field(block, "jobLocation", "location") or city
                if city == "Pune" and "pune" not in place.lower() and "pune" in url.lower():
                    place += ", Pune"
                out.setdefault(url, job(strip(m[2]), place + ", India", url, any_date(field(block, "jobDate", "date")), page=url))
            if len(links) < 25:
                break
    if out:
        return list(out.values())
    for words, city in SEARCHES:                # newer SAP sites load the list separately
        d = get(f"https://{c['host']}/services/recruiting/v1/jobs", dict(locale=c.get("locale", "en_US"), pageNumber=0, sortBy="date", keywords=words, location=city,
                facetFilters={}, brand="", skills=[], categoryId=0, alertId="", rcmCandidateId=""))
        if not isinstance(d, dict) or "jobSearchResult" not in d:
            continue
        ok = True
        for x in d["jobSearchResult"] or []:
            j = x.get("response") or x
            place = j.get("jobLocationShort") or j.get("sfstd_jobLocation_obj") or city
            place = "; ".join(strip(str(p)) for p in place) if isinstance(place, list) else strip(str(place))
            url = f"https://{c['host']}/job/{j.get('urlTitle') or j.get('unifiedUrlTitle') or 'job'}/{j.get('id')}-{c.get('locale', 'en_US')}"
            out.setdefault(url, job(j.get("unifiedStandardTitle"), f"{place}, India", url, any_date(str(j.get("unifiedStandardStart") or ""), c.get("locale") == "en_GB"), page=url))
    return list(out.values()) if ok else None


def radancy(c):
    out, ok = {}, False
    for words in ("Pune", "software engineer Pune", "intern India", "graduate India", "software engineer India", "full stack developer India", "frontend developer India", "backend developer India"):
        page = get(f"https://{c['host']}/search-jobs/{urllib.parse.quote(words)}", raw=True)
        if not page or "search-results" not in page:
            continue
        ok = True
        links = list(re.finditer(r'<a\b[^>]*href="((?:/[a-z-]{2,5})?/job/([^/"]+)/([^/"]+)/\d+/\d+)"[^>]*>(.*?)</a>', page, re.S))
        for n, m in enumerate(links):
            block = m[4] + page[m.end():min(links[n + 1].start() if n + 1 < len(links) else m.end() + 600, m.end() + 600)]
            head = re.search(r"<h[23][^>]*>(.*?)</h[23]>", m[4], re.S)
            url = f"https://{c['host']}{m[1]}"
            place = field(block, "job-location", "location") or m[2].replace("-", " ")
            out.setdefault(url, job(strip(head[1] if head else m[4]) or m[3].replace("-", " ").title(), place, url,
                                    any_date(field(block, "job-date-posted", "job-date", "date")), page=url))
    return list(out.values()) if ok else None


def phenom(c):
    out, ok = {}, False
    for words in ("Pune", "software engineer Pune", "intern India", "graduate engineer India", "software engineer India", "full stack developer India", "frontend developer India", "backend developer India"):
        for start in (0, 10):
            page = get(f"https://{c['host']}/{c['path']}/search-results?keywords={urllib.parse.quote(words)}&from={start}&s=1", raw=True)
            at = page.find("phApp.ddo = ") if page else -1
            if at < 0:
                break
            try:
                data = json.JSONDecoder().raw_decode(page, at + 12)[0]
            except ValueError:
                break
            rows = ((data.get("eagerLoadRefineSearch") or {}).get("data") or {}).get("jobs")
            if rows is None:
                break
            ok = True
            for j in rows:
                places = j.get("multi_location") or [j.get("cityStateCountry") or j.get("location") or j.get("city") or ""]
                url = f"https://{c['host']}/{c['path']}/job/{j.get('jobSeqNo') or j.get('jobId')}/"
                out.setdefault(url, job(j.get("title"), "; ".join(map(str, places)) + f"; {j.get('country') or ''}", url, j.get("postedDate"), page=url))
            if len(rows) < 10:
                break
    return list(out.values()) if ok else None


def jibe(c):
    out, ok = {}, False
    for q in (dict(location="Pune, India"), dict(keywords="intern", location="India"), dict(keywords="software engineer", location="India")):
        d = get(f"https://{c['host']}/api/jobs?" + urllib.parse.urlencode(dict(q, page=1, limit=100, sortBy="posted_date", descending="true")))
        if not isinstance(d, dict) or "jobs" not in d:
            continue
        ok = True
        for x in d["jobs"]:
            j = x.get("data") or x
            place = j.get("full_location") or ", ".join(filter(None, [j.get("city"), j.get("country")]))
            url = f"https://{c['host']}/jobs/{j.get('slug') or j.get('req_id')}"
            out.setdefault(url, job(j.get("title"), place, url, j.get("posted_date"), j.get("description")))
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


def google(c):
    out = {}
    for city in ("Pune", "Bengaluru", "Hyderabad", "Mumbai", "Gurugram"):
        for level in ("INTERN_AND_APPRENTICE", "EARLY"):
            page = get("https://www.google.com/about/careers/applications/jobs/results?" + urllib.parse.urlencode(
                dict(location=f"{city}, India", target_level=level, q="software", sort_by="date")), raw=True)
            for num, slug in re.findall(r"jobs/results/(\d{12,})-([a-z0-9-]+)", page or ""):
                j = out.setdefault(num, job(slug.replace("-", " ").title(), "", f"https://www.google.com/about/careers/applications/jobs/results/{num}-{slug}",
                                            text="new grad" if level == "EARLY" else ""))
                if city not in j["place"]:
                    j["place"] += f"{city}, India; "
    return list(out.values()) or None


def atlassian(c):
    d = get("https://www.atlassian.com/endpoint/careers/listings")
    if not isinstance(d, list):
        return None
    return [job(j.get("title"), "; ".join(j.get("locations") or []), (j.get("portalJobPost") or {}).get("portalUrl") or j.get("applyUrl"),
                (j.get("portalJobPost") or {}).get("updatedDate"), j.get("overview"), j.get("type") == "Intern") for j in d]


BIG = dict(workday=workday, eightfold=eightfold, oracle=oracle, successfactors=successfactors, radancy=radancy, phenom=phenom, jibe=jibe, amazon=amazon, google=google, atlassian=atlassian)

# ---------- what is worth a look ----------

INDIA = re.compile(r"\bindia\b|bengaluru|bangalore|\bpune\b|hinjewadi|hinjawadi|kharadi|magarpatta|pimpri|mumbai|chennai|hyderabad|delhi|gurgaon|gurugram|noida|kolkata|ahmedabad|kochi|jaipur|\bIND\b", re.I)
PUNE = re.compile(r"\bpune\b|hinjewadi|hinjawadi|kharadi|magarpatta|viman ?nagar|yerwada|pimpri|chinchwad|\bbaner\b|\bbalewadi\b", re.I)
BLR = re.compile(r"bengaluru|bangalore", re.I)
REMOTE = re.compile(r"remote|work from home|anywhere", re.I)
CITY = re.compile(r"mumbai|chennai|hyderabad|delhi|gurgaon|gurugram|noida|kolkata|ahmedabad|kochi|jaipur|coimbatore|indore|trivandrum|thiruvananthapuram|chandigarh|mohali|nagpur|vadodara", re.I)

INTERN = re.compile(r"\bintern(ship|s)?\b|\bco-?op\b|\bapprentice", re.I)
ENTRY = re.compile(r"\b2027\b|off[- ]?campus|\bassoc\b[. ]+(software|developer|engineer|devops|cloud|full|back|front)|\bfresher|new ?grad|\bgrads?\b|graduate|university|campus|early career|entry[ -]level|junior|\bjr\b|\btrainee|"
                   r"\bsde[ -]*(1|i)\b|(engineer|engr|developer|programmer)[ ,-]*(1|i)\b|associate[ ,-]+(software|developer|engineer|devops|cloud|full|back|front|sde|member of technical)|"
                   r"software (engineer|developer)[ ,-]*associate|member of technical staff[ ,-]*(1|i)\b", re.I)
SENIOR = re.compile(r"senior|\bsr\b|\blead\b|principal|\bstaff\b|manager|director|architect|head of|\bvp\b|(engineer|engr|developer|sde)[ ,-]*(2|3|4|ii|iii|iv)\b|experienced|specialist|\bL[2-9]\b", re.I)
PLAIN = re.compile(r"^(software (development )?(engineer|engr)|software developer|sde|backend (engineer|developer)|back[- ]end engineer|frontend (engineer|developer)|front[- ]end engineer|"
                   r"full[- ]?stack (engineer|developer)|devops engineer|cloud engineer|web developer|member of technical staff)\b", re.I)
WIDE = re.compile(r"\b(software|full[- ]?stack|back[- ]?end|front[- ]?end|web|java|python|react(js)?|node(\.?js)?|javascript|typescript|mern|application|product|platform|cloud|devops)\b[\w ./&()-]{0,25}\b(engineer|engr|developer|programmer)\b", re.I)
ROLE = re.compile(r"software|developer|\bsde\b|\bswe\b|full[ -]?stack|back[ -]?end|front[ -]?end|\bweb\b|devops|cloud|site reliability|\bsre\b|platform engineer|"
                  r"infrastructure|programmer|engineering intern|intern[ ,-]*engineering|member of technical|\bmern\b|react|node|technology (intern|graduate|analyst)|tech(nical)? intern|"
                  r"^(engineer|engineering|it|technology)?[ -]*(intern(ship)?|graduate|trainee)( program(me)?)?( 2027)?$|product engineer|^intern \(bachelor|engineer(ing)? (intern|trainee|graduate)|intern[ ,(-]+(engineer|r&d)", re.I)
NOT_ROLE = re.compile(r"data (scien|analy|engineer|entry|annot)|machine learning|\bml\b|\bai\b|artificial|deep learning|research|scientist|analyst(?!.*(software|developer))|sales|marketing|account|"
                      r"finance|\bhr\b|human resource|recruit|talent|legal|customer|support|success|design(er)? intern|graphic|\bux\b|\bui/ux\b|content|copywrit|operations intern|supply|"
                      r"\bqa\b|quality|\btest(er|ing)?\b|sdet|hardware|mechanical|electrical|electronic|civil|silicon|asic|rtl|vlsi|\bsoc\b|physical design|verification|validation|firmware|embedded|"
                      r"\bphd\b|trader|trading|quant|product manage|program manage|project manage|business|solutions? (engineer|consult)|pre-?sales|android|\bios\b|salesforce|medical|sourcing|compliance|computer vision|ic design|\bsap\b|mainframe|manufactur|audit|\btax\b", re.I)
FRESH = re.compile(r"\b0 ?(-|–|to) ?[1-3] ?(\+ )?y|fresher|202[67] (batch|grad|pass)|(class|batch) of 2027|graduating in 2027|final[- ]year|recent graduate|new grad|no (prior )?experience", re.I)
YEARS = re.compile(r"(\d{1,2})(?:\.\d)? *(?:\+|plus|(?:-|–|—|to|and) *\d{1,2} *\+?)? *(?:\(?plus\)? *)?(?:years?|yrs?)", re.I)
ANYWHERE = re.compile(r"worldwide|world[- ]wide|anywhere|global|apac|asia", re.I)
JUST_REMOTE = re.compile(r"^(fully|100%|remote|hybrid|flexible|distributed|home based|or|first|work|from|home|[\W\d_])+$", re.I)
OTHER_COUNTRY = re.compile(r"authori[sz]ed to work in (the )?(u\.?s|united states|uk|united kingdom|canada|eu\b)|(u\.?s\.?|canadian) (citizen|person|work authori)|security clearance|"
                           r"(based|located|reside|residing|live) in (the )?(u\.?s\b|united states|uk\b|united kingdom|canada|europe|eu\b|san francisco|new york|bay area)|\b(us|usa|uk|canada|emea)[- ]only|"
                           r"401\(?k|e-verify|within the (us|united states)", re.I)
OLD = re.compile(r"\b(2024|2025|2026) (?:batch|grad|pass|summer)|summer (2024|2025|2026)|(fall|winter|spring) (2024|2025|2026)\b|(class|batch) of (2024|2025|2026)", re.I)


PURE_AI = re.compile(r"\b(ai|ml|artificial|machine learning)\b", re.I)
SOFTWARE = re.compile(r"software|full[ -]?stack|back[ -]?end|front[ -]?end|\bweb\b", re.I)


def title_level(j):
    t = j["title"]
    if SENIOR.search(t) and not INTERN.search(t):
        return None
    if INTERN.search(t) or j["intern"]:
        return "internship"
    if ENTRY.search(t):
        return "fresher"
    if PLAIN.search(t) or WIDE.search(t):        # WIDE: "Full Stack Software Engineer", "Java Developer", "Product Engineer"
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
    if ANYWHERE.search(place) or (REMOTE.search(place) and JUST_REMOTE.match(place)):
        return "Remote worldwide"
    return None


def maybe(j):
    """A quick look at title and place only."""
    t = j["title"]
    if SOFTWARE.search(t):                       # software work with a little AI in it is fine
        t = PURE_AI.sub("", t)
    return bool(title_level(j) and area(j["place"]) and ROLE.search(t) and not NOT_ROLE.search(t)
                and not (OLD.search(t) and "2027" not in t))


RULES = "4"        # change this after changing the filters, so that every job is read again


def mark(url):
    return format(zlib.crc32((RULES + url).encode()), "x")


def checked(url):
    return mark(url) in CHECKED


def judge(j):
    if not maybe(j) or checked(j["url"]):
        return None
    r = judge_fully(j)
    if r is None and j["text"]:
        CHECKED[mark(j["url"])] = TODAY.isoformat()
    return r


def judge_fully(j):
    if j["posted"] and j["posted"] < (TODAY - dt.timedelta(days=180)).isoformat():
        return None                              # still on the page, but forgotten
    if j.get("detail") and not j["text"]:
        d = get(j["detail"]) or {}
        parts = [d.get("content")] + [x.get("text") for x in ((d.get("jobAd") or {}).get("sections") or {}).values() if isinstance(x, dict)]
        parts.append(((d.get("result") or {}).get("jobOpening") or {}).get("description"))
        parts += [v for x in d.get("items") or [] for k, v in x.items() if k.startswith("External") and k.endswith("Str")]
        j["text"] = strip(" ".join(p for p in parts if p))
    if j.get("page") and not j["text"]:         # the full job is an ordinary web page
        page = get(j["page"], raw=True) or ""
        about = ""
        for block in re.findall(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", page, re.S | re.I):
            try:
                info = json.loads(block, strict=False)
            except ValueError:
                continue
            for x in info if isinstance(info, list) else [info]:
                if isinstance(x, dict) and x.get("@type") == "JobPosting":
                    about = f"{x.get('description') or ''} {x.get('qualifications') or ''} {x.get('experienceRequirements') or ''}"
                    j["posted"] = j["posted"] or str(x.get("datePosted") or "")[:10]
        body = re.sub(r"<(script|style|nav|footer|header)\b.*?</\1>", " ", page, flags=re.S | re.I)
        j["text"] = strip(about + " " + body)[:20000]
    level, where, text = title_level(j), area(j["place"]), j["text"]
    years = [int(y) for y in YEARS.findall(text) if int(y) < 20]
    need = j.get("need") if j.get("need") is not None else min(years) if years else None
    fresh = bool(FRESH.search(text))
    if level == "fresher" and need is not None and need >= 2 and not fresh and "2027" not in j["title"]:
        return None
    if level == "open level" and not (fresh or need == 0):
        # an ordinary title: keep it when it asks for 1 year at most, or does not name any number
        if where == "Remote worldwide" or (need is not None and need > 1):
            return None
        if where != "Pune" and j["posted"] and j["posted"] < (TODAY - dt.timedelta(days=30)).isoformat():
            return None                          # outside Pune only the newer ones
        if need is None and not PLAIN.search(j["title"]) and where != "Pune":
            return None                          # a wider title needs a clear sign that early-career people can apply
    if where == "Remote worldwide" and OTHER_COUNTRY.search(text):
        return None
    top = j.get("top")
    if top and top > 1000:                       # his floor: 25,000 a month for internships, 10 lakh a year for jobs
        yearly = top * 12 if top < 200000 else top
        if yearly < (300000 if level == "internship" else 1000000):
            return None
    return dict(title=j["title"], level=level, area=where, place=j["place"][:120], posted=j["posted"], pay=j.get("pay") or "",
                years=need, mentions_2027="2027" in j["title"] + text, url=j["url"])


# ---------- commands ----------

def load(name, default):
    p = ROOT / name
    return json.loads(p.read_text()) if p.exists() else default


def save(name, value):
    (ROOT / name).parent.mkdir(exist_ok=True)
    (ROOT / name).write_text(json.dumps(value, indent=1, ensure_ascii=False) + "\n")


def candidates():
    out = []
    for line in (ROOT / "companies/candidates.txt").read_text().splitlines():
        line = line.split("#")[0].strip()
        out += line.split()
    return list(dict.fromkeys(out))


LISTS = "https://raw.githubusercontent.com/Feashliaa/job-board-aggregator/main/data/{}_companies.json"
STARTUPS = "https://raw.githubusercontent.com/yc-oss/api/main/companies/all.json"


def discover():
    """Try every company name we have, and keep the career pages that have jobs he could take."""
    todo = {(system, slug) for slug in candidates() for system in READERS if system not in ("bamboohr", "workable")}
    for system in ("greenhouse", "lever", "ashby", "bamboohr"):
        todo |= {(system, slug) for slug in get(LISTS.format(system)) or []}
    for c in get(STARTUPS) or []:
        if c.get("isHiring") or (c.get("status") == "Active" and "India" in (c.get("all_locations") or "")):
            for slug in {c["slug"], re.sub(r"[^a-z0-9]", "", c["name"].lower())}:
                todo |= {(system, slug) for system in ("ashby", "greenhouse", "lever", "rippling")}
    for row in get(LISTS.format("workday")) or []:
        todo.add(("workday", row))
    for c in load("companies/big.json", []):
        if c["system"] == "workday":
            todo.add(("workday", "|".join([*c["host"].split(".")[:2], c["site"]])))
    parts = int(os.environ.get("PARTS", 1))       # with 4 parts, a quarter of the list is tried each day
    turn = TODAY.toordinal() % parts
    todo = [t for t in todo if zlib.crc32("|".join(t).encode()) % parts == turn]
    random.shuffle(todo)
    stop_at = time.monotonic() + 60 * float(os.environ.get("MINUTES", 25))
    skipped = []

    def probe(a):
        system, slug = a
        if time.monotonic() > stop_at:
            skipped.append(a)
            return None
        try:
            if system == "workday":
                tenant, shard, site = slug.split("|")
                d = get(f"https://{tenant}.{shard}.myworkdayjobs.com/wday/cxs/{tenant}/{site}/jobs",
                        {"appliedFacets": {}, "limit": 20, "offset": 0, "searchText": "India"}, tries=1) or {}
                n = sum(bool(INDIA.search(f"{p.get('locationsText')} {(p.get('externalPath') or '').replace('-', ' ')}")) for p in d.get("jobPostings") or [])
                return dict(system=system, slug=slug, jobs=n) if n else None
            jobs = READERS[system](slug) or []
            n = sum(bool(INDIA.search(j["place"])) or maybe(j) for j in jobs)
            return dict(system=system, slug=slug, jobs=n) if n else None
        except Exception as e:
            print("error", system, slug, repr(e)[:120])
            return None

    known = {(c["system"], c["slug"].lower()): c for c in load("companies/found.json", [])}
    with cf.ThreadPoolExecutor(80) as ex:
        for r in ex.map(probe, todo):
            if r:
                known[(r["system"], r["slug"].lower())] = r
    rows = sorted(known.values(), key=lambda c: (c["system"], c["slug"].lower()))
    save("companies/found.json", rows)
    count = defaultdict(int)
    for r in rows:
        count[r["system"]] += 1
    print("trouble:", sorted(trouble.items(), key=lambda x: -x[1])[:60])
    print(f"out of time for {len(skipped):,}")
    print(f"tried {len(todo) - len(skipped):,} addresses, {len(rows)} career pages with jobs in India or remote worldwide", dict(count))


def scan():
    small = load("companies/found.json", [])
    big = load("companies/big.json", [])
    named = {"|".join([*c["host"].split(".")[:2], c["site"]]).lower() for c in big if c["system"] == "workday"}
    tasks = [(c["name"], c["system"], lambda c=c: BIG[c["system"]](c)) for c in big]
    server = {id(t): c["host"].split(".")[1] for t, c in zip(tasks, big) if c["system"] == "workday"}
    for c in small:
        if c["system"] != "workday":
            tasks.append((c["slug"], c["system"], lambda c=c: READERS[c["system"]](c["slug"])))
        elif c["slug"].lower() not in named:
            tenant, shard, site = c["slug"].split("|")
            tasks.append((tenant, "workday", lambda t=tenant, w=shard, x=site: workday(dict(host=f"{t}.{w}.myworkdayjobs.com", site=x))))
            server[id(tasks[-1])] = shard
    memory = load("companies/memory.json", {})
    FILTERS.update(memory.get("india_filters", {}))
    NO_INDIA.update(memory.get("no_india", {}))
    CHECKED.update({k: v for k, v in memory.get("checked", {}).items() if v >= (TODAY - dt.timedelta(days=45)).isoformat()})
    old = {j["url"]: j for j in load("data/open.json", [])}
    first_run = not old
    begun = time.monotonic()
    found, unread, total = {}, [], 0

    stop_at = time.monotonic() + 60 * float(os.environ.get("MINUTES", 200))

    def run(t):
        if time.monotonic() > stop_at:
            return t, "out of time"
        try:
            jobs = t[2]()
            why = getattr(last, "code", None)
            return t, why if jobs is None else [(j, judge(j)) for j in jobs]
        except Exception as e:
            print("error", t[0], t[1], repr(e))
            return t, repr(e)[:60]

    random.shuffle(tasks)
    in_pune = {j["page"] for j in old.values() if j["area"] == "Pune"} | set(memory.get("pune_pages", []))
    tasks.sort(key=lambda t: f"{t[0]} ({t[1]})" not in in_pune)      # companies with a Pune office are read first
    pune_pages = set(memory.get("pune_pages", []))

    def read_all(tasks):
        """Every hiring system has its own queue, so a slow one does not hold up the others."""
        queues = defaultdict(list)
        for t in tasks:
            queues[t[1], server.get(id(t))].append(t)
        pools = []
        try:
            for (system, _), items in queues.items():
                pool = cf.ThreadPoolExecutor(6 if system == "workday" else 12)
                pools.append((pool, [pool.submit(run, t) for t in items]))
            return [f.result() for _, futures in pools for f in futures]
        finally:
            for pool, _ in pools:
                pool.shutdown()

    results = read_all(tasks)
    again = [t for t, jobs in results if not isinstance(jobs, list) and jobs not in (403, 404, 422)]
    print("second try for", len(again))
    results = [r for r in results if r[0] not in again] + read_all(again)
    for (name, system, _), jobs in results:
        if not isinstance(jobs, list):
            unread.append(f"{name} ({system}, {jobs})")
            # keep what we knew for a page that could not be read today
            found.update({u: j for u, j in old.items() if j["page"] == f"{name} ({system})"})
            continue
        total += len(jobs)
        if any(PUNE.search(j["place"]) for j, _ in jobs):
            pune_pages.add(f"{name} ({system})")
        for j, r in jobs:
            if r:
                seen = old.get(r["url"], {}).get("first_seen") or TODAY.isoformat()
                found[r["url"]] = dict(company=j.get("company") or name, page=f"{name} ({system})", **r, first_seen=seen)

    seen_jobs = {}
    for u, j in sorted(found.items(), key=lambda x: x[1]["first_seen"]):
        seen_jobs.setdefault((re.sub(r"[^a-z]", "", j["company"].lower())[:8], j["title"].lower(), j["place"]), (u, j))
    found = dict(seen_jobs.values())
    order = {"Pune": 0, "Remote": 1, "Remote worldwide": 2, "India": 3, "Bengaluru": 4, "Other city": 5}
    jobs = sorted(found.values(), key=lambda j: (order[j["area"]], not j["mentions_2027"], j["level"], j["company"].lower(), j["title"]))
    cut = (TODAY - dt.timedelta(days=2)).isoformat()
    new = [j for j in jobs if j["first_seen"] >= cut and (not first_run or not j["posted"] or j["posted"] >= (TODAY - dt.timedelta(days=30)).isoformat())]
    print("trouble:", sorted(trouble.items(), key=lambda x: -x[1])[:40])
    save("data/open.json", jobs)
    save("data/new.json", new)
    save("data/status.json", dict(date=TODAY.isoformat(), career_pages=len(tasks), read=len(tasks) - len(unread),
                                  jobs_read=total, matching=len(jobs), new_last_2_days=len(new), pune_matching=sum(j["area"] == "Pune" for j in jobs),
                                  companies_with_pune_jobs=len(pune_pages), minutes=round((time.monotonic() - begun) / 60, 1), not_read=unread))
    save("companies/memory.json", dict(india_filters=dict(sorted(FILTERS.items())), no_india=dict(sorted(NO_INDIA.items())), pune_pages=sorted(pune_pages), checked=dict(sorted(CHECKED.items()))))
    readme(jobs, len(tasks), total)
    print({k: v for k, v in load("data/status.json", {}).items() if k != "not_read"})


def readme(jobs, pages, total):
    path = ROOT / "README.md"
    text = path.read_text()
    rows = ["| Company | Role | Place | Posted | 2027 batch |", "|---|---|---|---|---|"]
    clean = lambda s: s.replace("|", "/")
    for j in jobs:
        area = j["place"].split(";")[0].split(",")[0] if j["area"] == "Other city" else j["area"]
        rows.append(f"| {clean(j['company'])} | [{clean(j['title'])}]({j['url']}) | {clean(area)} | {j['posted'] or 'not shown'} | {'named' if j['mentions_2027'] else ''} |")
    block = f"<!-- jobs -->\n{TODAY.isoformat()}: {pages} career pages, {total:,} jobs read, {len(rows) - 2} worth a look.\n\n" + "\n".join(rows) + "\n<!-- /jobs -->"
    path.write_text(re.sub(r"<!-- jobs -->.*<!-- /jobs -->", lambda _: block, text, flags=re.S))


if __name__ == "__main__":
    {"discover": discover, "scan": scan}[sys.argv[1]]()
