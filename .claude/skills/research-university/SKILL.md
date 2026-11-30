---
name: research-university
description: Quick look at every professor in my departments (CS only unless I or my profile add others, e.g. ECE) at a university, then a ranked list (good matches, unsure, skipped) saved on the university page so I can pick who gets deep research. Use when asked to "research University Y", "look into <university>", or "who should I look at in <university>".
---

# Research a university

Cheap pass over everyone, then I choose. **Never go deep (papers, lab check) on anyone here**; that is `research-professor`, run only on the professors I pick. Follow `CLAUDE.md` throughout.

**Before anything:** grep `index.md` for the names involved (never read it whole) and read `me/profile.md`. Resolve the university to its ID in `data/universities.csv` (`name` and `other_names`). If it's missing, ask me.

## 1. University page
Create `wiki/universities/<id>.md` from `templates/university.md` if it doesn't exist (`status: researching`). If it exists and has a Faculty quick look newer than ~90 days, tell me and ask before redoing it.

## 2. Faculty list
**Which departments.** Default: **CS only**, meaning the department or school that is computer science at this university (CS, CSE, School of Computing, the CS side of EECS). Add a department only if `me/profile.md`'s Target lists it as a default, or I said so for this session ("include ECE", "also EEE"). Say at the start which departments you are covering.

Find the official faculty directories of those departments. Collect tenure-track, teaching and research faculty; leave out adjunct, courtesy-only, staff and emeritus. Note each person's name, title, department, page URL, and the interests the directory lists.
Save the list to `raw/YYYY-MM-DD-<id>-faculty.md` with the directory URLs.

**Departments not covered.** While finding the directories, note the other departments here that could hold relevant advisors and that you did **not** cover: e.g. ECE/EEE, Information Science (IST, iSchool), Data Science, Statistics, cybersecurity or AI institutes, and the EE side of EECS. For each: name and faculty-list URL (or `URL not found`). Don't fetch their lists or triage anyone in them. One quick search is enough; don't hunt.

**Pre-filter from the directory alone (you, no agents), every department.** Read each person's listed interests and sort them:
- **Skip now:** interests clearly far from my whole profile (for a software/AI profile, e.g. pure theory, bioinformatics, power systems, circuits, devices, RF). Skipped with that reason; no triage.
- **Teaching-only faculty** (teaching professor, lecturer): skip with reason "teaching-only, usually can't advise PhDs", unless their interests are a strong match; then keep them and flag it.
- **Triage:** everyone else, including anyone whose interests are blank, vague or borderline. When unsure, keep them in.

A department of 45 usually leaves 15–25 to triage. Professors who already have pages: reuse their page's verdict; don't triage them again.

## 3. Quick look, in batches
Split the triage list into batches of about 6 and launch `prof-triage` agents, at most 4 at a time (more waves if needed), so the paper APIs aren't hammered. Each gets its batch's names, university ID, URLs and directory interests.

## 4. Judge and rank (you)
For each professor, decide **go / unsure / stop** exactly as in Step 1 of `.claude/skills/research-professor/SKILL.md`, but **don't ask me about unsure ones one by one**: they go into the Unsure list.
Rank the go list by: closeness to my interests first, then the profile's "Professor preferences" (e.g. `shared_background: yes` bonus, assistant professor small bonus), activity (papers per year), recruiting signals. Teaching-only and other warnings stay visible in Notes.

## 5. Save the list
Write the **Faculty quick look** section on the university page:

```
## Faculty quick look
As of YYYY-MM-DD. N faculty in <departments>: G good matches, U unsure, S skipped.

Not covered: <Dept> (<faculty-list URL>), <Dept> (<URL>). Say "include <Dept>" to add one.

### Good matches
| # | Professor | Dept | Position | Works on | Papers/yr | Notes |

### Unsure
| Professor | Dept | Position | Works on | Why unsure |

## Admissions
(left as is; written by research-admissions)

## Skipped professors
| Professor | Dept | Why |
```
Use `[[page-id]]` links for professors with pages. Notes: 🏠 for `shared_background: yes` (evidence only), "taking students" with date, warnings.

Create **short professor pages only for good matches and unsure ones**: header fields from the quick look, `status: found`, a preliminary `fit` (`high`/`medium`; `unassessed` for unsure), Summary and Quick look sections. Skipped professors get no page; the Skipped table is their record.

If `data/alumni.csv` exists, also mention alumni admitted here (count rows with `university` = the ID); the page's alumni table shows them. If it doesn't, skip this.

## 6. Wrap-up
1. `index.md`: the university page and each new professor page.
2. `log.md`: `## [YYYY-MM-DD] research | <University> quick look` with the counts.
3. Run `python3 scripts/check.py`; fix every ERROR.
4. Show me the top of the good list and the unsure list in plain words, then one line on the departments not covered (with URLs), and ask **which professors to research deeply**. If I then say "include <Dept>", run Steps 2–5 for that department only and merge it into the same lists.
5. **Stop here; deep research happens in fresh sessions.** This session's context is already large, and every further turn re-sends all of it. Everything the next session needs is on the university page and the short professor pages. End by giving me a ready-to-paste prompt for the first batch of 2–3 professors I pick:
   ```
   /research-professor Deep research, reusing the quick look from <university-id> (skip Step 1): <prof-id>, <prof-id>, <prof-id>
   ```
   If I pick only one or two and say "go on here", run `research-professor` in this session instead.
