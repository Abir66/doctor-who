# PhD supervisor wiki

A personal research wiki for one PhD application cycle (the cycle, regions and departments are in `me/profile.md`). Agents research professors and universities, assess fit against my background, and help plan outreach. Lists are CSV files, notes are Markdown pages; Obsidian (with Dataview) is only the viewer.

## Layout

| Path | What lives there | Who writes it |
|---|---|---|
| `me/profile.md` | My background, interests, constraints. The basis of every fit assessment. | Me (agents may suggest edits, never make them silently) |
| `me/cv.md` | Every CV entry in full, including hidden ones. The source for the LaTeX CV. | Me (agents may suggest edits) |
| `me/work/` | One page per research work: problem, method, results, status, credit, talking points (format: `_example.md`). Outreach emails draw on these. | Me (agents may suggest edits) |
| `me/contacts.md` | My phone/email and references' contact details. Not in git. | Me |
| `data/` | The lists: `universities.csv`, `university_area_counts.csv`, `areas.csv`, and the optional private `alumni.csv`, `lab_people.csv`. Column meanings are in `data/README.md`. | Scripts; agents only for `other_names`, new spellings and `lab_people.csv` |
| `scripts/` | `rank.py`, `refresh_csrankings.py`, `check.py` (see below); `reset.py` deletes the example pages for a clean start | Me |
| `raw/` | Unedited source material: saved faculty pages, abstracts, emails. Immutable once saved. Paper PDFs go in `raw/papers/<paper-id>.pdf` (not in git). | Agents and me |
| `wiki/professors/` | One page per professor, including outreach history | Agents |
| `wiki/papers/` | One note per paper: details, the abstract word for word, a plain-words summary. Professor pages show them in collapsible boxes. | Agents |
| `wiki/universities/` | A page only for universities I am researching or applying to | Agents |
| `wiki/topics/` | One page per research topic | Agents |
| `wiki/notes/` | Answers to questions worth keeping: comparisons, shortlists, strategy | Agents |
| `templates/` | Page templates. Copy, never edit in place. | Me |
| `index.md` | Catalog: one line per wiki page | Agents |
| `log.md` | Append-only record of what changed | Agents |
| `tracker.md` | Live Dataview tables over pages and CSVs | Me |
| `views/` | Browsing pages over the CSVs (universities, alumni, areas); `_table.js` draws their tables | Me |
| `.claude/skills/` | `research-professor`, `research-university`, `research-admissions`: the step-by-step research jobs; `setup` (first-time setup) and `build-profile` (writes `me/` from a CV and questions) | Me |
| `.claude/agents/` | Helpers the skills launch: `prof-triage` (quick look), `paper-reader` (one paper note), `lab-checker` (lab background), `admissions-checker` (one university's admissions) | Me |

## One name for everything

Each thing has exactly one official ID, and every file, link and header field uses it.

- **University**: the `id` column of `data/universities.csv` (e.g. `university-of-illinois-at-urbana-champaign`). To turn any written name ("UIUC", "Univ. of Illinois") into the ID, look it up in `name` and `other_names`. If a new spelling turns up, add it to that university's `other_names` (separated by `; `). Never invent a university ID; if a university is truly missing, ask me.
- **Area**: the `id` column of `data/areas.csv` (e.g. `machine_learning`). The only allowed area names anywhere.
- **Topic**: the topic page's file name (e.g. `federated-learning`). Before creating a topic, check existing topic pages' names and `other_names`. Every topic names its parent `area`.
- **Professor**: the page's file name, `firstname-lastname-<university-id>.md`. The name never changes, even if they move. The `university` header field is what counts; on a move, update that field and add the old university ID to `other_names`.
- **Alumnus**: the `id` column of `data/alumni.csv` (optional: people from my school or network, see `me/profile.md`).
- **Paper**: the note's file name, `<first-author-lastname><year>-<2-4-title-words>` (e.g. `xia2024-fuzz4all`). One note per paper, however many professors wrote it; its `professors` field lists them all.

## Rules

1. **Search `index.md` first, never read it whole.** It is large (one line per page). Grep it for the names, IDs or words you need (`grep -i "kapravelos\|supply chain" index.md`) to find existing pages before searching or creating anything. When adding lines, insert them under the right `## ` heading without loading the whole file.
2. **Never duplicate.** Before creating a page, check `index.md`, file names and `other_names`. If a page exists, update it.
3. **Read `me/profile.md` before any fit assessment.** Fit is always relative to it. Follow its "Rules for agents": interests rank, they never filter. For emails, take facts from `me/work/` and describe all research as team work ("we").
4. **Cite everything.** Every factual claim (recent papers, funding, "taking students", lab size, moved institutions) needs a source URL in the page's `sources` list or inline. If you could not verify something, write `unknown`, never a guess.
5. **Date volatile facts.** Recruiting status, lab members, and deadlines go stale. Write them as `(as of YYYY-MM-DD)`.
6. **Link generously.** Use `[[id]]` for every professor, university and topic mentioned. Topic and university pages list their professors automatically from the professors' header fields, so set `university` and `topics` on the professor page; do not keep hand-written lists in sync.
7. **Use the header fields exactly** as in the templates. Do not invent new fields; propose them to me instead.
8. **Never hand-edit computed data.** Scores and ranks come from `scripts/rank.py`; counts from `scripts/refresh_csrankings.py`.
9. **People's contact details stay in `data/`.** Alumni in `data/alumni.csv`, lab members in `data/lab_people.csv` (neither is in git; both optional). Refer to them by name in pages; never copy their email or social links into a page.
10. **Run `python3 scripts/check.py` at the end of every task** that changed `data/` or `wiki/`, and fix every ERROR.
11. **Keep `index.md` and `log.md` current** as part of every task, not as an afterthought.

## Header field values

Professor pages:
- `fit`: `high` | `medium` | `low` | `unassessed`
- `status`: `found` → `researched` → `contacted` → `replied` → `applied` | `dropped`
- `taking_students`: `yes` | `no` | `unknown` (always with a dated source when not `unknown`)
- `priority`: `1` (top) to `3`
- `university`: `"[[<university-id>]]"`; `topics`: `["[[topic-id]]", ...]`
- `position`: `assistant` | `associate` | `full` | `teaching` | `research` | `emeritus` | `other` | `unknown`
- `shared_background`: `yes` | `no` | `unknown` (same home country or undergrad school as me, per `me/profile.md`'s "Shared background"; `yes` only with evidence, never from a name)
- `email_type`: `specific` | `generic` | `unassessed`
- `papers_per_year`: rough average over the last 3 years (OpenAlex counts); only shows whether they are active
- A stopped professor (quick look only): `fit: low`, `status: found`

Paper notes:
- `full_text_read`: `yes` | `no`
- `professors`: `["[[prof-id]]", ...]`; `topics` as on professor pages

University pages:
- `status`: `researching` → `applying` → `applied` → `admitted` | `rejected` | `dropped`
- `programs`: `[phd]` or `[phd, msc]` (per-country rules are in `me/profile.md`'s Target)
- `deadline`: earliest deadline that matters to me (often the funding deadline), `YYYY-MM-DD`
- `fee_waiver`: `yes` (an applicant like me, per `me/profile.md`, can get one) | `no` | `unknown`
- `needs_supervisor`: `yes` (must have one before/at admission) | `recommended` (contact profs, not required) | `no` | `unknown`

All pages: `updated`: date of last edit, `YYYY-MM-DD`.

## Other file names

- Raw sources: `YYYY-MM-DD-short-description.md` (or original extension)
- Notes: `YYYY-MM-DD-short-description.md`

## Answering from the data

The CSVs can be joined like database tables. For anything beyond a quick grep, use DuckDB (`duckdb -c "select ... from 'data/universities.csv' u join 'data/alumni.csv' a on a.university = u.id"`) or a short Python script. Join on the IDs, never on written names.

## Operations

### Setup ("set me up", "start from scratch", "first-time setup")
Follow `.claude/skills/setup/SKILL.md`: check tools, clear the example data (after asking), build the profile, optional alumni list, Obsidian, `check.py`, first prompts.

### Build or update my profile ("build my profile", "update my profile", "here is my CV")
Follow `.claude/skills/build-profile/SKILL.md`: from a CV, links or a short interview, write `me/profile.md`, `me/cv.md` and `me/work/`; ask before changing anything already there.

### Research a professor or lab ("research Prof X", "look into <lab>")
Follow `.claude/skills/research-professor/SKILL.md`: quick look → stop early if far from me → details → papers and lab check in parallel → fit and email pointers.

### Research a university ("research University Y")
Follow `.claude/skills/research-university/SKILL.md`: quick look at every professor in my departments (CS only unless `me/profile.md` or I add more, e.g. "include ECE"), a ranked list on the university page with the departments not covered, then I pick who gets deep research.

### Admissions ("check admissions for University Y", "next admissions batch")
Follow `.claude/skills/research-admissions/SKILL.md`: batches of 4–6 universities, one `admissions-checker` agent each, writing the `## Admissions` section and header fields on the university page.

### Query ("who works on X and is recruiting?", "compare A and B")
1. Answer from the wiki and data first (grep `index.md`, header fields, CSVs, then pages).
2. Go to the web only for gaps or stale facts, and ingest what you find.
3. If the answer is worth keeping (a shortlist, a comparison, a strategy), save it to `wiki/notes/` and link it from `index.md`.

### Lint ("lint the wiki")
Run `check.py`, then also look for what it cannot see, and report before fixing with my approval:
- duplicate pages for the same person under different names
- claims with no source
- volatile facts older than 60 days
- orphan pages nothing links to

### Outreach ("draft an email to Prof X")
Read the professor page and `me/profile.md`. Reference one or two specific recent papers and connect them to my concrete experience. Keep it under 200 words. Save the draft in the professor page's Outreach section, never send anything.

### Refresh rankings ("update the rankings")
Run `python3 scripts/refresh_csrankings.py` (add `--end-year` to move the window), report new universities and ones that dropped out, then run `check.py`.
