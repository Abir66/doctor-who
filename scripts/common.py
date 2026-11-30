"""Shared helpers for the scripts in this folder: where the data files are, how to read
and write them, and the two name rules every script must agree on.

Standard library only, so any `python3` runs these with no install step.
"""

from __future__ import annotations

import csv
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
WIKI = ROOT / "wiki"

UNIVERSITIES = DATA / "universities.csv"
AREA_COUNTS = DATA / "university_area_counts.csv"
AREAS = DATA / "areas.csv"
ALUMNI = DATA / "alumni.csv"
LAB_PEOPLE = DATA / "lab_people.csv"

# Separator inside a single cell that holds several values, e.g. `other_names`.
LIST_SEPARATOR = "; "


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write_rows(path: Path, columns: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({column: "" if row.get(column) is None else row.get(column) for column in columns})


def split_list(cell: str) -> list[str]:
    return [part.strip() for part in (cell or "").split(";") if part.strip()]


def slugify(name: str) -> str:
    """The ID rule: a full name turned into lowercase words joined by hyphens.
    `UNC - Charlotte` -> `unc-charlotte`, `Missouri S&T` -> `missouri-s-and-t`,
    `Queen's University` -> `queens-university`, `Montréal` -> `montreal`."""
    ascii_name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    ascii_name = ascii_name.replace("&", " and ").replace("'", "")
    return re.sub(r"[^a-z0-9]+", "-", ascii_name.lower()).strip("-")


# Words two spellings of the same institution disagree on ("Univ." vs "University").
# Folding these never changes which institution a name means: different campuses stay
# different, because their distinguishing words survive.
_EQUIVALENT_WORDS = {
    "univ": "university",
    "u": "university",
    "inst": "institute",
    "tech": "technology",
    "st": "state",
    "the": "",
    "of": "",
    "at": "",
    "and": "",
}


def normalise_name(name: str) -> str:
    words = re.sub(r"[^a-z0-9]+", " ", name.lower().replace("’", "").replace("'", "")).split()
    return " ".join(word for word in (_EQUIVALENT_WORDS.get(w, w) for w in words) if word)


def university_lookup(universities: list[dict[str, str]]) -> dict[str, str]:
    """Normalised spelling -> university ID, over each university's name and all of its
    `other_names`. This is how any written name is turned into the one official ID."""
    lookup: dict[str, str] = {}
    for university in universities:
        for spelling in [university["name"], *split_list(university["other_names"])]:
            lookup.setdefault(normalise_name(spelling), university["id"])
    return lookup
