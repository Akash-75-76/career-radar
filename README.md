# career-radar

Companies often post a job on their own career page and nowhere else. This repo reads those pages every day and keeps a short list of early-career software and DevOps jobs in Pune, Bengaluru and remote, including US startups that hire anywhere.

**How it works**

1. A GitHub Actions job runs once a day. No server and no paid service.
2. `radar.py` reads each company's public job feed. It supports Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee, Breezy, Zoho Recruit, Keka, Rippling, BambooHR, Workday, Eightfold, Oracle Recruiting, and the Amazon, Google and Atlassian sites.
3. It keeps internships and fresher roles in software, full stack, backend, frontend, cloud and DevOps, and drops senior, sales, testing and data roles.
4. Results go to `data/`: `new.json` (first seen in the last 2 days), `open.json` (everything open now) and `status.json` (what was read, and what could not be).

5. Each day it also goes through a quarter of a much longer list (over 60,000 addresses) and adds every career page that has started hiring in India or remote worldwide.

**Add a company:** put the short name from its career page address in `companies/candidates.txt`. The next run works out which hiring system it uses.

**Run it yourself:** `python radar.py discover`, then `python radar.py scan`. Python 3.10 or newer, no packages to install.

**Company lists used:** the Greenhouse, Lever, Ashby, BambooHR and Workday lists from [job-board-aggregator](https://github.com/Feashliaa/job-board-aggregator) by Riley Dorrington ([CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)), and startups from [yc-oss/api](https://github.com/yc-oss/api). Both are read at run time, not copied here.

## Open now

<!-- jobs -->
2026-12-25: 1660 career pages, 104,261 jobs read, 53 worth a look.

| Company | Role | Place | Posted |
|---|---|---|---|
| copeland | [Engineer I Software Development](https://copeland.wd5.myworkdayjobs.com/Copeland_External_Careers_Page/job/Pune-India/Engineer-I-Software-Development_JR110063) | Pune | 2026-11-04 |
| Kaseya Careers | [Software Engineer I](https://www.kaseya.com/careers/jobs/id/6144274004/?gh_jid=6144274004) | Pune | 2026-08-14 |
| Synechron | [Jr. Java Full Stack Developer](https://synechron.wd1.myworkdayjobs.com/SynechronCareers/job/Pune---Kharadi-EON-II/Jr-Java-Full-Stack-Developer_JR1046598-1) | Pune | not shown |
| TraceLink, Inc | [Cloud Engineer I](https://www.tracelink.com/about/culture-and-careers/jobs?gh_jid=5286608007) | Pune | 2026-12-11 |
| Eaton | [Apprentice. IT. Infrastructure Admin Program](https://eaton.eightfold.ai/careers/job/687239705382) | Pune | 2026-12-03 |
| Magna | [Intern](https://magna.wd3.myworkdayjobs.com/Magna/job/Pune-IN/Intern_R00249640) | Pune | 2026-08-21 |
| Red Hat | [Apprentice - Associate Software Engineer](https://redhat.wd5.myworkdayjobs.com/jobs/job/Pune---Tower-6/Apprentice---Associate-Software-Engineer_R-061139) | Pune | 2026-12-15 |
| ACI Worldwide | [DevOps Engineer](https://ebwg.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/job/19877) | Pune | 2026-09-23 |
| Barclays | [Full Stack Engineer](https://search.jobs.barclays/job/pune/full-stack-engineer/13015/99719469536) | Pune | 2026-12-21 |
| Barclays | [Software Engineer](https://search.jobs.barclays/job/pune/software-engineer/13015/98706404816) | Pune | 2026-12-23 |
| Barclays | [Software Engineer - AI](https://search.jobs.barclays/job/pune/software-engineer-ai/13015/104715844528) | Pune | 2026-12-23 |
| Barclays | [Software Engineer – AI](https://search.jobs.barclays/job/pune/software-engineer-ai/13015/103987288368) | Pune | 2026-12-22 |
| Capco | [Full Stack Engineer](https://job-boards.greenhouse.io/capco/jobs/8432528) | Pune | 2026-12-01 |
| Genpact | [Full stack Engineer 4A](https://genpact.wd108.myworkdayjobs.com/External_Careers/job/1401-G-India-1st-floor-Nyati-tech-park-Pune/Full-stack-Engineer-4A_JR10041816) | Pune | 2026-12-18 |
| ion | [Software Developer, 2027 Leadership Development Program, ION Group, India](https://jobs.lever.co/ion/6f66cbb4-c882-4234-b84e-68baea56e1ea) | Pune | 2026-09-30 |
| momentivesoftware | [Software Engineer](https://ats.rippling.com/momentivesoftware/jobs/d291a4db-6ca2-4742-a668-4e59e33bc216) | Pune | not shown |
| qualys | [Software Engineer](https://qualys.wd5.myworkdayjobs.com/Careers/job/Pune/Software-Engineer_R0005497) | Pune | 2026-12-24 |
| Rubrik Job Board | [Software Engineer - IAM](https://www.rubrik.com/company/careers/departments/job.7956918?gh_jid=7956918) | Pune | 2026-08-31 |
| sandvik | [Software Developer (CAD/CAM)](https://sandvik.wd3.myworkdayjobs.com/sandvik-jobs/job/India-Pune/Software-Developer--CAD-CAM-_R0096154-1) | Pune | not shown |
| Synechron | [DevOps Engineer – Golang, Node.js, Terraform, CI/CD & Azure Integration](https://synechron.wd1.myworkdayjobs.com/SynechronCareers/job/Pune---Hinjewadi-Ascendas/DevOps-Engineer---Golang--Nodejs--Terraform--CI-CD---Azure-Integration_JR1046454) | Pune | not shown |
| secfix | [Backend Engineer – GTM Engineering (Fresh grad, India)](https://jobs.ashbyhq.com/secfix/583140f4-b26c-47b4-a9be-c7a88dc3c0f5) | Remote | 2026-11-06 |
| luminegrp | [Software Engineer Intern](https://luminegrp.wd3.myworkdayjobs.com/TOMIA/job/Remote-Bengaluru-India/Software-Engineer-Intern_JR108244) | Remote | 2026-12-01 |
| weekdayworks | [Software Engineer Intern](https://jobs.lever.co/weekdayworks/a86efff4-1c2e-43fc-8ecb-dc8f873db2f1) | Remote | 2026-08-19 |
| Canonical | [Graduate Software Engineer, Open Source and Linux, Canonical Ubuntu](https://job-boards.greenhouse.io/canonical/jobs/8456286) | Remote worldwide | 2026-12-18 |
| OpenSesame | [Software Engineering Internship - Summer 2027](https://boards.greenhouse.io/opensesame/jobs/8418272?gh_jid=8418272) | Remote worldwide | 2026-11-25 |
| Canonical | [Software Engineer - Secure Container Images](https://job-boards.greenhouse.io/canonical/jobs/8130859) | Remote worldwide | 2026-08-14 |
| brandstory | [Junior Associate - Web Developer](https://brandstory.keka.com/careers/jobdetails/88871) | India | 2026-09-17 |
| Halliburton | [Associate Software Engineer](https://jobs.halliburton.com/job/Bengaluru-Associate-Software-Engineer-KA-560103/1399651300/) | India | not shown |
| pentair | [Graduate Engineer Trainee](https://pentair.wd5.myworkdayjobs.com/pentair_careers/job/Goa/Graduate-Engineer-Trainee_R24400) | India | 2026-11-10 |
| truemeds | [Frontend SDE 1](https://truemeds.keka.com/careers/jobdetails/86316) | India | 2026-08-27 |
| Microsoft | [Software Engineer Apprenticeship](https://apply.careers.microsoft.com/careers/job/1970393557022190) | India | 2026-11-23 |
| mnrtechnologies | [Fullstack + AI Intern](https://mnrtechnologies.zohorecruit.in/jobs/Careers/189745000001430002) | India | 2026-12-04 |
| Halliburton | [Backend Developer (K3S/K8S/Docker)](https://jobs.halliburton.com/job/Bengaluru-Backend-Developer-%28K3SK8SDocker%29-KA-560103/1397971800/) | India | not shown |
| aiprise | [Software Engineer I (Bangalore, India)](https://jobs.ashbyhq.com/aiprise/3763c791-a387-4078-9ca4-00cbfbf9b1a6) | Bengaluru | 2026-08-24 |
| aiprise | [Software Engineer I, Frontend (Bangalore, India)](https://jobs.ashbyhq.com/aiprise/4994f7fc-b974-420f-9823-32d6c493f5c2) | Bengaluru | 2026-11-11 |
| Bayer | [Junior OT Infrastructure & Tools Engineer](https://bayer.wd103.myworkdayjobs.com/Bayer_External_Career_Site/job/Bangalore-India/Junior-OT-Infrastructure---Tools-Engineer_JR10003058) | Bengaluru | 2026-12-07 |
| GE HealthCare | [Graduate Engineer Trainee](https://gehc.wd5.myworkdayjobs.com/GEHC_ExternalSite/job/Bengaluru/Graduate-Engineer-Trainee_R4050740-1) | Bengaluru | 2026-12-18 |
| GE HealthCare | [Graduate Engineer Trainee](https://gehc.wd5.myworkdayjobs.com/GEHC_ExternalSite/job/IND19-01-Bengaluru-EPIP-122-Phase-II/Graduate-Engineer-Trainee_R4050762-1) | Bengaluru | 2026-12-16 |
| Goldman Sachs | [Asset & Wealth Management-AM Mosaic Technology-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/186504) | Bengaluru | 2026-10-30 |
| Goldman Sachs | [GBM - Private Dept-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/191245) | Bengaluru | 2026-12-22 |
| Goldman Sachs | [The Core Engineering - Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/179357) | Bengaluru | 2026-12-16 |
| Goldman Sachs | [Wealth Management-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/189478) | Bengaluru | 2026-12-08 |
| hevodata | [Associate SDE](https://jobs.lever.co/hevodata/4eccaf98-ba19-42ea-b040-e0976d4dadfe) | Bengaluru | 2026-11-18 |
| hevodata | [SDE I](https://jobs.lever.co/hevodata/6cbbe304-e065-4711-bf3e-756795d2bc2a) | Bengaluru | 2026-07-27 |
| Magna | [Junior Power Platform Developer](https://magna.wd3.myworkdayjobs.com/Magna/job/Bangalore-IN/Junior-Power-Platform-Developer_R00247574) | Bengaluru | 2026-12-11 |
| Enterpret | [[Backend, Onsite] Software Engineering Intern](https://job-boards.greenhouse.io/enterpret/jobs/7847134003) | Bengaluru | 2026-08-10 |
| Honeywell | [Intern (Bachelor's)](https://ibqbjb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/Honeywell/job/163545) | Bengaluru | 2026-12-17 |
| Marvell University | [Software Engineer Intern - Master's Degree](https://marvell.wd1.myworkdayjobs.com/MarvellCareers2/job/Bangalore/Software-Engineer-Intern---Master-s-Degree_2603868) | Bengaluru | 2026-12-18 |
| Rubrik Job Board | [Software Engineer (CPD) - Winter Intern](https://www.rubrik.com/company/careers/departments/job.8166537?gh_jid=8166537) | Bengaluru | 2026-09-06 |
| SambaNova | [Cloud Platform Engineer Intern (India)](https://sambanova.ai/sambanova-available-positions/?gh_jid=6271382004) | Bengaluru | 2026-12-04 |
| shell | [Intern](https://shell.wd3.myworkdayjobs.com/proactive/job/Shell-Technology-Centre---Bangalore/Intern_R216858) | Bengaluru | not shown |
| thales | [Software Intern](https://thales.wd3.myworkdayjobs.com/careers/job/Bangalore/Software-Intern_R0347867) | Bengaluru | 2026-11-10 |
| zebra | [Intern](https://zebra.wd501.myworkdayjobs.com/Zebra_careers/job/Bengaluru-India/Intern_JR104436) | Bengaluru | 2026-12-24 |
<!-- /jobs -->
