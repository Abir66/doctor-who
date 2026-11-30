---
updated:
---
# Profile

Agents read this before every fit assessment. Full CV entries are in [[cv]]. Research details are in `me/work/`, one page per work (copy `me/work/_example.md`).

Replace every *italic hint* with your own facts. Delete lines that don't apply.

## Target

- Cycle: *e.g. Fall 2028 (applications due late 2027 / early 2028)*
- Degree: *e.g. PhD only; or PhD, plus MSc at universities I pick (their pages say `programs: [phd, msc]`)*
- Regions: *e.g. US and Canada only (`data/universities.csv` covers the US/Canada universities in CSRankings)*
- Programs per country: *e.g. "Canada: always both PhD and thesis-based MSc, `programs: [phd, msc]`"; "US: PhD unless I name a university for MSc"*
- Departments: *default is CS only (CS, CSE, School of Computing, the CS side of EECS). Add others to cover them by default, e.g. "CS, plus ECE". For one session, just say "include ECE".* Always note which department a professor is in.

## Shared background

Sets the `shared_background` field on professor pages and in lab checks. A person has a shared background with me if they are from my home country or studied at one of my undergrad schools. `yes` only with evidence (stated on a page, or a degree listed there), never from a name.

- Home country: *e.g. Brazil*
- Undergrad school(s): *e.g. University of São Paulo (USP)*
- Other universities in my country (evidence of the home country): *e.g. UNICAMP, UFRJ*
- Alumni list: *what `data/alumni.csv` holds, e.g. "graduates of my school admitted to grad programs abroad", or "none"*

## Education

- *Degree, school, dates, GPA, honors.*

## Research interests

**Theme:** *one or two sentences on the kind of research you want to do, and the kind you don't.*

**Angles** (examples are illustrations, not limits):

1. **Angle name:** *what it covers, with a few examples.*
2. **...**
3. **Maybe:** *areas you'd consider but don't lead with.*

**Not interested in:** *areas far from you. Used to stop early on clear misses, never to filter borderline ones.*

**Rules for agents:**

- Use this section to *rank*, never to *filter*. Search widely.
- A strong match on the theme counts even if it fits no angle.
- Flag surprising good fits outside these angles instead of skipping them.

## Research experience

<!-- One line per work, linking its page in me/work/. If it was team work, agents describe it as "we" and never split credit (see each page's Credit section). -->

- **Work title:** *what it is, status (preprint, under review, accepted), your role.* → `me/work/<work-id>.md`

## Industry experience

- *Company, role, dates, one line on what you did.*

## Other background

<!-- Competitions, CTFs, open source, teaching. Say how deep it is, so agents don't oversell it, and which fits it supports. -->

## Skills

- *Languages, frameworks, tools.*

## Test scores

- *English test with section scores, date, valid until. GRE taken or not.*

## Recommendation letters

<!-- Who agreed, and from when they can submit. Admissions checks compare this with each program's letter count and deadline. Contact details go in me/contacts.md (not in git). -->

- *e.g. 3 confirmed (thesis supervisor, two instructors), all available before YYYY-MM-DD.*

## Constraints and preferences

- **Funding:** *e.g. full funding required (tuition + stipend); an unfunded offer counts as a rejection.*
- **Applicant status:** *e.g. international applicant (matters for fee waivers and funding).*
- **Location:** *e.g. doesn't matter; fit and funding decide.*
- **Professor preferences** (bonuses for ranking, never filters): *e.g. `shared_background: yes` gets a bonus. Assistant professors get a small bonus. Warn me about teaching-only faculty, who often can't advise PhDs.*
- **Ranking range** (CSRankings overall): *e.g. mostly 30–100, plus 1–2 reaches. Used only for open suggestions and to label a school as a reach.*
