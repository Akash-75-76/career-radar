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
2026-12-24: 1334 career pages, 86,738 jobs read, 47 worth a look.

| Company | Role | Place | Posted |
|---|---|---|---|
| BNY | [Associate, Full-Stack Engineer](https://eofe.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/BNY-Careers/job/84743) | Pune | 2026-12-23 |
| BNY | [Associate, Full-Stack Engineer](https://eofe.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/BNY-Careers/job/84212) | Pune | 2026-12-02 |
| BNY | [Associate, Full-Stack Engineer](https://eofe.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/BNY-Careers/job/84216) | Pune | 2026-12-02 |
| Kaseya Careers | [Software Engineer I](https://www.kaseya.com/careers/jobs/id/6144274004/?gh_jid=6144274004) | Pune | 2026-08-14 |
| TraceLink, Inc | [Cloud Engineer I](https://www.tracelink.com/about/culture-and-careers/jobs?gh_jid=5286608007) | Pune | 2026-12-11 |
| Eaton | [Apprentice. IT. Infrastructure Admin Program](https://eaton.eightfold.ai/careers/job/687239705382) | Pune | 2026-12-03 |
| jbtm | [Sourcing Engineering Intern](https://jbtm.wd108.myworkdayjobs.com/JBT_Marel_Career_Site/job/IN---Pune/Sourcing-Engineering-Intern_2025-13660) | Pune | 2026-06-17 |
| springct | [DevOps Intern](https://springct.zohorecruit.in/jobs/Careers/55023000001406386) | Pune | 2023-01-03 |
| weekdayworks | [Software Engineer Intern](https://jobs.lever.co/weekdayworks/a86efff4-1c2e-43fc-8ecb-dc8f873db2f1) | Remote | 2026-08-19 |
| secfix | [Backend Engineer – GTM Engineering (Fresh grad, India)](https://jobs.ashbyhq.com/secfix/583140f4-b26c-47b4-a9be-c7a88dc3c0f5) | Remote | 2026-11-06 |
| certik | [Compliance Engineer Intern](https://jobs.lever.co/certik/0b497f25-210b-408e-b2c3-e005c841d867) | Remote worldwide | 2026-07-22 |
| nibiru | [Intern](https://jobs.lever.co/nibiru/12bb5677-caf8-4831-8bfb-33abc508d2e6) | Remote worldwide | 2024-09-13 |
| OpenSesame | [Software Engineering Internship - Summer 2027](https://boards.greenhouse.io/opensesame/jobs/8418272?gh_jid=8418272) | Remote worldwide | 2026-11-25 |
| Ritual | [Software Engineer Intern](https://job-boards.greenhouse.io/ritual/jobs/4068271007) | Remote worldwide | 2023-11-07 |
| brandstory | [Junior Associate - Web Developer](https://brandstory.keka.com/careers/jobdetails/88871) | India | 2026-09-17 |
| truemeds | [Frontend SDE 1](https://truemeds.keka.com/careers/jobdetails/86316) | India | 2026-08-27 |
| zyphratechsolutions | [Fresher - SQL Developer](https://zyphratechsolutions.zohorecruit.in/jobs/Careers/185247000002253259) | India | 2026-05-06 |
| zyphratechsolutions | [Fresher - Software Development Engineer](https://zyphratechsolutions.zohorecruit.in/jobs/Careers/185247000000976689) | India | 2026-04-19 |
| zyphratechsolutions | [Front End Developer-Fresher](https://zyphratechsolutions.zohorecruit.in/jobs/Careers/185247000000848720) | India | 2026-04-18 |
| Microsoft | [Software Engineer Apprenticeship](https://apply.careers.microsoft.com/careers/job/1970393557022190) | India | 2026-11-23 |
| aiprise | [Software Engineer I (Bangalore, India)](https://jobs.ashbyhq.com/aiprise/3763c791-a387-4078-9ca4-00cbfbf9b1a6) | Bengaluru | 2026-08-24 |
| aiprise | [Software Engineer I, Frontend (Bangalore, India)](https://jobs.ashbyhq.com/aiprise/4994f7fc-b974-420f-9823-32d6c493f5c2) | Bengaluru | 2026-11-11 |
| Goldman Sachs | [Asset & Wealth Management-AM Mosaic Technology-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/186504) | Bengaluru | 2026-10-30 |
| Goldman Sachs | [Engineering-L2-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/185238) | Bengaluru | 2026-12-15 |
| Goldman Sachs | [GBM - Private Dept-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/191245) | Bengaluru | 2026-12-22 |
| Goldman Sachs | [The Core Engineering - Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/179357) | Bengaluru | 2026-12-16 |
| Goldman Sachs | [The Core Engineering-L2-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/192019) | Bengaluru | 2026-12-24 |
| Goldman Sachs | [The Core Engineering-L2-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/191281) | Bengaluru | 2026-12-22 |
| Goldman Sachs | [Wealth Management-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/189478) | Bengaluru | 2026-12-08 |
| Goldman Sachs Campus | [Asset & Wealth Management-AM Mosaic Technology-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CampusHiring/job/186504) | Bengaluru | 2026-10-30 |
| Goldman Sachs Campus | [Engineering-L2-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CampusHiring/job/185238) | Bengaluru | 2026-12-15 |
| Goldman Sachs Campus | [GBM - Private Dept-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CampusHiring/job/191245) | Bengaluru | 2026-12-22 |
| Goldman Sachs Campus | [The Core Engineering - Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CampusHiring/job/179357) | Bengaluru | 2026-12-16 |
| Goldman Sachs Campus | [The Core Engineering-L2-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CampusHiring/job/192019) | Bengaluru | 2026-12-24 |
| Goldman Sachs Campus | [The Core Engineering-L2-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CampusHiring/job/191281) | Bengaluru | 2026-12-22 |
| Goldman Sachs Campus | [Wealth Management-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CampusHiring/job/189478) | Bengaluru | 2026-12-08 |
| hevodata | [Associate SDE](https://jobs.lever.co/hevodata/4eccaf98-ba19-42ea-b040-e0976d4dadfe) | Bengaluru | 2026-11-18 |
| hevodata | [SDE I](https://jobs.lever.co/hevodata/6cbbe304-e065-4711-bf3e-756795d2bc2a) | Bengaluru | 2026-07-27 |
| clearfeed | [Software Development Intern (Backend)](https://clearfeed.zohorecruit.in/jobs/Careers/152164000000308029) | Bengaluru | 2024-08-16 |
| ekacare | [Medical Intern – Health & Technology Internship](https://ekacare.keka.com/careers/jobdetails/126828) | Bengaluru | 2026-02-11 |
| Enterpret | [[Backend, Onsite] Software Engineering Intern](https://job-boards.greenhouse.io/enterpret/jobs/7847134003) | Bengaluru | 2026-08-10 |
| Eurofins | [Intern](https://jobs.smartrecruiters.com/Eurofins/744000119525837) | Bengaluru | 2026-04-09 |
| neuron7 | [Apprentice Backend Engineer (Java)](https://jobs.lever.co/neuron7/3daab811-5fcf-4121-b3a2-bec7c737bcaa) | Bengaluru | 2026-12-23 |
| omnidesigntech | [Analog/Mixed-Signal IC Design Engineering Intern](https://jobs.lever.co/omnidesigntech/bc18b85d-b2ed-4428-aacc-75ffc7e3ea65) | Bengaluru | 2022-01-06 |
| Rubrik Job Board | [Software Engineer (CPD) - Winter Intern](https://www.rubrik.com/company/careers/departments/job.8166537?gh_jid=8166537) | Bengaluru | 2026-09-06 |
| SambaNova | [Cloud Platform Engineer Intern (India)](https://sambanova.ai/sambanova-available-positions/?gh_jid=6271382004) | Bengaluru | 2026-12-04 |
| AlphaGrep Securities | [Devops Engineer](https://job-boards.greenhouse.io/alphagrepsecurities/jobs/7266949002) | Bengaluru | 2024-03-01 |
<!-- /jobs -->
