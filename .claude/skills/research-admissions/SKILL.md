---
name: research-admissions
description: Gather graduate admissions info (deadlines, fee and fee waiver, requirements, documents, process, funding, my gaps) for a batch of universities and write it on their university pages. Use when asked to "check admissions for <universities>", "get deadlines/requirements/fee waivers", or "do the next admissions batch".
---

# Research admissions

One `admissions-checker` agent per university writes that university's `## Admissions` section; you coordinate. Follow `CLAUDE.md` throughout. The finished example is the Admissions section of `wiki/universities/university-of-virginia.md` (if it is still there).

## 1. Pick the batch
- If I named universities, resolve each to its ID in `data/universities.csv` (`name`, `other_names`). Missing → ask me.
- If I said "next batch": take pages in `wiki/universities/` with `status` `researching` or `applying` and no `## Admissions` heading (`grep -L "^## Admissions" wiki/universities/*.md`), earliest likely deadline first (higher ranked first if unknown). Show me the list before launching.
- **Batch size: 4–6 universities.** Skip a university whose Admissions section is newer than ~60 days unless I ask.

## 2. Settings per university
- `programs`: from the page header, following the per-country rules in `me/profile.md`'s Target (default `[phd]`; `[phd, msc]` where the profile or I say so).
- Departments: CS always (or the profile's first department). Add another department if the page's Faculty quick look covered it and has a professor from it among good matches, or I ask.

## 3. Launch agents
Launch `admissions-checker` agents, **at most 4 at a time**, one university each, in one message so they run in parallel. Give each: university ID, programs, departments, today's date. They edit only their own university page.

## 4. Wrap-up (you)
1. Spot-check one page per batch: Admissions section present, header fields valid, sources added.
2. **`wiki/notes/admissions-overview.md`** (the one-table summary of all researched universities; create it if missing, with an intro line and the sections `## By deadline`, `## Coming up`, `## At a glance`, `## Not researched yet`). For each university in the batch, add or replace its row in `## By deadline`, keeping rows sorted by the Deadline column. Fill the columns from the university page's Admissions section and header fields: Deadline (the `deadline` field; ⚠️ if within 6 weeks), University (`[[id]]`), # (`rank_overall` from `data/universities.csv`), Other dates (funding/fellowship, waiver-request, letter, final and spring dates, info sessions), Fee, Fee waiver, GRE, Letters (count and when due / whether late is OK), Supervisor first?, Funding (guarantee, years, stipend), Notes (blockers such as GRE not taken, zero English-score margins, letter timing; blank if none). Keep cells short; never put a fact there that is not on the university page. Then:
   - add the batch's non-main dates to `## Coming up` in date order and drop dates that have passed;
   - update the lists in `## At a glance` (GRE required, fee/waiver I can get, supervisor needed, funding guaranteed);
   - remove the batch's universities from `## Not researched yet`;
   - re-mark ⚠️ on every row against today's date, and set `updated` and the "(as of …)" date in the intro.
3. `index.md`: update each university's line under `## Universities` if it changed (e.g. add "deadline YYYY-MM-DD").
4. `log.md`: `## [YYYY-MM-DD] admissions | <University>, <University>…` with one line per university.
5. Run `python3 scripts/check.py`; fix every ERROR.
6. Reply with a table sorted by deadline: University · Deadline · Fee · Waiver · Supervisor first? · Funding · Top gap. **Put deadlines under 6 weeks away and fee-waiver deadlines first**, then emails worth sending to departments. Then offer the next batch.
7. After 2–3 batches, suggest a fresh session; the pages carry everything.
