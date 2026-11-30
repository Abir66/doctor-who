"""Check that every name, ID and link in the data files and the wiki agrees.

    python3 scripts/check.py

Run it after any change to `data/` or `wiki/`. It never edits anything. ERRORS break a
rule in CLAUDE.md and must be fixed; WARNINGS are worth a look. Exits 1 on any error.

Checks:
- data: IDs unique and well-formed; no spelling shared by two universities; every count
  points at a real university and a counted area; scores and ranks are what `rank.py`
  would compute right now. If the optional `alumni.csv` exists: every alumnus' university
  exists, and an unlinked one does not secretly match a listed university. If the optional
  `lab_people.csv` exists: allowed roles and `shared_background` values, no repeats.
- wiki: allowed values in page headers; a professor's `university` and a topic's `area`
  exist; university page names are university IDs; a paper names its professors; a lab
  person's professor has a page; `[[links]]` resolve; every page is in `index.md`; no
  alumni or lab-person email or social link copied into a page.
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

import rank
from common import (
    ALUMNI, AREA_COUNTS, AREAS, LAB_PEOPLE, ROOT, UNIVERSITIES, WIKI, normalise_name, read_rows,
    split_list, university_lookup,
)

ID_SHAPE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
AREA_SHAPE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")
LINK = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")

GROUPS = {"ai", "systems", "theory", "interdisciplinary"}
ALLOWED = {
    "professors": {
        "fit": {"high", "medium", "low", "unassessed"},
        "status": {"found", "researched", "contacted", "replied", "applied", "dropped"},
        "taking_students": {"yes", "no", "unknown"},
        "priority": {"1", "2", "3"},
        "position": {"assistant", "associate", "full", "teaching", "research", "emeritus", "other", "unknown"},
        "shared_background": {"yes", "no", "unknown"},
        "email_type": {"specific", "generic", "unassessed"},
    },
    "papers": {
        "full_text_read": {"yes", "no"},
    },
    "universities": {
        "status": {"researching", "applying", "applied", "admitted", "rejected", "dropped"},
        "fee_waiver": {"yes", "no", "unknown"},
        "needs_supervisor": {"yes", "no", "recommended", "unknown"},
    },
}

LAB_ROLES = {"phd", "ms", "postdoc", "undergrad", "alumnus-phd", "alumnus-ms", "alumnus-other", "other"}

errors: list[str] = []
warnings: list[str] = []


def error(message: str) -> None:
    errors.append(message)


def warn(message: str) -> None:
    warnings.append(message)


def link_target(value: str) -> str:
    found = LINK.search(value or "")
    return found.group(1).strip() if found else (value or "").strip()


def front_matter(path: Path) -> dict[str, object]:
    """The header block of a page, read as simple `key: value` lines. Values written as
    `[a, b]` or as `- item` lines become lists."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fields: dict[str, object] = {}
    key = None
    for line in lines[1:]:
        if line.strip() == "---":
            break
        item = re.match(r"^\s+-\s*(.*)$", line)
        if item and key is not None:
            current = fields.get(key)
            fields[key] = (current if isinstance(current, list) else []) + [item.group(1).strip().strip("\"'")]
            continue
        pair = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not pair:
            continue
        key, value = pair.group(1), pair.group(2).strip()
        if value.startswith("[") and value.endswith("]") and not value.startswith("[["):
            inner = value[1:-1].strip()
            fields[key] = [part.strip().strip("\"'") for part in inner.split(",") if part.strip()]
        else:
            fields[key] = value.strip("\"'")
    return fields


def check_data() -> tuple[set[str], set[str], set[str], set[str], set[str]]:
    universities = read_rows(UNIVERSITIES)
    areas = read_rows(AREAS)
    alumni = read_rows(ALUMNI) if ALUMNI.exists() else []  # optional

    university_ids = {u["id"] for u in universities}
    for uid, n in Counter(u["id"] for u in universities).items():
        if n > 1:
            error(f"universities.csv: ID {uid} appears {n} times")
    owner: dict[str, str] = {}
    for university in universities:
        if not ID_SHAPE.match(university["id"]):
            error(f"universities.csv: ID {university['id']!r} is not lowercase-words-with-hyphens")
        for spelling in [university["name"], *split_list(university["other_names"])]:
            key = normalise_name(spelling)
            if owner.setdefault(key, university["id"]) != university["id"]:
                error(f"universities.csv: spelling {spelling!r} belongs to both {owner[key]} and {university['id']}")

    area_ids = {a["id"] for a in areas}
    counted = {a["id"] for a in areas if a["counted"] == "yes"}
    for area in areas:
        if not AREA_SHAPE.match(area["id"]):
            error(f"areas.csv: ID {area['id']!r} is not lowercase_words_with_underscores")
        if area["group"] not in GROUPS:
            error(f"areas.csv: {area['id']} has unknown group {area['group']!r}")
        if (area["counted"] == "yes") != bool(area["csrankings_code"]):
            error(f"areas.csv: {area['id']} is counted only if it has a CSRankings code")

    for row in read_rows(AREA_COUNTS):
        if row["university"] not in university_ids:
            error(f"university_area_counts.csv: unknown university {row['university']}")
        if row["area"] not in counted:
            error(f"university_area_counts.csv: {row['area']} is not a counted area")
        try:
            float(row["count"])
        except ValueError:
            error(f"university_area_counts.csv: count {row['count']!r} is not a number")

    fresh = rank.computed()
    stale = [u["id"] for u in universities if any(u.get(c, "") != v for c, v in fresh.get(u["id"], {}).items())]
    if stale:
        error(f"universities.csv: scores/ranks out of date for {len(stale)} universities, run scripts/rank.py")

    lookup = university_lookup(universities)
    for aid, n in Counter(a["id"] for a in alumni).items():
        if n > 1:
            error(f"alumni.csv: ID {aid} appears {n} times")
    for alumnus in alumni:
        if not ID_SHAPE.match(alumnus["id"]):
            error(f"alumni.csv: ID {alumnus['id']!r} is not lowercase-words-with-hyphens")
        if alumnus.get("university") and alumnus["university"] not in university_ids:
            error(f"alumni.csv: {alumnus['id']} points at unknown university {alumnus['university']}")
        match = lookup.get(normalise_name(alumnus.get("university_name") or ""))
        if not alumnus.get("university") and match:
            error(f"alumni.csv: {alumnus['id']} is unlinked but {alumnus['university_name']!r} is {match}")

    lab = read_rows(LAB_PEOPLE) if LAB_PEOPLE.exists() else []  # optional
    for (prof, name), n in Counter((p["professor"], p["name"]) for p in lab).items():
        if n > 1:
            error(f"lab_people.csv: {name} under {prof} appears {n} times")
    for person in lab:
        if person.get("role") not in LAB_ROLES:
            error(f"lab_people.csv: {person.get('name')} has role {person.get('role')!r}, not one of {sorted(LAB_ROLES)}")
        if person.get("shared_background") not in {"yes", "no", "unknown"}:
            error(f"lab_people.csv: {person.get('name')} has shared_background {person.get('shared_background')!r}")

    private = {v.strip().lower() for a in alumni for v in (a.get("email"), a.get("social")) if v and v.strip()}
    private |= {v.strip().lower() for p in lab for v in (p.get("email"), p.get("linkedin")) if v and v.strip()}
    return university_ids, area_ids, {a["id"] for a in alumni}, private, {p.get("professor") for p in lab}


def check_wiki(university_ids: set[str], area_ids: set[str], alumni_ids: set[str], private: set[str],
               lab_professors: set[str]) -> None:
    lookup = university_lookup(read_rows(UNIVERSITIES))
    pages = [p for p in WIKI.rglob("*.md")]
    page_names = {p.stem for p in ROOT.rglob("*.md") if "templates" not in p.parts and ".git" not in p.parts}
    index = (ROOT / "index.md").read_text(encoding="utf-8") if (ROOT / "index.md").exists() else ""
    indexed = {link_target(m.group(0)) for m in LINK.finditer(index)}
    resolvable = page_names | university_ids | alumni_ids | area_ids

    for page in pages:
        where = page.relative_to(ROOT)
        kind = page.parent.name
        fields = front_matter(page)
        text = page.read_text(encoding="utf-8")

        for field, allowed in ALLOWED.get(kind, {}).items():
            value = str(fields.get(field, "")).strip()
            if value and value not in allowed:
                error(f"{where}: {field} {value!r} is not one of {sorted(allowed)}")

        if kind == "universities":
            programs = fields.get("programs") or []
            for program in programs if isinstance(programs, list) else [programs]:
                if program not in {"phd", "msc"}:
                    error(f"{where}: programs value {program!r} is not phd or msc")

        if kind == "professors":
            uid = link_target(str(fields.get("university", "")))
            if not uid:
                error(f"{where}: no university")
            elif uid not in university_ids:
                guess = lookup.get(normalise_name(uid))
                hint = f" (did you mean {guess}?)" if guess else "; look it up in name/other_names"
                error(f"{where}: university {uid!r} is not an ID in universities.csv{hint}")
            elif not page.stem.endswith(uid) and uid not in split_list(str(fields.get("other_names", ""))):
                warn(f"{where}: file name does not end in its university ({uid}); fine if they moved")
            for topic in fields.get("topics") or []:
                if link_target(topic) not in page_names:
                    warn(f"{where}: topic {link_target(topic)!r} has no page in wiki/topics")
        if kind == "papers" and not fields.get("professors"):
            warn(f"{where}: names no professors")
        if kind == "universities" and page.stem not in university_ids:
            error(f"{where}: file name is not a university ID in universities.csv")
        if kind == "topics":
            area = str(fields.get("area", "")).strip()
            if not area:
                warn(f"{where}: no parent area")
            elif area not in area_ids:
                error(f"{where}: area {area!r} is not an ID in areas.csv")

        for target in {m.group(1).strip() for m in LINK.finditer(text)}:
            if target and target not in resolvable:
                warn(f"{where}: link [[{target}]] goes nowhere")
        if page.stem not in indexed:
            warn(f"{where}: not listed in index.md")
        lowered = text.lower()
        for value in private:
            if value in lowered:
                error(f"{where}: contains an alumnus' or lab person's contact detail; keep those only in data/")
                break

    professor_pages = {p.stem for p in (WIKI / "professors").glob("*.md")}
    for prof in sorted(lab_professors - professor_pages):
        warn(f"lab_people.csv: professor {prof!r} has no page in wiki/professors")


def main() -> int:
    ids = check_data()
    check_wiki(*ids)
    for message in errors:
        print(f"ERROR   {message}")
    for message in warnings:
        print(f"WARNING {message}")
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
