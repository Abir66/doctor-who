# Doctor Who?

A Claude Code (or Codex) + Obsidian setup that researches CS PhD supervisors for you (plus other departments such as ECE, IST) and keeps what it finds in a Markdown wiki you can browse in Obsidian.

## Why

I built this for my own PhD search. Going through faculty lists by hand, reading papers and checking each lab took weeks. With this setup,

- Goes through a university's faculty list to find potential's supervisors and gives a shortlist according to your profile, fit and preferences
- Dive deeper into a professor's profile. Find their recruiting recuritements, simplified summaries of their recent papers, or any other relevant info in the internet, fit with my profile, pointers for emails
- Find information about a universities admission process - deadlines, GRE/TOEFL requirements, funding, fee waivers etc

This skills and workflows were mainly made for my use cases. Change as you please accoring to you requirements.

## What it does

**Setup:**

| Skill              | What it does                                                                                                                                             |
| ------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `/setup`         | First-time setup: checks your tools, clears the example data, builds your profile, imports an alumni list if you have one.                               |
| `/build-profile` | Turns your CV (and links, papers, or a short interview) into `me/profile.md`, `me/cv.md` and `me/work/`. Every fit judgment is made against these. |

Build you profile with as much details as possible. Your education, results, tests, competitions, interests, projects, research or professional experiece or anything - as much details as you can about these. Give it pdfs of your papers, thesis, preprints, resume etc. Mention your interests and what kind of direction you are looking for phd clearly so that the agents can find better fit. You do not have to do it in one shot. You can always update.

**Research (every day):**

| Skill                    | What it does                                                                                                                                                                                       |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `/research-university` | Quick look at every professor in a university's departments, then a ranked list on the university page: good matches, unsure, skipped (with reasons).                                              |
| `/research-professor`  | Deep research on one or a few professors: recruiting status, 5–8 recent papers in plain words, a lab check (students, where alumni went, warning signs), fit, and pointers for an outreach email. |
| `/research-admissions` | Deadlines, fee and fee waiver, tests, letters, whether you need a supervisor first, and funding, for a batch of universities.                                                                      |

Every claim gets a source URL, and facts that go stale (recruiting, lab members, deadlines) are dated.

## Requirements

- [Claude Code](https://claude.com/claude-code) (recommended) or Codex
- Python 3 (standard library only)
- `curl` and `pdftotext` for reading papers (`brew install poppler` on macOS, `apt install poppler-utils` on Linux)
- [Obsidian](https://obsidian.md) to browse the wiki. with dataview and csv-lite extension
- [DuckDB](https://duckdb.org), optional, for bigger queries over the CSVs

## Setup

**1. Clone and start Claude Code.**

```sh
git clone https://github.com/Abir66/doctor-who.git
cd doctor-who
claude
```

**2. (Optional) Look at the example first.** Open the folder as an Obsidian vault. It ships with a worked example: University of Virginia, 25 professor pages, 20 paper notes. Its fit judgments are against someone else's profile, not yours.

**3. Run setup.**

```
/setup
```

It checks your tools, asks before clearing the example, builds your profile, and helps with an optional alumni list. Safe to run again.

**4. Keep your profile current.** Setup builds it the first time. Run `/build-profile` again whenever something changes:

```
/build-profile ~/Documents/cv.pdf
/build-profile I got my GRE score back: 325. Also add my new workshop paper.
```

The better your profile, the better the rankings. It asks before overwriting anything.

<!-- <details>
<summary>Setting up by hand instead</summary>

1. Clear the example: `python3 scripts/reset.py` (lists what it deletes and asks y/N; `--yes` skips the question). It empties `wiki/` and `raw/` and resets `index.md` and `log.md`. It never touches `data/`, `me/`, `templates/` or `scripts/`.
2. Fill in `me/profile.md`: target cycle, regions, departments, interests (and what you're *not* interested in), scores, funding needs. Replace every italic hint.
3. Fill in `me/cv.md`, and one page per research work in `me/work/` (copy `_example.md`). Email pointers take facts only from these, so be exact.
4. Optional: save a list of people from your school or network who went to grad school as `data/alumni.csv` (format in `data/alumni.example.csv`). Without it, alumni columns are just empty.
5. Open the folder as an Obsidian vault, trust it, and enable community plugins. Dataview and CSV Lite are included.
6. Run `python3 scripts/check.py`.

</details> -->

## Usage

A typical search goes university → professors → admissions.

**1. Look at a university.** CS departments only by default. Name other departments to include them:

```
/research-university Virginia Tech
/research-university Virginia Tech CS and IST
/research-university University of Toronto, include ECE
```

The university page gets a ranked list of professors. It also lists the related departments it did *not* cover (ECE, iSchool/IST, Data Science...) with links, so you can add one later with "include ECE". To always include a department, add it to Departments in `me/profile.md`.

**2. Go deep on the best matches.** Pick 2–3 from the good-match list. The university run ends with a ready-to-paste command:

```
/research-professor Deep research, reusing the quick look from virginia-tech (skip Step 1): jane-doe-virginia-tech, john-roe-virginia-tech
/research-professor Jane Doe at Purdue
```

Do not research a whole bunch of professor in one go. it fills up the context quickly and costs you more tokens. Go with 2-3 professors in one session.

**3. Check admissions**

```
/research-admissions Purdue
/research-admissions Virginia Tech, University of Toronto
```

**4. Ask, compare, write.**

```
who works on fuzzing and is recruiting?
compare jane-doe-virginia-tech and john-roe-purdue-university
draft an email to Prof Jane Doe
lint the wiki
```

For drafting email give it some examples or templates to follow first. I excluded this from the repo because everyones email should be different and personal. But after a few rounds you can tell claude to create a skill for email writing for you.

**5. Track it in Obsidian.** `views/` has sortable tables of all universities, alumni and research areas.

**In Codex:** `AGENTS.md` and `.agents` are symlinks to `CLAUDE.md` and `.claude`, so Codex gets the same instructions and skills. Ask in plain words ("research Virginia Tech CS and IST") or name the skill. (I haven't tested with codex)

<!-- ## Scripts

```sh
python3 scripts/check.py                                  # check IDs, links and header fields agree
python3 scripts/rank.py                                   # recompute scores and ranks
python3 scripts/refresh_csrankings.py                     # download fresh CSRankings data, re-rank
python3 scripts/refresh_csrankings.py --end-year 2027 --dry-run   # move the window, report only
python3 scripts/reset.py                                  # delete the example pages
``` -->

## Tips and caveats

- **Agents can be wrong.** They may misread pages, mix up people with the same name, or miss recent moves. Every claim has a source; check the ones you act on (recruiting status, requirements, deadlines) before you email anyone or pay a fee. I have found it to be mostly accurate. But use at your own risk.
- **Fit is only as good as your profile.** A vague profile gives vague rankings. Interests rank professors, they never filter them out, so borderline ones stay visible. BUILD YOUR PROFILE WITH AS MUCH DETAILS AS YOU CAN.
- **Privacy.** Other people's contact details stay in `data/alumni.csv` and `data/lab_people.csv`, both git-ignored. Your own phone, email and references go in `me/contacts.md`, also git-ignored, as are paper PDFs in `raw/papers/`. Your profile, CV and wiki pages are *not* ignored, so think before pushing your fork somewhere public.
- **Cost and time.** A university quick look launches several triage agents. Deep research on one professor launches 5–8 paper readers plus a lab check. That adds up. The skills keep sessions small (2–3 professors each) and tell you when to start a fresh one, and the helper agents run on Sonnet to keep cost down. However this still costs a lot of token. I used claude max so didn't feel that much effect. But pro users may run out of usage sooner. Keep sessions small.

## What it looks like

|                                                                            |                                                                      |
| -------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| ![University page with ranked professors](docs/screenshots/university.png) |                                                                      |
| University page: ranked quick look of professors                           | Professor page: research, recruiting, lab check, fit, email pointers |
| ![Paper note](docs/screenshots/paper.png)                                  | ![Admissions section](docs/screenshots/admissions.png)               |
| Paper note: abstract and plain-words summary                               | Admissions: deadlines, fees, waivers, requirements, funding          |

## Contributing

Found a bug, or made a skill or workflow work better for your search? Issues and pull requests are welcome.

If this helps your PhD search, a ⭐ on the repo helps others find it. Good luck with your applications!

## Credits

- University and area data come from [CSRankings](https://csrankings.org) by Emery Berger, licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). The files in `data/` built from it fall under its terms, not this repo's MIT license.
- Publication counts and recent paper lists come from [OpenAlex](https://openalex.org). Papers are found through [DBLP](https://dblp.org), [Semantic Scholar](https://www.semanticscholar.org) and [arXiv](https://arxiv.org).
- The Obsidian views use the [Dataview](https://github.com/blacksmithgu/obsidian-dataview) and CSV Lite plugins.

## License

MIT for the code, skills and docs (see `LICENSE`). The CSRankings-derived data keeps its own license, above.
