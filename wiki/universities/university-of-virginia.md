---
cssclasses: [wide]
status: researching
deadline: 2026-12-15
application_fee: 0 USD (no fee; Fall 2027 unverified)
fee_waiver: no
needs_supervisor: recommended
programs: [phd]
gre: optional
min_english: TOEFL iBT 90 with 20 per section (old scale); IELTS 6.5 per section; new 1-6 conversion unknown
funding_notes: PhD admits usually get a First-Year RA package (stipend, tuition, fees, health insurance); amount and guarantee length unknown.
sources: [https://web.archive.org/web/20250718174123/https://engineering.virginia.edu/department/computer-science/faculty, https://github.com/emeryberger/CSrankings, https://engineering.virginia.edu/news-events/news/uva-engineering-welcomes-new-faculty-2025, raw/2026-11-10-university-of-virginia-faculty.md, https://web.archive.org/web/2026/https://engineering.virginia.edu/department/computer-science/academics/graduate-programs/phd-computer-science, https://web.archive.org/web/2026/https://engineering.virginia.edu/graduate-study/future-grad-students/graduate-admission/graduate-admissions-frequently-asked-questions, https://web.archive.org/web/2026/https://engineering.virginia.edu/future-grads/graduate-admissions/cost-aid, https://web.archive.org/web/2026/https://engineering.virginia.edu/graduate-admission-accordion, https://web.archive.org/web/20251015235021/https://engineering.virginia.edu/department/electrical-and-computer-engineering/academics/electrical-engineering-graduate-programs]
updated: 2026-11-20
---

# University of Virginia

```dataviewjs
const id = dv.current().file.name
const u = (await dv.io.csv("data/universities.csv")).find(r => r.id === id)
const r = x => (x === null || x === undefined || x === "") ? "–" : `#${x}`
if (u) dv.paragraph(`**${u.name}** · Overall ${r(u.rank_overall)} · AI ${r(u.rank_ai)} · Systems ${r(u.rank_systems)} · Theory ${r(u.rank_theory)} · Interdisciplinary ${r(u.rank_interdisciplinary)}`)
else dv.paragraph("⚠️ This file name is not an ID in data/universities.csv.")
```

## Faculty quick look
As of 2026-11-10. **CS only** (as asked; ECE not collected). 79 faculty in CS: 15 good matches, 10 unsure, 54 skipped. Source list: `raw/2026-11-10-university-of-virginia-faculty.md`. Emeritus (10) and courtesy-only (5) appointments left out; School of Data Science faculty (e.g. Thomas Hartvigsen, Chirag Agarwal) not collected.

⚠️ The live directory (https://engineering.virginia.edu/department/computer-science/faculty) is behind a Cloudflare bot check, so the list comes from the Wayback copy of 2025-07-18 plus CSRankings and 2025-26 hiring news (Qizhe Cai, Sarah Elder, Xi Peng). Hires after that may be missing.

Papers/yr are rough OpenAlex counts (all work types); "?" = author record split or unreliable. No 🏠 (shared background) evidence for anyone.

### Good matches
| #   | Professor                                      | Dept                | Position  | Works on                                                                                        | Papers/yr | Notes                                                                   |
| --- | ---------------------------------------------- | ------------------- | --------- | ----------------------------------------------------------------------------------------------- | --------- | ----------------------------------------------------------------------- |
| 1   | [[wenxi-wang-university-of-virginia]]          | CS                  | assistant | LLM code generation that can be verified, LLMs for Rust verification and mutation testing       | ~4        | Seeking PhD students for Fall 2027 (2026-11-10)                         |
| 2   | [[matthew-dwyer-university-of-virginia]]       | CS                  | full      | Evaluating LLM-generated code, LLM test oracles, testing driving agents                         | ~10       | Senior; no recruiting text                                              |
| 3   | [[wajih-ul-hassan-university-of-virginia]]     | CS/Data Science     | assistant | Threat detection and attack provenance, robustness of ML-based detectors, LLM-agent attribution | ?         | 'Currently Recruiting' on directory (2025-07); systems-security heavy   |
| 4   | [[sebastian-elbaum-university-of-virginia]]    | CS                  | full      | Benchmarking LLM-based SE techniques, runtime monitoring of robot/AV AI, AV testing             | ~7        | 'Always recruiting' (2026-11-10); robotics-heavy                        |
| 5   | [[david-evans-university-of-virginia]]         | CS                  | full      | ML privacy and poisoning, membership inference on LLMs, attack evaluation                       | ?         | Senior, well known; model-privacy leaning                               |
| 6   | [[yu-meng-university-of-virginia]]             | CS                  | assistant | LLM reasoning post-training, LLM judges, coding-agent safety benchmark                          | ~4        | Recruiting via form (2026-11-10); training-heavy                        |
| 7   | [[ferdinando-fioretto-university-of-virginia]] | CS                  | associate | Agent safety and misalignment benchmarks; mostly constrained diffusion and optimization         | ~12       | Recruiting, wants optimization/generative-model background (2026-11-10) |
| 8   | [[haiying-shen-university-of-virginia]]        | CS/SIE/ECE          | associate | LLM serving, agent deployment in cloud-edge, GPU training scheduling                            | ~9        | GRAs available (2026-11-10); systems                                    |
| 9   | [[chang-lou-university-of-virginia]]           | CS                  | assistant | Failure detection in cloud systems, runtime checkers, verifying ML frameworks                   | ?         | Hiring note says Fall 2026 (stale?)                                     |
| 10  | [[henry-kautz-university-of-virginia]]         | CS                  | full      | Tool-using agents, agentic misalignment, neuro-symbolic reasoning                               | ~4        | Very senior; Co-Director of AI Research                                 |
| 11  | [[subigya-nepal-university-of-virginia]]       | CS                  | assistant | LLM systems for mental health, chatbot safety, passive sensing                                  | ~12       | Half sensing/psychology studies                                         |
| 12  | [[xi-peng-university-of-virginia]]             | CS                  | associate | Trustworthy/interpretable vision models, LLM-agent skills, medical agents                       | ?         | New at UVA 2026; PhD openings Fall 2027 (2026-11-10)                    |
| 13  | [[yue-cheng-university-of-virginia]]           | Data Science/CS     | associate | Serverless, storage for AI, ML systems                                                          | ~9        | Openings at all levels (2026-11-10); primary dept may be Data Science   |
| 14  | [[jundong-li-university-of-virginia]]          | ECE/CS              | associate | Trustworthy/graph ML, LLM evaluation and editing                                                | ~40       | Fully funded PhD spots Fall 2027 (2026-11-10); ⚠️ primary ECE           |
| 15  | [[aidong-zhang-university-of-virginia]]        | CS/BME/Data Science | full      | LLM trustworthiness in medicine, information-seeking agents, interpretable ML                   | ~16       | 'Currently Recruiting' on directory (2025-07); model/bio heavy          |

### Unsure
| Professor | Dept | Position | Works on | Why unsure |
|---|---|---|---|---|
| [[yixin-sun-university-of-virginia]] | CS/ECE | assistant | DNSSEC, Tor, BGP security; one LLM-for-BGP paper | Network measurement, near pure networking; one LLM paper (BGP community dictionary, CoNEXT 2026); RFCScope (ASE 2025) with Wenxi Wang |
| [[chen-chen-university-of-virginia]] | CS | assistant | Mechanistic LLM knowledge editing, data selection, graph ML | LLM work but model-internals (training/editing); 'Currently Recruiting' on directory (2025-07) |
| [[yanjun-qi-university-of-virginia]] | CS | associate | Adversarial robustness of NLP (TextAttack), trustworthy AI | Good topics, but splits time with AWS (Amazon Scholar); recent output and recruiting unknown |
| [[afsaneh-doryab-university-of-virginia]] | SIE/CS | associate | Mobile sensing for health, MARL, human-AI team decisions | Sensing/behavior modeling and MARL, not building AI software; primary dept SIE |
| [[yen-ling-kuo-university-of-virginia]] | CS | assistant | Robot learning, VLA models, LLM-agent mental simulation | Mostly robotics and VLA training; one LLM-agent paper (MENSA, AAMAS 2026) |
| [[lu-feng-university-of-virginia]] | CS/SIE | associate | Safety assurance and runtime monitoring for embodied AI/CPS | Reliability of AI systems, but through formal methods on robots/cars; activity not measured (OpenAlex ambiguous) |
| [[felix-lin-university-of-virginia]] | CS | associate | On-device LLM inference, OS construction | ⚠️ Homepage says he is away at ByteDance since Fall 2025; low-level ML systems |
| [[yangfeng-ji-university-of-virginia]] | CS | associate | NLP interpretability, steering-vector auditing | Model-centric NLP; slow on OpenAlex (~3/yr, middle author) |
| [[kevin-sullivan-university-of-virginia]] | CS | associate | Software engineering, formal methods (unverified) | Could not verify research or activity (homepage certificate expired, OpenAlex ambiguous) |
| [[sarah-elder-university-of-virginia]] | CS | teaching | Vulnerability exploitability, dependency security, security testing | ⚠️ Teaching-only, usually can't advise PhDs; but software security interests match; ~2 papers/yr |

Alumni admitted here: see the alumni table below (from `data/alumni.csv`).


## Admissions
Charlottesville, Virginia. CS is in the School of Engineering and Applied Science (SEAS); all SEAS graduate programs share one central admissions office.

All facts as of 2026-11-20, Fall 2027 cycle. ⚠️ The live SEAS pages return HTTP 403 (Cloudflare) to my fetcher. I read the Wayback copies (they are **Fall 2026 pages**: [CS PhD page](https://web.archive.org/web/2026/https://engineering.virginia.edu/department/computer-science/academics/graduate-programs/phd-computer-science), [SEAS FAQ](https://web.archive.org/web/2026/https://engineering.virginia.edu/graduate-study/future-grad-students/graduate-admission/graduate-admissions-frequently-asked-questions), [cost and aid](https://web.archive.org/web/2026/https://engineering.virginia.edu/future-grads/graduate-admissions/cost-aid)). The Fall 2027 items below (deadline, no fee, no GRE) come only from search-result snippets of the live pages and are marked `unverified`.

### At a glance
- **Deadline: 2026-12-15** for the CS PhD (Fall 2027) `unverified`: the live CS PhD page snippet says "PhD: December 15, 2026". The Fall 2026 copy said December 15, 2025 ([CS PhD page, archived](https://web.archive.org/web/2026/https://engineering.virginia.edu/department/computer-science/academics/graduate-programs/phd-computer-science)). ⚠️ A SEAS "Graduate Admission" page snippet shows "Deadline for Fall 2027: January 5, 2027" for PhD ([page](https://engineering.virginia.edu/graduate-study/future-grad-students/graduate-admission)); I could not tell which program it covers. Plan for Dec 15. Late applications "may be declined without review" and lower funding odds.
- **Fee: none** ("no application fee required for 2026 admission to all our graduate programs", [FAQ, archived](https://web.archive.org/web/2026/https://engineering.virginia.edu/graduate-study/future-grad-students/graduate-admission/graduate-admissions-frequently-asked-questions)). Snippet of the Computer Engineering PhD page says no fee for Fall 2027 too `unverified` ([page](https://engineering.virginia.edu/offices-programs/computer-engineering-program/phd-computer-engineering)). No waiver needed.
- **Supervisor first? No** (committee/program decision), but the SEAS page says "Always alert faculty of interest to your application. A professor who is impressed with you is a powerful advocate." ([accordion page, archived](https://web.archive.org/web/2026/https://engineering.virginia.edu/graduate-admission-accordion)). Recommended.
- **Funding: yes, usually.** PhD students "are usually admitted with a financial aid package in the form of a First-Year Research Assistantship" covering stipend, tuition, fees and health insurance ([CS PhD page, archived](https://web.archive.org/web/2026/https://engineering.virginia.edu/department/computer-science/academics/graduate-programs/phd-computer-science)). Stipend amount and number of guaranteed years: `unknown`.

### PhD in Computer Science
- **Entry from a bachelor's:** yes; no CS bachelor's required, but a strong CS background is expected: data structures, discrete math, computer organization, a procedural language, plus a year of calculus. "Experience gained working is not considered equivalent" to courses. ([CS PhD page, archived](https://web.archive.org/web/2026/https://engineering.virginia.edu/department/computer-science/academics/graduate-programs/phd-computer-science))
- **GPA:** no minimum; "most applicants who are offered admission to our program have a GPA of at least 3.3 (out of 4.0)". CS/math grades count more than overall GPA. (same page)
- **GRE:** optional for all applicants ([SEAS FAQ, archived](https://web.archive.org/web/2026/https://engineering.virginia.edu/graduate-study/future-grad-students/graduate-admission/graduate-admissions-frequently-asked-questions)); snippet says waived/not required for 2027 `unverified`.
- **English** (SEAS FAQ, archived, Fall 2026 text): TOEFL/IELTS required if first language is not English. **iBT minimum 90 with at least 20 in each of speaking, writing, reading, listening**; IELTS 6.5 in each section; paper TOEFL 600. "It is unusual that we offer admission to an applicant with an overall TOEFL score below 90." Scores valid 2 years from test date to submission. Duolingo alone is not accepted. Official scores only after acceptance; self-reported scores suffice at application. Exemption: a 4-year degree from an "English-speaking institution" ([CS page](https://web.archive.org/web/2026/https://engineering.virginia.edu/department/computer-science/academics/graduate-programs/phd-computer-science)); whether BUET (English-medium, in Bangladesh) counts is `unknown`. How the new TOEFL 1-6 scale is converted: `unknown` (page still states 90/20).
- **Documents** ([SEAS application guide, archived](https://web.archive.org/web/2026/https://engineering.virginia.edu/graduate-admission-accordion)):
  - Personal statement: who you are, plans, research and leadership experience, hardships, "How do your research interests fit with the interests of faculty in the program?"
  - CV with degrees, GPA, all publications, research advisors' names, awards.
  - Letters of recommendation: research advisors, instructors, employers; Interfolio accepted. CS page: "letters of references should be written by faculty at a university previously attended"; CS faculty preferred, employers welcome. **Number required: `unknown`** (not stated on any page I could read).
  - Transcripts from each institution; unofficial copies are enough to review, official ones before the semester starts or by early October, "offers of admission are not binding until official transcripts and official test scores have been received". WES/translation: `unknown`.
- **Process:** "Admissions decisions are made within each program." Wait at least 4 weeks after the deadline before asking about timing ([SEAS FAQ](https://web.archive.org/web/2026/https://engineering.virginia.edu/graduate-study/future-grad-students/graduate-admission/graduate-admissions-frequently-asked-questions)). Decision and reply dates: `unknown`. Evaluation factors: CS background and projects, GPA, GRE, letters, statement, TOEFL/IELTS ([CS page](https://web.archive.org/web/2026/https://engineering.virginia.edu/department/computer-science/academics/graduate-programs/phd-computer-science)).
- **Funding:** First-Year RA package, then expected to join a group by end of first year and be paid as RA; "competitive stipend, tuition, fees, and health insurance coverage", details only in the offer. Fellowships need department nomination; "International students are considered at the same time as U.S. applicants for assistantships and fellowships" ([cost and aid, archived](https://web.archive.org/web/2026/https://engineering.virginia.edu/future-grads/graduate-admissions/cost-aid)). Aid requires full-time status and cumulative GPA 3.0.

### PhD in ECE (for [[jundong-li-university-of-virginia]])
- Jundong Li is ECE (Electrical and Computer Engineering department); which degree he takes students into (PhD in Electrical Engineering vs PhD in Computer Engineering, the latter run as a joint CS/ECE program) is `unknown`; ask him or the ECE graduate director.
- **PhD in Electrical Engineering:** "a direct pathway from your bachelor's degree to a Ph.D." ([ECE graduate page, archived 2025-10-15](https://web.archive.org/web/20251015235021/https://engineering.virginia.edu/department/electrical-and-computer-engineering/academics/electrical-engineering-graduate-programs)). Same SEAS central application, English rules and no-fee policy as above. ECE-specific deadline: `unknown` (SEAS-wide: Dec 15 for PhD in past cycles).
- **PhD in Computer Engineering:** snippet says it needs a faculty adviser in CS or ECE who agrees to provide a research assistantship, and that most admits have 24+ per TOEFL section `unverified` ([page](https://engineering.virginia.edu/offices-programs/computer-engineering-program/phd-computer-engineering)).

### Gaps for me
- **Deadline:** 2026-12-15 (Fall 2027, unverified), about 3.5 weeks away: **under 6 weeks, act first**. Possibly Jan 5, 2027 for some programs.
- **Letters:** number unknown; whether letters may arrive after the application deadline is `unknown`. Compare with my confirmed letters and when they can be submitted. Ask the office.
- **GPA:** typical admit 3.3, no minimum: compare with mine.
- **TOEFL:** the stated floor is 90 with 20 per section. The page does not state the equivalent on the new 1-6 scale, so a new-scale section score near the line is `unknown`; ask the office to confirm.
- **GRE:** optional.
- **Research:** preprints and under-review papers fit the "research readiness" criterion; list them in the CV and statement with advisor names.
- **Supervisor hurdle:** none formally; the guidance says to alert faculty. Several good matches say they are recruiting for Fall 2027 (see Faculty quick look). Missing prerequisites: check the course list (OS, PL, algorithms, calculus) against my transcript.
- **Funding:** meets my rule only if offered: "usually" RA with tuition, fees, insurance; no stated guarantee length or stipend. Confirm in the offer.

### Contacts
- Central SEAS admissions (application questions): gseasadmission@virginia.edu · +1 434 243 0209 ([CS page, archived](https://web.archive.org/web/2026/https://engineering.virginia.edu/department/computer-science/academics/graduate-programs/phd-computer-science))
- CS department (program questions): cs-office@virginia.edu (same page)
- SEAS Office of Graduate Programs: gradengineeringinfo@virginia.edu (recruiting and admissions) · +1 434 924 7991 ([cost and aid, archived](https://web.archive.org/web/2026/https://engineering.virginia.edu/future-grads/graduate-admissions/cost-aid))
- Apply: through the link on https://engineering.virginia.edu/graduate-study/future-grad-students/graduate-admission (exact portal URL `unknown`)
- Test codes: TOEFL B875 (GRE 5820)

## Skipped professors
| Professor | Dept | Why |
|---|---|---|
| Panagiotis Apostolellis | CS | teaching-only, usually can't advise PhDs |
| Christopher L. Barrett | CS | biocomplexity, network science, epidemiology |
| Nada Basit | CS | teaching-only, usually can't advise PhDs |
| Madhur Behl | CS | robotics, autonomous racing |
| Aaron Bloomfield | CS | teaching-only, usually can't advise PhDs |
| Brad Campbell | CS/ECE | low-power wireless IoT |
| Rohan Chandra | CS | robotics: multi-robot navigation, autonomous driving |
| Zezhou Cheng | CS | computer vision |
| Hadi Daneshmand | CS | deep learning theory |
| Jack Doerner | CS | theory and applied cryptography, MPC |
| Sandhya Dwarkadas | CS | computer architecture/parallelism; department chair |
| Farzad Farnoud | CS/ECE | information/coding theory, bioinformatics |
| Tom Fletcher | CS/ECE | geometric statistics, medical imaging |
| Mark Richard Floryan | CS | teaching-only, usually can't advise PhDs |
| Geoffrey C. Fox | CS | HPC and scientific ML benchmarks |
| Daniel G. Graham | CS | teaching-only, usually can't advise PhDs (ethical hacking books) |
| Thomas B. Horton | CS | teaching-only, usually can't advise PhDs |
| John R. Hott | CS | teaching-only, usually can't advise PhDs |
| Tariq Iqbal | CS | robotics: human-robot collaboration |
| Adwait Jog | CS | GPU computer architecture |
| Samira Khan | CS | computer architecture, processing in memory |
| Arohi Khargonkar | CS | teaching-only (lecturer) |
| Hyojoon Kim | CS | programmable networks (pure networking) |
| Yonghwi Kwon | CS | listed as visiting; moved to another university |
| Wei-Kai Lin | CS | theory: cryptography, ORAM, PIR |
| Madhav Marathe | CS | biocomplexity, network science, epidemiology |
| Briana Morrison | CS | teaching-only; CS education |
| N. Rich Nguyen | CS | teaching-only; bio image analysis, CS ed |
| Angela Orebaugh | CS | teaching-only; cybersecurity education |
| Raymond Pettit | CS | teaching-only; CS education |
| Upsorn Praphamontripong | CS | teaching-only, usually can't advise PhDs (software testing) |
| Kun Qian | CS | wireless sensing |
| Charles Reiss | CS | teaching-only; systems |
| Mark Sherriff | CS | teaching-only; associate chair |
| Kevin Skadron | CS | computer architecture, accelerators |
| Derrick Stone | CS | teaching-only (senior lecturer) |
| Yuan Tian | CS | listed as visiting; moved to another university |
| Ashish Venkat | CS | computer architecture and microarchitectural security |
| Anil Vullikanti | CS | randomized algorithms, network science |
| Hongning Wang | CS | listed as visiting; moved to another university |
| Chen-Yu Wei | CS | RL/online learning theory |
| David Wu | CS | listed as visiting; moved to another university; crypto |
| Xinyao Yi | CS | teaching-only; HPC performance |
| Zhe Zeng | CS | probabilistic ML, neurosymbolic models (model-centric) |
| Shangtong Zhang | CS | reinforcement learning theory |
| Miaomiao Zhang | CS/ECE | medical image analysis |
| Amanda Watson | CS/ECE | wearable sensing hardware |
| Mohammad Mahmoody | CS | theory |
| Marty Humphrey | CS | not on directory; likely not active faculty |
| Tianhao Wang | CS | Differential privacy; homepage: not recruiting PhD students for Fall 2027 (https://tianhao.wang, as of 2026-11-10) |
| Seongkook Heo | CS | HCI/haptics; likely moved to UNIST (listed as visiting at UVA; unverified mirror snippet) |
| Jack W. Davidson | CS | Compilers/binary security; only 2 papers since 2024 |
| Qizhe Cai | CS | Host network stack, OS/hardware (low-level networking) |
| Matheus Venturyne Xavier Ferreira | CS | Algorithmic economics, blockchain/auctions; ~1 paper/yr |

## Professors

```dataview
TABLE fit, status, taking_students, topics
FROM "wiki/professors"
WHERE university = this.file.link
SORT priority ASC
```

## Alumni here

```dataviewjs
const id = dv.current().file.name
let alumni = []
try { alumni = (await dv.io.csv("data/alumni.csv"))?.array() ?? [] } catch (e) {}
const rows = alumni.filter(a => a.university === id)
if (!alumni.length) dv.paragraph("No data/alumni.csv (optional; see data/alumni.example.csv).")
else if (!rows.length) dv.paragraph("No alumni here in data/alumni.csv.")
else dv.table(["Name", "Program", "Field", "Intake", "School", "Email", "Social"],
  rows.sort((a, b) => String(b.intake ?? "").localeCompare(String(a.intake ?? ""))).map(a => [a.name, a.program, a.target_program, a.intake,
    `${a.school_dept ?? ""} ${a.school_batch ?? ""}`, a.email, a.social]))
```

## Notes
