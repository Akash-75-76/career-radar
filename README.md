# career-radar

Companies often post a job on their own career page and nowhere else. This repo reads those pages every day and keeps a short list of early-career software and DevOps jobs in Pune, remote, Bengaluru and other Indian cities, including US startups that hire anywhere.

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
2026-12-30: 2111 career pages, 113,318 jobs read, 125 worth a look.

| Company | Role | Place | Posted | 2027 batch |
|---|---|---|---|---|
| ion | [Software Developer, 2027 Leadership Development Program, ION Group, India](https://jobs.lever.co/ion/6f66cbb4-c882-4234-b84e-68baea56e1ea) | Pune | 2026-09-30 | named |
| copeland | [Engineer I Software Development](https://copeland.wd5.myworkdayjobs.com/Copeland_External_Careers_Page/job/Pune-India/Engineer-I-Software-Development_JR110063) | Pune | 2026-11-04 |  |
| flentas | [Cloud Engineer I](https://flentas.keka.com/careers/jobdetails/174859) | Pune | 2026-12-21 |  |
| flextrade | [Associate Software Engineer](https://careers.flextrade.com/o/associate-software-engineer-2) | Pune | 2026-12-23 |  |
| Honeywell | [Software Engr I](https://ibqbjb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/Honeywell/job/164541) | Pune | 2026-12-24 |  |
| Kaseya Careers | [Software Engineer I](https://www.kaseya.com/careers/jobs/id/6144274004/?gh_jid=6144274004) | Pune | 2026-08-14 |  |
| TraceLink, Inc | [Cloud Engineer I](https://www.tracelink.com/about/culture-and-careers/jobs?gh_jid=5286608007) | Pune | 2026-12-11 |  |
| coditude | [Intern- AI Software Developer](https://coditude.keka.com/careers/jobdetails/167673) | Pune | 2026-10-23 |  |
| coditude | [Intern- DevOps Developer](https://coditude.keka.com/careers/jobdetails/173065) | Pune | 2026-12-07 |  |
| Eaton | [Apprentice. IT. Infrastructure Admin Program](https://eaton.eightfold.ai/careers/job/687239705382) | Pune | 2026-12-03 |  |
| Red Hat | [Apprentice - Associate Software Engineer](https://redhat.wd5.myworkdayjobs.com/jobs/job/Pune---Tower-6/Apprentice---Associate-Software-Engineer_R-061139) | Pune | 2026-12-15 |  |
| ACI Worldwide | [DevOps Engineer](https://ebwg.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX/job/19877) | Pune | 2026-09-23 |  |
| Avaya | [Software Consulting Engineer](https://careers.avaya.com/job/Pune-Software-Consulting-Engineer/1455015633/) | Pune | not shown |  |
| Barclays | [Software Engineer (AI)](https://search.jobs.barclays/job/pune/software-engineer-ai/13015/105211700688) | Pune | 2026-12-29 |  |
| Barclays | [Software Engineer - AI](https://search.jobs.barclays/job/pune/software-engineer-ai/13015/104960928512) | Pune | 2026-12-23 |  |
| Barclays | [Software Engineer AI](https://search.jobs.barclays/job/pune/software-engineer-ai/13015/103767320992) | Pune | 2026-12-29 |  |
| Capco | [Full Stack Engineer](https://job-boards.greenhouse.io/capco/jobs/8432528) | Pune | 2026-12-01 |  |
| DeepIntent | [Software Engineer](https://job-boards.greenhouse.io/deepintent/jobs/6241731004) | Pune | 2026-12-22 |  |
| flextrade | [Software Engineer, Onboarding](https://careers.flextrade.com/o/software-engineer-onboarding-4) | Pune | 2026-12-18 |  |
| Genpact | [Full stack Engineer 4A](https://genpact.wd108.myworkdayjobs.com/External_Careers/job/1401-G-India-1st-floor-Nyati-tech-park-Pune/Full-stack-Engineer-4A_JR10041816) | Pune | 2026-12-18 |  |
| globalfoundries | [AI/ML Compiler & Runtime Software Engineer](https://globalfoundries.wd1.myworkdayjobs.com/external/job/IND---Maharashtra---Pune/AI-ML-Compiler---Runtime-Software-Engineer_JR-2602192-1) | Pune | 2026-12-09 |  |
| momentivesoftware | [Software Engineer](https://ats.rippling.com/momentivesoftware/jobs/d291a4db-6ca2-4742-a668-4e59e33bc216) | Pune | not shown |  |
| qualys | [Software Engineer](https://qualys.wd5.myworkdayjobs.com/Careers/job/Pune/Software-Engineer_R0005497) | Pune | 2026-12-24 |  |
| reliaquest | [Software Engineer](https://reliaquest.wd5.myworkdayjobs.com/reliaquest_careers/job/Pune-India-Office/Associate-Software-Engineer_R15032) | Pune | not shown |  |
| Rockwell Automation | [Software Engineer](https://rockwellautomation.wd1.myworkdayjobs.com/External_Rockwell_Automation/job/Pune-India/Software-Engineer_R26-7483) | Pune | 2026-12-28 |  |
| Rubrik Job Board | [Software Engineer - IAM](https://www.rubrik.com/company/careers/departments/job.7956918?gh_jid=7956918) | Pune | 2026-08-31 |  |
| SonicWall | [Platform Engineer- GCP and Kubernetes experience is a must](https://job-boards.greenhouse.io/sonicwall/jobs/8282577) | Pune | 2026-10-14 |  |
| secfix | [Backend Engineer – GTM Engineering (Fresh grad, India)](https://jobs.ashbyhq.com/secfix/583140f4-b26c-47b4-a9be-c7a88dc3c0f5) | Remote | 2026-11-06 |  |
| luminegrp | [Software Engineer Intern](https://luminegrp.wd3.myworkdayjobs.com/TOMIA/job/Remote-Bengaluru-India/Software-Engineer-Intern_JR108244) | Remote | 2026-12-01 |  |
| weekdayworks | [Software Engineer Intern](https://jobs.lever.co/weekdayworks/a86efff4-1c2e-43fc-8ecb-dc8f873db2f1) | Remote | 2026-08-19 |  |
| bjakcareer | [Backend Developer](https://jobs.ashbyhq.com/bjakcareer/91d1eff2-5941-4842-be80-568701debc16) | Remote | 2026-12-21 |  |
| bjakcareer | [Full Stack Engineer](https://jobs.ashbyhq.com/bjakcareer/38dec656-2a11-42c6-b904-5f353d2c84e2) | Remote | 2026-12-21 |  |
| StarTree | [Software Engineer, Data](https://job-boards.greenhouse.io/startree/jobs/6182426004) | Remote | 2026-12-02 |  |
| Canonical | [Graduate Software Engineer, Open Source and Linux, Canonical Ubuntu](https://job-boards.greenhouse.io/canonical/jobs/8456286) | Remote worldwide | 2026-12-18 | named |
| OpenSesame | [Software Engineering Internship - Summer 2027](https://boards.greenhouse.io/opensesame/jobs/8418272?gh_jid=8418272) | Remote worldwide | 2026-11-25 | named |
| consensys | [DevOps Grad](https://jobs.ashbyhq.com/consensys/8277b0f7-ead4-4d51-82a8-135c21d336ae) | Remote worldwide | 2026-10-08 |  |
| New Era Technology | [Junior Developer](https://job-boards.greenhouse.io/neweratech/jobs/8662227002) | Remote worldwide | 2026-07-31 |  |
| Glydways | [Autonomy Software Engineering Intern](https://job-boards.greenhouse.io/glydways/jobs/5340331007) | Remote worldwide | 2026-12-29 |  |
| Canonical | [Software Engineer - Secure Container Images](https://job-boards.greenhouse.io/canonical/jobs/8130859) | Remote worldwide | 2026-08-14 |  |
| brandstory | [Junior Associate - Web Developer](https://brandstory.keka.com/careers/jobdetails/88871) | India | 2026-09-17 |  |
| freudenberg | [Engineer Trainee, Process Engineering](https://freudenberg.wd3.myworkdayjobs.com/freudenberg-group/job/Morinda/Engineer-Trainee--Process-Engineering_R_00111178) | India | 2026-12-21 |  |
| Halliburton | [Associate Software Engineer](https://jobs.halliburton.com/job/Bengaluru-Associate-Software-Engineer-KA-560103/1399651300/) | India | not shown |  |
| Halliburton | [Brazil - Remote: Associate Developer](https://jobs.halliburton.com/job/Rio-de-Janeiro-Brazil-Remote-Associate-Developer-RJ-291941/1398078800/) | India | not shown |  |
| pentair | [Graduate Engineer Trainee](https://pentair.wd5.myworkdayjobs.com/pentair_careers/job/Goa/Graduate-Engineer-Trainee_R24400) | India | 2026-11-10 |  |
| truemeds | [Frontend SDE 1](https://truemeds.keka.com/careers/jobdetails/86316) | India | 2026-08-27 |  |
| Microsoft | [Software Engineer Apprenticeship](https://apply.careers.microsoft.com/careers/job/1970393557022190) | India | 2026-11-23 |  |
| mnrtechnologies | [Fullstack + AI Intern](https://mnrtechnologies.zohorecruit.in/jobs/Careers/189745000001430002) | India | 2026-12-04 |  |
| ExxonMobil | [Software Developer - High Performance Computing](https://jobs.exxonmobil.com/ExxonMobil/job/Bangalore-Software-Developer-High-Performance-Computing-KA-560066/1389051000/) | India | not shown |  |
| Halliburton | [Backend Developer (K3S/K8S/Docker)](https://jobs.halliburton.com/job/Bengaluru-Backend-Developer-%28K3SK8SDocker%29-KA-560103/1397971800/) | India | not shown |  |
| Orion Innovation | [Full Stack Engineer](https://www.orioninc.com/careers/job/?gh_jid=4735106006) | India | 2026-12-11 |  |
| swa | [Software Engineer - C360 AWS Integration](https://swa.wd1.myworkdayjobs.com/external/job/India-Office/Software-Engineer---C360-AWS-Integration_R-2026-75658) | India | 2026-12-23 |  |
| Marvell University | [Software Engineer Intern - Master's Degree](https://marvell.wd1.myworkdayjobs.com/MarvellCareers2/job/Bangalore/Software-Engineer-Intern---Master-s-Degree_2603868) | Bengaluru | 2026-12-18 | named |
| Rubrik Job Board | [Software Engineer (CPD) - Winter Intern](https://www.rubrik.com/company/careers/departments/job.8166537?gh_jid=8166537) | Bengaluru | 2026-09-06 | named |
| aiprise | [Software Engineer I (Bangalore, India)](https://jobs.ashbyhq.com/aiprise/3763c791-a387-4078-9ca4-00cbfbf9b1a6) | Bengaluru | 2026-08-24 |  |
| aiprise | [Software Engineer I, Frontend (Bangalore, India)](https://jobs.ashbyhq.com/aiprise/4994f7fc-b974-420f-9823-32d6c493f5c2) | Bengaluru | 2026-11-11 |  |
| Bayer | [Junior OT Infrastructure & Tools Engineer](https://bayer.wd103.myworkdayjobs.com/Bayer_External_Career_Site/job/Bangalore-India/Junior-OT-Infrastructure---Tools-Engineer_JR10003058) | Bengaluru | 2026-12-07 |  |
| GE HealthCare | [Graduate Engineer Trainee](https://gehc.wd5.myworkdayjobs.com/GEHC_ExternalSite/job/Bengaluru/Graduate-Engineer-Trainee_R4050740-1) | Bengaluru | not shown |  |
| GE HealthCare | [Graduate Engineer Trainee](https://gehc.wd5.myworkdayjobs.com/GEHC_ExternalSite/job/Bengaluru/Graduate-Engineer-Trainee_R4051615-1) | Bengaluru | 2026-12-28 |  |
| Goldman Sachs | [Asset & Wealth Management-AM Mosaic Technology-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/186504) | Bengaluru | 2026-10-30 |  |
| Goldman Sachs | [GBM - Private Dept-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/191245) | Bengaluru | 2026-12-22 |  |
| Goldman Sachs | [The Core Engineering - Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/179357) | Bengaluru | 2026-12-16 |  |
| Goldman Sachs | [Wealth Management-Bengaluru-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/189478) | Bengaluru | 2026-12-08 |  |
| hevodata | [Associate SDE](https://jobs.lever.co/hevodata/4eccaf98-ba19-42ea-b040-e0976d4dadfe) | Bengaluru | 2026-11-18 |  |
| hevodata | [SDE I](https://jobs.lever.co/hevodata/6cbbe304-e065-4711-bf3e-756795d2bc2a) | Bengaluru | 2026-07-27 |  |
| Infineon | [Junior Software Developer (Contract)](https://jobs.infineon.com/careers/job/563808971932857) | Bengaluru | 2026-10-30 |  |
| iqvia | [Software Development Engineer 1](https://iqvia.wd1.myworkdayjobs.com/iqvia/job/Bangalore-India/Software-Development-Engineer-1_R1585078) | Bengaluru | 2026-12-29 |  |
| iqvia | [Software Development Engineer 1](https://iqvia.wd1.myworkdayjobs.com/iqvia/job/Bangalore-India/Software-Development-Engineer-1_R1585118) | Bengaluru | not shown |  |
| Magna | [Junior Power Platform Developer](https://magna.wd3.myworkdayjobs.com/Magna/job/Bangalore-IN/Junior-Power-Platform-Developer_R00247574) | Bengaluru | not shown |  |
| Oracle | [Application Software Engineer 1](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobsearch/job/354416) | Bengaluru | 2026-12-28 |  |
| 21kschool | [Software Developer Intern](https://21kschool.keka.com/careers/jobdetails/96794) | Bengaluru | 2026-11-24 |  |
| curriculumassociates | [Intern (Software Engineer)](https://curriculumassociates.wd5.myworkdayjobs.com/external/job/Bangalore-India/Intern--Software-Engineer-_JR05884-1) | Bengaluru | 2026-12-21 |  |
| Enterpret | [[Backend, Onsite] Software Engineering Intern](https://job-boards.greenhouse.io/enterpret/jobs/7847134003) | Bengaluru | 2026-08-10 |  |
| GE Vernova | [Intern](https://gevernova.wd5.myworkdayjobs.com/Vernova_ExternalSite/job/Bengaluru/Intern_R5050740) | Bengaluru | 2026-12-26 |  |
| Honeywell | [Intern (Bachelor's)](https://ibqbjb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/Honeywell/job/163545) | Bengaluru | 2026-12-17 |  |
| hpe | [Intern](https://hpe.wd5.myworkdayjobs.com/jobsathpe/job/Bengaluru-Karntaka-India/Intern_1211844) | Bengaluru | 2026-12-10 |  |
| iqvia | [Intern](https://iqvia.wd1.myworkdayjobs.com/iqvia/job/Bangalore-India/Intern_R1585023) | Bengaluru | 2026-12-29 |  |
| sabre | [Intern](https://sabre.wd1.myworkdayjobs.com/confidential/job/Bengaluru-Karnataka-India/Intern_JR109041) | Bengaluru | not shown |  |
| sabre | [Intern](https://sabre.wd1.myworkdayjobs.com/confidential/job/Bengaluru-Karnataka-India/Intern_JR109045) | Bengaluru | 2026-12-08 |  |
| SambaNova | [Cloud Platform Engineer Intern (India)](https://sambanova.ai/sambanova-available-positions/?gh_jid=6271382004) | Bengaluru | 2026-12-04 |  |
| Bosch Group | [Full Stack Developer _DC_.NET + Angular_7 to 8 yrs](https://jobs.smartrecruiters.com/BoschGroup/744000167124319) | Bengaluru | 2026-12-15 |  |
| cisco | [Cloud Engineer](https://cisco.wd5.myworkdayjobs.com/cisco_careers/job/Bangalore-India/Cloud-Engineer_2032632-1) | Bengaluru | 2026-12-10 |  |
| cisco | [Cloud Engineer](https://cisco.wd5.myworkdayjobs.com/cisco_careers/job/Bangalore-India/Cloud-Engineer_2032930-1) | Bengaluru | 2026-11-30 |  |
| cisco | [Software Engineer](https://cisco.wd5.myworkdayjobs.com/cisco_careers/job/Bangalore-India/Software-Engineer_2034672-1) | Bengaluru | 2026-12-24 |  |
| cisco | [Software Engineer (004)](https://cisco.wd5.myworkdayjobs.com/cisco_careers/job/Bangalore-India/Software-Engineer--004-_2034667-1) | Bengaluru | 2026-12-24 |  |
| Everpure | [Devops Engineer](https://job-boards.greenhouse.io/purestorage/jobs/8476128) | Bengaluru | 2026-12-16 |  |
| fox | [Software Development Engineer, Backend ( Search )](https://fox.wd1.myworkdayjobs.com/domestic/job/IND-KA-Bengaluru/Software-Development-Engineer--Backend---Golang--_R50034188) | Bengaluru | 2026-12-09 |  |
| fractal | [Full Stack Developer](https://fractal.wd1.myworkdayjobs.com/Careers/job/Bengaluru/Full-Stack-Developer_SR-49312) | Bengaluru | not shown |  |
| GE Vernova | [Software Engineer-Postgress DBA](https://gevernova.wd5.myworkdayjobs.com/Vernova_ExternalSite/job/Bengaluru/Software-Engineer_R5061124-1) | Bengaluru | 2026-12-14 |  |
| hpe | [Software Developer](https://hpe.wd5.myworkdayjobs.com/jobsathpe/job/Bengaluru-Karntaka-India/Software-Developer_1220172-2) | Bengaluru | not shown |  |
| LSEG | [Software Engineer](https://lseg.wd3.myworkdayjobs.com/Careers/job/IND-Bangalore-A-RMZ-Infinity/Software-Engineer_R0126100) | Bengaluru | 2026-12-29 |  |
| nexthopai | [Software Engineer](https://nexthopai.bamboohr.com/careers/28) | Bengaluru | not shown |  |
| nomni | [Full-Stack Engineer](https://ats.rippling.com/nomni/jobs/a672ab9d-dec4-4d5b-89bd-63ccbd2c3cc8) | Bengaluru | not shown |  |
| Oracle Recruiting fa-ewgu-saasfaprod1 | [Software Engineer - DevSecOps](https://fa-ewgu-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_2001/job/37463) | Bengaluru | 2026-12-21 |  |
| riskcovry | [Software Engineer](https://riskcovry.zohorecruit.in/jobs/Careers/56723000008163047) | Bengaluru | not shown |  |
| Genpact | [Technical Associate, Cloud & Platform 5A](https://genpact.wd108.myworkdayjobs.com/External_Careers/job/1401-G-India-Unitech-Tower-8-SEZ-Unit-I-Noida/Technical-Associate--Cloud---Platform-5A_JR10041371-2) | 1401-G-India: Unitech | 2026-12-16 | named |
| lji | [Product Engineer (2027 Grads.)](https://lji.bamboohr.com/careers/183) | Hyderabad | not shown | named |
| abcfinancial | [Junior BI Developer](https://abcfinancial.wd5.myworkdayjobs.com/abcfinancialservices/job/Hyderabad-Office-India/Junior-BI-Developer_REQ-1713) | Hyderabad Office | 2026-12-28 |  |
| Equifax | [Software Engineer I](https://equifax.wd5.myworkdayjobs.com/External/job/IND-Trivandrum-Equifax-Analytics-PEC/Software-Engineer-I_J00180782-1) | IND-Trivandrum-Equifax Analytics-PEC | 2026-12-29 |  |
| Equifax | [Software Engineer I](https://equifax.wd5.myworkdayjobs.com/External/job/IND-Trivandrum-Equifax-Analytics-PEC/Software-Engineer-I_J00180778-1) | IND-Trivandrum-Equifax Analytics-PEC IND Trivandrum Equifax Analytics PEC | not shown |  |
| Goldman Sachs | [Asset & Wealth Management-AM Mosaic Technology-Hyderabad-Associate-Software Engineering](https://hdpc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/LateralHiring/job/186503) | Hyderabad | 2026-11-02 |  |
| mykaarma | [Software Developer I](https://ats.rippling.com/mykaarma/jobs/854ee9f5-885b-4c76-8e6f-0330a11cdc54) | NOIDA | not shown |  |
| regalrexnord | [IT Software Engineer I](https://regalrexnord.wd1.myworkdayjobs.com/careers/job/Hyderabad-Telangana-India/IT-Software-Engineer-I_R26_03803) | Hyderabad | not shown |  |
| sectona | [Trainee - Full Stack .Net Developer](https://sectona.zohorecruit.com/jobs/Careers/758457000007542002) | Mumbai | 2026-12-22 |  |
| xylem | [Mechancial Engineer_Graduate Engineering Trainee](https://xylem.wd5.myworkdayjobs.com/xylem-careers/job/Chennai-10th-Floor/Mechancial-Engineer-Graduate-Engineering-Trainee_R51256-1) | Chennai 10th Floor | 2026-11-04 |  |
| ‎ConnectWise | [Software Engineer I](https://job-boards.greenhouse.io/connectwise/jobs/4751439005) | Mumbai | 2026-11-30 |  |
| djeholdings | [Intern](https://djeholdings.wd5.myworkdayjobs.com/edelman-careers-e200/job/Gurgaon-India/Intern_JR103824) | Gurgaon | 2026-11-13 |  |
| kaleris | [CloudOps Intern](https://kaleris.wd501.myworkdayjobs.com/kaleris_careers/job/Chennai/CloudOps-Intern_R-100650) | Chennai | 2026-09-21 |  |
| kaleris | [Engineering Intern – Transport Analytics](https://kaleris.wd501.myworkdayjobs.com/kaleris_careers/job/Chennai/Engineering-Intern---Transport-Analytics_R-100656) | Chennai | 2026-09-28 |  |
| lummustechnology | [Technical Internship](https://lummustechnology.wd501.myworkdayjobs.com/LummusTechnology/job/Gurgaon---India/Technical-Internship_JR100313) | Gurgaon - India | 2026-11-20 |  |
| revvity | [Intern - Software Developer](https://revvity.wd103.myworkdayjobs.com/external/job/Mumbai/Intern---Software-Developer_JR-045916) | Mumbai | 2026-11-05 |  |
| accelleron | [Software Engineer Dev Ops](https://accelleron.wd3.myworkdayjobs.com/accelleron/job/IND-Mohali/Software-Engineer-Dev-Ops_JR102483-1) | IND Mohali IND Mohali | not shown |  |
| Amazon | [Software Development Engineer - Contractor, RoW SC Tech](https://www.amazon.jobs/en/jobs/10616535/software-development-engineer-contractor-row-sc-tech) | Gurugram | 2026-11-30 |  |
| CRUX | [Full Stack Developer](https://jobs.smartrecruiters.com/CRUX1/744000163388419) | Chennai | 2026-11-24 |  |
| Deliveroo  | [Software Engineer- (Market Accelerator)](https://job-boards.greenhouse.io/deliveroo/jobs/8456045) | Hyderabad | 2026-12-07 |  |
| disa | [Software Engineer](https://disa.wd5.myworkdayjobs.com/disa_external_career_site/job/Thane-Mumbai/Sr-Software-Engineer_R-2150) | Thane | 2026-12-29 |  |
| dow | [Software Engineer (Full Stack – Angular/.NET/Azure)](https://dow.wd1.myworkdayjobs.com/externalcareers/job/Navi-Mumbai-IND/Software-Engineer--Full-Stack---Angular-NET-Azure-_R2069955-1) | Navi Mumbai (IND) Navi Mumbai IND | not shown |  |
| Genpact | [Frontend Engineer 4A](https://genpact.wd108.myworkdayjobs.com/External_Careers/job/1401-G-India-Stellar-STPI-Noida/Frontend-Engineer-4A_JR10036520-1) | 1401-G-India: Stellar | 2026-12-16 |  |
| Genpact | [Full stack Engineer 4A](https://genpact.wd108.myworkdayjobs.com/External_Careers/job/1401-G-India-Floor-1-to-12-Hafeezpet-Phoenix-Hyderabad/Full-stack-Engineer-4A_JR10041835) | 1401-G-India: Floor 1 to 12 | 2026-12-18 |  |
| KLA | [Precision Instrumentation Software Engineer](https://kla.wd1.myworkdayjobs.com/Search/job/Chennai-India/Precision-Instrumentation-Software-Engineer_2643681) | Chennai | 2026-12-10 |  |
| KLA | [Software Engineer (Object Oriented / Java, C++, C# / System Integration)](https://kla.wd1.myworkdayjobs.com/Search/job/Chennai-India/Software-Engineer--Object-Oriented---Java--C----C----System-Integration-_2637738) | Chennai | 2026-12-14 |  |
| Paypal | [Software Engineer, Fullstack](https://paypal.eightfold.ai/careers/job/274923957912) | Chennai | 2026-12-17 |  |
| paypal | [Software Engineer, Fullstack](https://paypal.wd1.myworkdayjobs.com/jobs/job/Chennai-Tamil-Nadu-India/Software-Engineer--Fullstack_R0139730-1) | Chennai | not shown |  |
| pitneybowes | [Software Engineer](https://pitneybowes.wd1.myworkdayjobs.com/PBCareers/job/IN-Sector-142-Noida/Software-Engineer_R22846) | 2 Locations IN Sector 142 Noida | not shown |  |
| sleepycat | [Full Stack Developer](https://sleepycat.zohorecruit.in/jobs/Careers/47187000000178354) | Mumbai | not shown |  |
| weblineindia | [DevOps Engineer](https://weblineindia.zohorecruit.in/jobs/Careers/32350000049155017) | Ahmedabad | not shown |  |
<!-- /jobs -->
