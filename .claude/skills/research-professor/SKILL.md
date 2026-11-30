---
name: research-professor
description: Research a professor (or a lab, via its lead professor) end to end - quick look, details, paper summaries, lab check, fit and email pointers - and write their page in wiki/professors/. Use when asked to "research Prof X", "look into <lab>", "check Prof X again", or to go deep on professors picked from a university's quick-look list.
---

# Research a professor

You are the orchestrator. You judge; the helper agents fetch and summarize. Steps go cheap → expensive, and you stop early when the professor is far from me. Follow `CLAUDE.md` throughout (IDs, citing, dating, index, log, check).

**Before anything:** grep `index.md` for the names involved (never read it whole) and read `me/profile.md` (especially "Research interests" and "Rules for agents"). Resolve the university to its ID in `data/universities.csv`. Professor page ID: `firstname-lastname-<university-id>`.

If a page already exists, go to **Running it again** at the bottom.

**Keep this session small.** Do at most 2–3 professors per session; if I give more, do the first 3 and give me a ready-to-paste prompt for the rest to run after `/clear`. Don't read paper notes or long raw pages into this session: the helpers' short replies are enough. If you hand any other work (Step 2 details, writing a page) to a `general-purpose` agent, launch it with `model: "sonnet"`.

## Step 1: Quick look (cheap)
Launch one `prof-triage` agent for this professor (skip if a fresh quick look came from `research-university`). From its JSON, decide:

- **go:** their research touches anything in my profile: the theme, any angle, or the "Maybe" list, even partly. Interests rank, they never filter.
- **unsure:** half in, half out (e.g. half networking, half security); or a "Maybe" area only; or too little information to tell; or a strong fit with a warning (teaching-only, emeritus, moving, no papers in 2+ years). **Ask me** in one short question with a 2–3 line reason, and wait.
- **stop:** their work is far from *everything* in my profile (for a software/AI profile, e.g. pure networking, bioinformatics, pure algorithms theory, circuits; these are examples, not a list). Write a **short page**: header fields filled from the quick look, `fit: low`, `status: found`, the Summary, and a **Quick look** section with the dated verdict and reason. Leave the other sections out. Then do the wrap-up and stop.

If I said "research fully" or "go deep anyway", skip the stop.

## Step 2: Details (medium)
Do this yourself, with WebFetch/WebSearch:
- Their homepage, CV, lab page, and any "prospective students", "join us" or FAQ page.
- **Position:** title, tenure track or teaching-only, since when, departments (note courtesy appointments), email, where they studied.
- **Shared background** (as defined in `me/profile.md`): `yes` only with evidence (stated, or a degree from my home country or my undergrad school). Never from a name. Otherwise `unknown`.
- **What they want from students:** skills they ask for or like (CTFs, competitive programming, systems/dev experience, math background, publications), and **hard requirements** (must have X, GRE required, only funded through Y). Quote and cite.
- **Recruiting:** "taking students" statements, with dates. Save that text to `raw/YYYY-MM-DD-<prof-id>-recruiting.md`, because these pages change.

## Step 3 + Step 4: Papers and lab check (expensive, in parallel)
**Pick 5–8 papers** from the quick look's recent list (last ~3 years), in this order of preference: closest to my interests first, then papers where the professor is last (senior) author since those show their own lab's direction, then a mix of their threads rather than one topic. Include at least one of the newest. Give each a `paper_id`: `<first-author-lastname><year>-<2-4-title-words>`. Skip ones already in `wiki/papers/` (just link them).

In **one message**, launch:
- one `lab-checker` agent (name, page ID, university ID, homepage, lab URL), and
- one `paper-reader` agent per paper (title, year, venue, URL if known, `paper_id`, professor page ID).

Each `paper-reader` replies with one short line (or `exists: <id>` / `not found: <why>`); don't open the notes to check them.

When all papers and the lab check are back: for each paper note, fill its `topics` field (create topic pages only for new topics, per `CLAUDE.md`). If a paper wasn't found, list it under Papers as a plain line with its DBLP link.

## Step 5: Fit and email pointers (you)
- **Fit** against `me/profile.md`: overlaps, gaps, hard requirements I lack, then:
  - bonuses from the profile's "Professor preferences" (e.g. `shared_background: yes`)
  - small bonus, unless the profile says otherwise: assistant professor (needs students, more time per student); note the tenure risk only if there's evidence (e.g. tenure review this year, moving)
  - warnings: teaching-only (usually can't advise PhDs; check), emeritus, inactive, not taking students, red flags from the lab check
  - Where the university's `programs` include `msc`: say whether they supervise PhD, thesis MSc, or both.
- Set `fit` (`high`/`medium`/`low`) and `priority` (1 = high fit and not ruled out by recruiting; 2 = medium, or high with a warning; 3 = the rest).
- **Email pointers:** set `email_type`.
  - `specific`: 1–3 hooks, each naming one of their papers and one fact from a `me/work/` page or my industry or other background in the profile, and how they connect. Describe team work as "we".
  - `generic`: nothing of mine connects directly. Name 1–2 of their papers I could honestly say interest me, and in one line why each fits my profile's interests.
  - Pointers only; draft an email only when I ask.

## Write the page
Copy `templates/professor.md` to `wiki/professors/<prof-id>.md` and fill every section; set `status: researched`, `papers_per_year` (rough average over the last 3 years, whole number), `homepage`, `scholar`, `dblp` (if known), `email`, `sources` (every URL used), `updated`.

**Papers** section: one collapsible box per paper note, newest first:
```
> [!paper]- <Title> (<Venue> <Year>)
> ![[<paper-id>]]
```

## Wrap-up
1. `index.md`: one line per new page under the right heading: professors `- [[id]]: one line (fit, status)`, papers `- [[paper-id]]: one line`.
2. Append to `log.md`: `## [YYYY-MM-DD] research | <Prof name>` and one line on the result.
3. Run `python3 scripts/check.py`; fix every ERROR.
4. Tell me in a few plain lines: the verdict, fit, the 1–2 biggest reasons, email type, and anything I must decide or check.

## Running it again
When the page exists, update only what changed and keep everything else (old summaries included):
- Re-check the quick look: position, moved, still active.
- Recruiting: fetch again; add new dated lines, keep old ones.
- Papers: list papers newer than the page's `updated` date; run only new relevant ones through Step 3 (`paper-reader`), and add their boxes at the top of Papers.
- Lab: run `lab-checker` again only if the last lab check is older than ~90 days or I ask.
- Revisit Fit and Email pointers only if something above changed.
- A **stopped** page (`fit: low`, no Papers section): tell me it was stopped and why, and ask whether to go deep anyway.
- Bump `updated`, log the refresh, run `check.py`.
