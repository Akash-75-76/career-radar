# career-radar

Companies often post a job on their own career page and nowhere else. This repo reads those pages every day and keeps a short list of early-career software and DevOps jobs in Pune, Bengaluru and remote, including US startups that hire anywhere.

**How it works**

1. A GitHub Actions job runs once a day. No server and no paid service.
2. `radar.py` reads each company's public job feed. It supports Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee, Breezy, Zoho Recruit, Keka, Darwinbox, Rippling, BambooHR, Workday, Eightfold, Oracle Recruiting, and the Amazon, Google and Atlassian sites.
3. It keeps internships and fresher roles in software, full stack, backend, frontend, cloud and DevOps, and drops senior, sales, testing and data roles.
4. Results go to `data/`: `new.json` (first seen in the last 2 days), `open.json` (everything open now) and `status.json` (what was read, and what could not be).

5. Each day it also goes through a quarter of a much longer list (over 60,000 addresses) and adds every career page that has started hiring in India or remote worldwide.

**Add a company:** put the short name from its career page address in `companies/candidates.txt`. The next run works out which hiring system it uses.

**Run it yourself:** `python radar.py discover`, then `python radar.py scan`. Python 3.10 or newer, no packages to install.

**Company lists used:** the Greenhouse, Lever, Ashby, BambooHR and Workday lists from [job-board-aggregator](https://github.com/Feashliaa/job-board-aggregator) by Riley Dorrington ([CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)), and startups from [yc-oss/api](https://github.com/yc-oss/api). Both are read at run time, not copied here.

## Open now

<!-- jobs -->
2026-12-24: 1611 career pages, 98,830 jobs read, 27 worth a look.

| Company | Role | Place | Posted |
|---|---|---|---|
| Kaseya Careers | [Software Engineer I](https://www.kaseya.com/careers/jobs/id/6144274004/?gh_jid=6144274004) | Pune | 2026-08-14 |
| synechron | [Jr. Java Full Stack Developer](https://synechron.wd1.myworkdayjobs.com/synechroncareers/job/Pune---Kharadi-EON-II/Jr-Java-Full-Stack-Developer_JR1046598-1) | Pune | not shown |
| TraceLink, Inc | [Cloud Engineer I](https://www.tracelink.com/about/culture-and-careers/jobs?gh_jid=5286608007) | Pune | 2026-12-11 |
| Red Hat | [Apprentice - Associate Software Engineer](https://redhat.wd5.myworkdayjobs.com/Jobs/job/Pune---Tower-6/Apprentice---Associate-Software-Engineer_R-061139) | Pune | 2026-12-15 |
| secfix | [Backend Engineer – GTM Engineering (Fresh grad, India)](https://jobs.ashbyhq.com/secfix/583140f4-b26c-47b4-a9be-c7a88dc3c0f5) | Remote | 2026-11-06 |
| weekdayworks | [Software Engineer Intern](https://jobs.lever.co/weekdayworks/a86efff4-1c2e-43fc-8ecb-dc8f873db2f1) | Remote | 2026-08-19 |
| Canonical | [Graduate Software Engineer, Open Source and Linux, Canonical Ubuntu](https://job-boards.greenhouse.io/canonical/jobs/8456286) | Remote worldwide | 2026-12-18 |
| OpenSesame | [Software Engineering Internship - Summer 2027](https://boards.greenhouse.io/opensesame/jobs/8418272?gh_jid=8418272) | Remote worldwide | 2026-11-25 |
| Canonical | [Software Engineer - Secure Container Images](https://job-boards.greenhouse.io/canonical/jobs/8130859) | Remote worldwide | 2026-08-14 |
| brandstory | [Junior Associate - Web Developer](https://brandstory.keka.com/careers/jobdetails/88871) | India | 2026-09-17 |
| truemeds | [Frontend SDE 1](https://truemeds.keka.com/careers/jobdetails/86316) | India | 2026-08-27 |
| Microsoft | [Software Engineer Apprenticeship](https://apply.careers.microsoft.com/careers/job/1970393557022190) | India | 2026-11-23 |
| mnrtechnologies | [Fullstack + AI Intern](https://mnrtechnologies.zohorecruit.in/jobs/Careers/189745000001430002) | India | 2026-12-04 |
| aiprise | [Software Engineer I (Bangalore, India)](https://jobs.ashbyhq.com/aiprise/3763c791-a387-4078-9ca4-00cbfbf9b1a6) | Bengaluru | 2026-08-24 |
| aiprise | [Software Engineer I, Frontend (Bangalore, India)](https://jobs.ashbyhq.com/aiprise/4994f7fc-b974-420f-9823-32d6c493f5c2) | Bengaluru | 2026-11-11 |
| Goldman Sachs | [Asset & Wealth Management-AM Mosaic Technology-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/186504) | Bengaluru | 2026-10-30 |
| Goldman Sachs | [GBM - Private Dept-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/191245) | Bengaluru | 2026-12-22 |
| Goldman Sachs | [The Core Engineering - Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/179357) | Bengaluru | 2026-12-16 |
| Goldman Sachs | [Wealth Management-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/189478) | Bengaluru | 2026-12-08 |
| hevodata | [Associate SDE](https://jobs.lever.co/hevodata/4eccaf98-ba19-42ea-b040-e0976d4dadfe) | Bengaluru | 2026-11-18 |
| hevodata | [SDE I](https://jobs.lever.co/hevodata/6cbbe304-e065-4711-bf3e-756795d2bc2a) | Bengaluru | 2026-07-27 |
| Enterpret | [[Backend, Onsite] Software Engineering Intern](https://job-boards.greenhouse.io/enterpret/jobs/7847134003) | Bengaluru | 2026-08-10 |
| Honeywell | [Intern (Bachelor's)](https://ibqbjb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/Honeywell/job/163545) | Bengaluru | 2026-12-17 |
| Rubrik Job Board | [Software Engineer (CPD) - Winter Intern](https://www.rubrik.com/company/careers/departments/job.8166537?gh_jid=8166537) | Bengaluru | 2026-09-06 |
| SambaNova | [Cloud Platform Engineer Intern (India)](https://sambanova.ai/sambanova-available-positions/?gh_jid=6271382004) | Bengaluru | 2026-12-04 |
| shell | [Intern](https://shell.wd3.myworkdayjobs.com/Proactive/job/Shell-Technology-Centre---Bangalore/Intern_R216858) | Bengaluru | 2026-12-21 |
| zebra | [Intern](https://zebra.wd501.myworkdayjobs.com/Zebra_careers/job/Bengaluru-India/Intern_JR104436) | Bengaluru | 2026-12-24 |
<!-- /jobs -->
