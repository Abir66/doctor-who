"""Pull fresh paper counts from CSRankings, then recompute every score and rank.

    python3 scripts/refresh_csrankings.py                     # download, 2016-2026
    python3 scripts/refresh_csrankings.py --end-year 2027     # move the year window
    python3 scripts/refresh_csrankings.py --institutions FILE --author-info FILE

Downloads CSRankings' two data files (into `data/.cache/`, ignored by git) unless local
copies are given. `generated-author-info.csv` lists every paper credit by faculty member,
conference and year; `institutions.csv` gives each institution's country and homepage.

What it does:
- Sums each US/Canada institution's paper credit per area over the year window, the way
  CSRankings' default view does (next-tier conferences left out unless asked for).
- Replaces `data/university_area_counts.csv` wholesale, so an area that falls out of the
  window falls to zero.
- Matches each institution to `data/universities.csv` by its name or any `other_names`
  spelling. An institution not there yet is added as a new row and printed.
- Runs `rank.py`.

Nothing outside the counts file, new university rows and the score/rank columns changes.
"""

from __future__ import annotations

import argparse
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

import rank
from common import (
    AREA_COUNTS, AREAS, DATA, UNIVERSITIES, normalise_name, read_rows, slugify,
    university_lookup, write_rows,
)

SOURCE = "https://raw.githubusercontent.com/emeryberger/CSrankings/gh-pages/"
CACHE = DATA / ".cache"

DEFAULT_START_YEAR = 2016
DEFAULT_END_YEAR = 2026
ALLOWED_COUNTRIES = {"us", "ca"}

# Institutions CSRankings' institutions file has no row for.
HAND_CORRECTED_COUNTRIES = {
    "Saint Louis University": "us",
    "Univ. of Massachusetts Dartmouth": "us",
}
# The two CSRankings files spell this one differently.
INSTITUTION_NAME_ALIASES = {"Queen's University": "Queen’s University"}

# Conference -> CSRankings area code (`csrankings.js`: `CSRankings.parentMap`).
AREA_CODE_BY_VENUE = {
    "aaai": "ai", "ijcai": "ai",
    "cvpr": "vision", "eccv": "vision", "iccv": "vision",
    "icml": "mlmining", "iclr": "mlmining", "kdd": "mlmining", "nips": "mlmining",
    "acl": "nlp", "emnlp": "nlp", "naacl": "nlp",
    "sigir": "inforet", "www": "inforet",
    "asplos": "arch", "isca": "arch", "micro": "arch", "hpca": "arch",
    "ccs": "sec", "oakland": "sec", "usenixsec": "sec", "ndss": "sec",
    "vldb": "mod", "sigmod": "mod", "icde": "mod", "pods": "mod",
    "dac": "da", "iccad": "da",
    "emsoft": "bed", "rtas": "bed", "rtss": "bed",
    "sc": "hpc", "hpdc": "hpc", "ics": "hpc",
    "mobicom": "mobile", "mobisys": "mobile", "sensys": "mobile",
    "imc": "metrics", "sigmetrics": "metrics",
    "osdi": "ops", "sosp": "ops", "eurosys": "ops", "fast": "ops", "usenixatc": "ops",
    "popl": "plan", "pldi": "plan", "oopsla": "plan", "icfp": "plan",
    "fse": "soft", "icse": "soft", "ase": "soft", "issta": "soft",
    "nsdi": "comm", "sigcomm": "comm",
    "siggraph": "graph", "siggraph-asia": "graph", "eurographics": "graph",
    "focs": "act", "soda": "act", "stoc": "act",
    "crypto": "crypt", "eurocrypt": "crypt",
    "cav": "log", "lics": "log",
    "ismb": "bio", "recomb": "bio",
    "ec": "ecom", "wine": "ecom",
    "chiconf": "chi", "ubicomp": "chi", "uist": "chi",
    "icra": "robotics", "iros": "robotics", "rss": "robotics",
    "vis": "visualization", "vr": "visualization",
    "sigcse": "csed",
}
# Conferences CSRankings leaves unchecked by default (`CSRankings.nextTier`).
NEXT_TIER_VENUES = {
    "ase", "issta", "icde", "pods", "hpca", "ndss", "eurosys", "eurographics",
    "fast", "usenixatc", "icfp", "oopsla", "kdd",
}


def fetch(name: str) -> Path:
    CACHE.mkdir(parents=True, exist_ok=True)
    target = CACHE / name
    print(f"downloading {SOURCE}{name}")
    urllib.request.urlretrieve(SOURCE + name, target)
    return target


def institution_facts(path: Path) -> dict[str, tuple[str, str]]:
    """Institution -> (country, web domain)."""
    facts = {}
    for row in read_rows(path):
        host = urlparse((row.get("homepage") or "").strip()).hostname or ""
        facts[row["institution"].strip()] = (row["countryabbrv"].strip(), host.removeprefix("www."))
    return facts


def count_areas(path: Path, start: int, end: int, next_tier: bool) -> dict[str, dict[str, float]]:
    """Institution -> area ID -> summed adjusted count, for every institution named."""
    area_by_code = {row["csrankings_code"]: row["id"] for row in read_rows(AREAS) if row["csrankings_code"]}
    counts: dict[str, dict[str, float]] = defaultdict(dict)
    for row in read_rows(path):
        dept = row["dept"].strip()
        counts.setdefault(dept, {})
        year = row["year"].strip()
        if not year.isdigit() or not start <= int(year) <= end:
            continue
        venue = row["area"].strip().lower()
        if venue in NEXT_TIER_VENUES and not next_tier:
            continue
        area = area_by_code.get(AREA_CODE_BY_VENUE.get(venue, ""))
        if area:
            counts[dept][area] = counts[dept].get(area, 0.0) + float(row["adjustedcount"] or 0)
    return counts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--institutions", type=Path)
    parser.add_argument("--author-info", type=Path)
    parser.add_argument("--start-year", type=int, default=DEFAULT_START_YEAR)
    parser.add_argument("--end-year", type=int, default=DEFAULT_END_YEAR)
    parser.add_argument("--include-next-tier", action="store_true")
    parser.add_argument("--dry-run", action="store_true", help="report only, write nothing")
    args = parser.parse_args(argv)

    facts = institution_facts(args.institutions or fetch("institutions.csv"))
    counts = count_areas(
        args.author_info or fetch("generated-author-info.csv"),
        args.start_year, args.end_year, args.include_next_tier,
    )

    universities = read_rows(UNIVERSITIES)
    lookup = university_lookup(universities)
    new_rows, count_rows, matched, no_country = [], [], set(), []
    for dept, areas in sorted(counts.items()):
        country, domain = facts.get(INSTITUTION_NAME_ALIASES.get(dept, dept), ("", ""))
        country = country or HAND_CORRECTED_COUNTRIES.get(dept, "")
        if not country:
            no_country.append(dept)
            continue
        if country not in ALLOWED_COUNTRIES:
            continue
        uid = lookup.get(normalise_name(dept))
        if uid is None:
            full = dept.replace("Univ. ", "University ").replace("Inst. ", "Institute ")
            uid = slugify(full)
            new_rows.append({
                "id": uid, "name": full, "other_names": dept if full != dept else "",
                "country": country, "state": "", "web_domain": domain, "in_csrankings": "yes",
            })
            lookup[normalise_name(dept)] = uid
        matched.add(uid)
        for area, value in sorted(areas.items()):
            count_rows.append({"university": uid, "area": area, "count": round(value, 5)})

    print(f"{len(matched)} US/Canada institutions, years {args.start_year}-{args.end_year}")
    for row in new_rows:
        print(f"new university: {row['id']} ({row['name']})")
    for university in universities:
        if university["in_csrankings"] == "yes" and university["id"] not in matched:
            print(f"no longer in CSRankings: {university['id']}")
    for dept in no_country:
        print(f"no country, skipped: {dept} (add to HAND_CORRECTED_COUNTRIES)")
    if args.dry_run:
        return 0

    if new_rows:
        columns = list(universities[0].keys())
        write_rows(UNIVERSITIES, columns, universities + new_rows)
    write_rows(AREA_COUNTS, ["university", "area", "count"], count_rows)
    rank.rerank()
    print(f"wrote {len(count_rows)} count rows and re-ranked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
