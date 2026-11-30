---
name: setup
description: First-time setup of this wiki - check tools, clear the example data, build my profile, optional alumni list, Obsidian, then suggest first prompts. Use when asked to "set me up", "start from scratch", "first-time setup", or "/setup".
---

# Setup

Walk me through getting a clean, working wiki. One step at a time; tell me what you found, ask where a choice is mine, then move on. Follow `CLAUDE.md` throughout.

**Safe to run again.** Each step checks first and skips what is already done. Never delete or overwrite anything in `me/` or `data/` without asking me, and never run `reset.py` without my yes.

## 1. Tools
Check each with `command -v` (and `--version` where cheap):
- `python3` (required; standard library only)
- `curl` and `pdftotext` (the paper reader; `pdftotext` is part of poppler)
- `duckdb` (optional; a short Python script does the same job)

Report in one short list: found / missing. For anything missing, give the install command for my system: macOS `brew install poppler` / `brew install duckdb`; Debian/Ubuntu `sudo apt install poppler-utils curl python3`; DuckDB elsewhere from https://duckdb.org. Don't install anything yourself. Missing `pdftotext` only means paper notes are written from abstracts; say so and go on.

## 2. Example data
Check whether the example is still there: `log.md` has the `setup | Example data added` entry, or `wiki/` has pages. If `wiki/` and `raw/` are already empty, say so and skip.
Otherwise tell me what it is in 2–3 lines: counts per folder (`find wiki raw -type f ! -name .gitkeep`), that it is one applicant's finished work (a university quick look and admissions, professor pages, paper notes, topics), and that its fit judgments are relative to their profile, not mine. Suggest opening it in Obsidian first (step 6) if I want to see what finished work looks like.
Then ask: **"Delete the example now? (`python3 scripts/reset.py --yes`: empties `wiki/` and `raw/`, resets `index.md` and `log.md`; never touches `me/`, `data/`, `templates/`, `scripts/`)"**. Run it only on a clear yes. On no, leave it; I can run it later.

## 3. Profile
Check `me/profile.md`: still the template (italic `*e.g. ...*` hints, empty `updated:`) or filled in?
- Template: run the `build-profile` skill now (`.claude/skills/build-profile/SKILL.md`) if I have time; it takes a CV, links or a short interview. Otherwise tell me to say "build my profile" later, and that every fit judgment depends on it.
- Filled in: say so; offer "update my profile" and move on.

## 4. Alumni (optional)
Ask whether I have a list of people from my school or network who went to grad school abroad. If not, skip: alumni counts just stay empty.
If yes:
1. Explain `data/alumni.csv` in a few lines: one row per person and admission; columns `id,name,university,university_name,state,program,target_program,intake,school_batch,school_dept,email,social` (see `data/README.md` and `data/alumni.example.csv`); git-ignored because it holds other people's contacts.
2. Take what I give you: a pasted list, or a file I point to (CSV, spreadsheet export, Markdown). Read it; don't guess at columns. If a column's meaning is unclear, ask.
3. Convert row by row:
   - `id`: `firstname-lastname-<school_batch>` slug; a repeated ID gets `-2`.
   - `university`: look up `university_name` in `data/universities.csv` `name` and `other_names`. **Blank if not found**; never invent an ID. List the names you couldn't match and ask whether any is a spelling of a listed university; if I confirm, add that spelling to its `other_names` (separated by `; `).
   - `university_name`: as the source wrote it. Other columns as given; blank if missing.
4. If `data/alumni.csv` exists already, show how many rows are new or changed and ask before writing; never drop existing rows silently.
5. Write it with Python's `csv` module, then show counts: rows, matched to an ID, left blank.
6. Fill in "Alumni list" in `me/profile.md`'s Shared background (ask first, as for any `me/` edit).

## 5. Alumni department code
`tracker.md` and `views/universities.md` each have `const dept = "CSE"`: the `school_dept` value counted as "my department" in the alumni tables. If I have an alumni list, ask for my department's code as it appears there (show the distinct `school_dept` values) and replace `"CSE"` in both files. If not, explain it in one line and leave it.

## 6. Regions and rankings (optional)
Ask which countries I'm targeting, if the profile doesn't say. `data/universities.csv` covers only the US and Canada (CSRankings). For other countries: the research skills still work, but such universities have no row, so tell me to ask before you add one (see `CLAUDE.md`, never invent an ID); widening `ALLOWED_COUNTRIES` in `scripts/refresh_csrankings.py` is the bigger fix and is my call.
If I want fresh rankings, suggest `python3 scripts/refresh_csrankings.py` (downloads CSRankings data; `--dry-run` first to see the changes). Run it only if I say so.

## 7. Obsidian
Tell me: install Obsidian (https://obsidian.md), "Open folder as vault" on this folder, trust the author and **enable community plugins** when asked. Dataview and CSV Lite are already in `.obsidian/plugins/`, with Dataview's JavaScript queries on. Start at `tracker.md`; `views/` has sortable tables of universities, alumni and areas.

## 8. Check and next steps
1. Run `python3 scripts/check.py`; fix every ERROR (warnings: report them).
2. `log.md`: `## [YYYY-MM-DD] setup | First-time setup` with one line on what was done (reset, profile, alumni rows).
3. Reply with a short summary (tools, what was reset, what's still to do) and 3–4 first prompts, filled in from my profile where you can:
   ```
   research <a university from my target range>
   research Prof <name> at <university>
   check admissions for <2-3 universities>
   who works on <one of my angles> and is recruiting?
   ```
