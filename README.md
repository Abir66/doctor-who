# doctor-who

A Claude Code (or Codex) setup that researches CS PhD supervisors for you (other departments such as ECE on request) and keeps what it finds in a Markdown wiki you can browse in Obsidian.

## Why

I built this for my own PhD search. Going through faculty lists by hand, reading papers and checking each lab took weeks. With this setup, agents do the first pass over a whole department, read the papers of the professors worth a closer look, check their labs, and write it all down against my profile. Finding and vetting supervisors got much faster.

I'm sharing it so you can start your own search without building the harness first.

## What it does

- **Research a university.** A quick look at every professor in your departments, then a ranked list on the university page: good matches, unsure, skipped (with reasons). You pick who gets deep research. CS only by default; it lists the other relevant departments it skipped (ECE, iSchool, Data Science...) with their faculty-list URLs, so you can say "include ECE" for one session or add it to `me/profile.md`'s Departments for good.
- **Set you up.** "set me up" checks your tools, clears the example, builds your profile from your CV, and converts an alumni list if you have one.
- **Research a professor.** Position, recruiting statements, what they want from students, 5–8 recent papers summarized in plain words, a background check on the lab (students, where alumni went, warning signs), a fit assessment, and pointers for an outreach email.
- **Check admissions.** Deadlines, application fee and fee waiver, tests, letters, whether you need a supervisor first, and funding, for a batch of universities. A summary table goes in `wiki/notes/admissions-overview.md`.
- **Answer questions** from the wiki and the CSV lists ("who works on X and is recruiting?"), and save the useful answers as notes.
- **Draft outreach emails** into the professor's page. Nothing is ever sent.

Everything is judged against your `me/profile.md`. Every claim gets a source URL, and facts that go stale (recruiting, lab members, deadlines) are dated.

## Requirements

- [Claude Code](https://claude.com/claude-code) (recommended) or Codex
- Python 3 (standard library only, nothing to install)
- `curl` and `pdftotext` (part of poppler; `brew install poppler` on macOS) for the paper reader. If a paper's text can't be read, its note is written from the abstract and says so.
- [Obsidian](https://obsidian.md) to browse the wiki. Optional, but the tables and dashboards need it.
- [DuckDB](https://duckdb.org) is optional. Agents use it for bigger queries over the CSVs; a short Python script does the same job.

## Setup

**Fast path:** clone the repo, start Claude Code (or Codex) in it, and say `set me up` (or `/setup`). It checks your tools, shows you the example and asks before deleting it, builds your profile from your CV (`build my profile`), helps with an optional alumni list, explains Obsidian and runs the checker. Safe to run again.

**By hand**, if you prefer:

1. **Clone the repo.**
   ```sh
   git clone https://github.com/Abir66/doctor-who.git
   cd doctor-who
   ```
2. **Look at the example (optional).** The repo ships with finished example work: a University of Virginia page with its faculty quick look and admissions, 25 professor pages, 20 paper notes and 18 topic pages. Open the folder in Obsidian (step 7) to see what you'll get. The fit judgments there are relative to someone else's profile, not yours.
3. **Clear the example.**
   ```sh
   python3 scripts/reset.py          # lists what it will delete, asks y/N
   python3 scripts/reset.py --yes    # no question
   ```
   This empties `wiki/` and `raw/` and resets `index.md` and `log.md`. It never touches `data/`, `me/`, `templates/` or `scripts/`.
4. **Fill in `me/profile.md`** (or say `build my profile` and give it your CV). This is the most important step. Every fit judgment is made against it: target cycle, regions and departments, research interests, what you are *not* interested in, test scores, letters, funding needs, professor preferences. Replace every italic hint with your own facts.
5. **Fill in `me/cv.md` and `me/work/`.** One page per research work in `me/work/` (copy `me/work/_example.md`). Email pointers take facts only from these pages, so be exact.
6. **Add alumni (optional).** If you have a list of people from your school or network who went to grad school, save it as `data/alumni.csv` in the format of `data/alumni.example.csv`. Without it, alumni counts are simply empty.
7. **Open the folder as an Obsidian vault.** Dataview and CSV Lite are included in `.obsidian/plugins/`. When Obsidian asks, trust the vault and enable community plugins. Dataview's JavaScript queries are already turned on.

Then run the checker once:

```sh
python3 scripts/check.py
```

## Usage

Start Claude Code (or Codex) in the repo folder and ask in plain words:

```
set me up
build my profile            (then give it your CV path, or paste it)
update my profile
research University of Virginia
research University of Virginia, include ECE
research Prof Jane Doe at Virginia Tech
check admissions for UIUC, Purdue and University of Toronto
next admissions batch
who works on fuzzing and is recruiting?
compare Prof A and Prof B
draft an email to Prof Jane Doe
lint the wiki
update the rankings
```

A typical flow:

1. `research <university>` writes a ranked list on the university page.
2. Pick 2–3 professors from the good matches. The agent ends with a ready-to-paste prompt for them, like
   `/research-professor Deep research, reusing the quick look from <university-id> (skip Step 1): <prof-id>, <prof-id>`
3. Run it in a fresh session (`/clear` first). Each professor page then gets papers, a lab check, fit and email pointers.
4. Once you have a shortlist of universities, `check admissions for ...`.
5. Open `tracker.md` in Obsidian to see your shortlist, who's ready to contact and who you're waiting on. `views/` has sortable tables of all universities, alumni and areas.

The step-by-step jobs the agents follow are in `.claude/skills/` (`setup`, `build-profile`, `research-university`, `research-professor`, `research-admissions`). The rules every agent follows are in `CLAUDE.md`. Edit them to change how research is done.

## Layout

| Path | What's there |
|---|---|
| `me/` | Your profile, CV and research work pages. The basis of every fit judgment. |
| `data/` | CSV lists: universities with CSRankings scores and ranks, paper counts per area, research areas, optional alumni and lab people. Columns are explained in `data/README.md`. |
| `wiki/professors/` | One page per professor, including outreach history |
| `wiki/papers/` | One note per paper: the abstract word for word and a plain-words summary |
| `wiki/universities/` | Pages for universities you are researching or applying to |
| `wiki/topics/`, `wiki/notes/` | Research topics; saved answers, shortlists and comparisons |
| `raw/` | Saved source material: faculty lists, recruiting pages, paper PDFs |
| `index.md`, `log.md` | Catalog of every page; append-only record of changes |
| `tracker.md`, `views/` | Obsidian dashboards over the pages and CSVs |
| `templates/` | Page templates the agents copy |
| `scripts/` | `check.py`, `rank.py`, `refresh_csrankings.py`, `reset.py` |
| `.claude/skills/`, `.claude/agents/` | The setup, profile and research jobs, and the helper agents they launch (`prof-triage`, `paper-reader`, `lab-checker`, `admissions-checker`) |

`AGENTS.md` and `.agents` are symlinks to `CLAUDE.md` and `.claude`, so Codex picks up the same instructions and skills. On Windows, clone with symlinks enabled.

## Scripts

```sh
python3 scripts/check.py                                  # check IDs, links and header fields agree
python3 scripts/rank.py                                   # recompute scores and ranks
python3 scripts/refresh_csrankings.py                     # download fresh CSRankings data, re-rank
python3 scripts/refresh_csrankings.py --end-year 2027 --dry-run   # move the window, report only
python3 scripts/reset.py                                  # delete the example pages
```

## Tips and caveats

- **Agents can be wrong.** They misread pages, mix up people with the same name, and miss recent moves. Every claim has a source; check the ones you act on (recruiting status, requirements, deadlines) before you email anyone or pay a fee.
- **Volatile facts are dated** as `(as of YYYY-MM-DD)`. "Lint the wiki" flags the ones older than 60 days.
- **Fit is only as good as your profile.** A vague profile gives vague rankings. Interests rank professors, they never filter them out, so borderline ones stay visible.
- **Privacy.** Other people's contact details stay in `data/alumni.csv` and `data/lab_people.csv`, both git-ignored. Your own phone, email and references go in `me/contacts.md`, also git-ignored, as are paper PDFs in `raw/papers/`. Your profile, CV and wiki pages are *not* ignored, so think before pushing your fork somewhere public.
- **Cost and time.** A university quick look launches several triage agents. Deep research on one professor launches 5–8 paper readers plus a lab check. That adds up. The skills keep sessions small (2–3 professors each) and tell you when to start a fresh one, and the helper agents run on Sonnet to keep cost down.
- **Emails are never sent.** Drafts are saved on the professor's page for you to edit and send yourself.

## Credits

- University and area data come from [CSRankings](https://csrankings.org) by Emery Berger, licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). The files in `data/` built from it fall under its terms, not this repo's MIT license.
- Publication counts and recent paper lists come from [OpenAlex](https://openalex.org). Papers are found through [DBLP](https://dblp.org), [Semantic Scholar](https://www.semanticscholar.org) and [arXiv](https://arxiv.org).
- The Obsidian views use the [Dataview](https://github.com/blacksmithgu/obsidian-dataview) and CSV Lite plugins.

## License

MIT for the code, skills and docs (see `LICENSE`). The CSRankings-derived data keeps its own license, above.
