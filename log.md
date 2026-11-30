# Log

Append-only. Newest at the bottom.
Format: `## [YYYY-MM-DD] <operation> | <subject>` followed by what changed.

## [2026-11-30] setup | Example data added
Example pages from one applicant's wiki, to show what finished work looks like: [[university-of-virginia]] (faculty quick look and admissions), 25 UVA professor pages, 20 paper notes and 18 topic pages. Their fit judgments are relative to that applicant's profile, not yours. Run `python3 scripts/reset.py` to delete them and start clean.

## [2026-11-30] setup | Setup and profile skills, CS-only default
Added the `setup` and `build-profile` skills. `research-university` now covers CS only by default (others via "include ECE" or `me/profile.md`'s Departments) and lists the departments it did not cover on the university page.
