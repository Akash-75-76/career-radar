# career-radar

Companies often post a job on their own career page and nowhere else. This repo reads those pages every day and keeps a short list of early-career software and DevOps jobs in Pune, Bengaluru and remote, including US startups that hire anywhere.

**How it works**

1. A GitHub Actions job runs once a day. No server and no paid service.
2. `radar.py` reads each company's public job feed. It supports Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee, Breezy, Zoho Recruit, Keka, Darwinbox, Rippling, BambooHR, Workday, Eightfold, Oracle Recruiting, and the Amazon, Google, Atlassian and Uber sites.
3. It keeps internships and fresher roles in software, full stack, backend, frontend, cloud and DevOps, and drops senior, sales, testing and data roles.
4. Results go to `data/`: `new.json` (first seen in the last 2 days), `open.json` (everything open now) and `status.json` (what was read, and what could not be).

5. Twice a week it goes through a much longer list of companies again and adds every career page that has started hiring in India or remote worldwide.

**Add a company:** put the short name from its career page address in `companies/candidates.txt`. The next run works out which hiring system it uses.

**Run it yourself:** `python radar.py discover`, then `python radar.py scan`. Python 3.10 or newer, no packages to install.

**Company lists used:** the Greenhouse, Lever, Ashby, BambooHR and Workday lists from [job-board-aggregator](https://github.com/Feashliaa/job-board-aggregator) by Riley Dorrington ([CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)), and startups from [yc-oss/api](https://github.com/yc-oss/api). Both are read at run time, not copied here.

## Open now

<!-- jobs -->
<!-- /jobs -->
