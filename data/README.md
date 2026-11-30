# Data

The lists behind the wiki. Every ID here is the one official name for that thing, and
pages, links and other files must use it exactly. `python3 scripts/check.py` confirms they do.

## universities.csv

One row per university. 231 US/Canada universities from CSRankings.

| Column | Meaning |
|---|---|
| `id` | Official ID, made from the full name (`university-of-illinois-at-urbana-champaign`). Never changes once made: pages and links depend on it. It is also the file name of the university's page, if it has one. |
| `name` | Full official name. |
| `other_names` | Other spellings, separated by `; ` (CSRankings' short forms, how the alumni list writes it, nicknames like `UIUC`). Any name found anywhere is looked up here to find the ID. |
| `country`, `state`, `web_domain` | Facts from CSRankings. `web_domain` is usually the CS department's site. `state` is mostly empty. |
| `in_csrankings` | `yes` for every row today. |
| `score_<x>`, `rank_<x>` | Computed by `scripts/rank.py` for `overall`, `ai`, `systems`, `theory`, `interdisciplinary`. Never edit by hand. Blank means no papers in those areas, so not ranked. |

Progress on a university (researching, applied, deadlines) is not stored here. It lives on
the university's page in `wiki/universities/`.

## university_area_counts.csv

`university`, `area`, `count`: CSRankings' paper credit per university per area. Papers
from **2016–2026**, at the conferences CSRankings counts by default (its "next tier" ones
left out). This is what the scores are computed from. Replaced wholesale by
`scripts/refresh_csrankings.py`.

## areas.csv

The 29 official research areas. `id` is the only allowed spelling anywhere (topic pages'
`area` field included). `group` is the CSRankings group. `counted` is `no` for
`distributed_systems` and `ml_systems`: real fields, but CSRankings has no such area, so they
carry no counts and no ranking.

## alumni.csv (optional, not in git)

People from my school or network who were admitted to grad programs (e.g. a roster of my
school's alumni abroad; what it holds is noted in `me/profile.md`). Optional: without it,
alumni counts and tables are simply empty. **Ignored by git** because it holds other
people's emails and social links; `alumni.example.csv` shows the format.

| Column | Meaning |
|---|---|
| `id` | Name + school batch (`jane-rahman-2019`); a second row with the same ID gets `-2`. A person admitted to two universities appears as two rows. |
| `university` | University ID, or **blank** when that university isn't in `universities.csv` (smaller schools, other campuses, other countries). |
| `university_name` | The university as the roster wrote it. Always filled in. |
| `state` | US state or Canadian province, if known. |
| `program` | PhD / MSc. |
| `target_program` | The department or field they went for. |
| `intake` | Their own admission term, e.g. `Fall 25`. |
| `school_batch`, `school_dept` | Their batch (graduation or entry) year and department at my school. |
| `email`, `social` | Contact details. Never copy these into wiki pages. |

## lab_people.csv (optional, not in git)

Created by the first lab check. People found by the lab check (`lab-checker` agent): a professor's students, postdocs and
past students. **Ignored by git** for the same reason as `alumni.csv`; `lab_people.example.csv`
shows the format. One row per professor and person.

| Column | Meaning |
|---|---|
| `professor` | The professor's page ID (`jane-doe-virginia-tech`). |
| `name` | Full name. |
| `role` | `phd`, `ms`, `postdoc`, `undergrad`, `alumnus-phd`, `alumnus-ms`, `alumnus-other`, `other`. |
| `years` | e.g. `2021–` (current) or `2018–2023`. |
| `now_at` | For past students: where they went. |
| `shared_background` | `yes` / `no` / `unknown`: same home country or undergrad school as me (per `me/profile.md`), only from evidence. |
| `email`, `homepage`, `linkedin` | Public contact details. Never copy email or LinkedIn into wiki pages. |
| `source` | URL where the person was found. |
| `checked` | Date of the lab check. |

## Scripts

- `python3 scripts/rank.py`: recompute scores and ranks.
- `python3 scripts/refresh_csrankings.py`: download fresh CSRankings data, replace the counts, re-rank. `--end-year`/`--start-year` move the window.
- `python3 scripts/check.py`: check everything agrees. Run after any change.
- `python3 scripts/reset.py`: delete the example wiki pages and raw files (never `data/`), for a clean start.
