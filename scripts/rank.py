"""Recompute every university's scores and ranks from its area counts.

    python3 scripts/rank.py

Reads `data/university_area_counts.csv` and `data/areas.csv`, and rewrites only the
score and rank columns of `data/universities.csv`. Every other column is left as is.

The formula is CSRankings' own: over the selected areas,

    score = ( product of (count + 1) ) ^ (1 / number of areas), rounded to one decimal

Ranks use the same rule as the site: equal scores share a rank and the next one skips
(1, 2, 2, 4). A university with no paper in any selected area gets no score and no rank,
left blank rather than zero, because it is not in the table CSRankings would draw.

Five rankings are kept: `overall` (all counted areas) and one per group in `areas.csv`.
"""

from __future__ import annotations

import sys
from collections import defaultdict

from common import AREA_COUNTS, AREAS, UNIVERSITIES, read_rows, write_rows

SCOPES = ("overall", "ai", "systems", "theory", "interdisciplinary")


def score_columns() -> list[str]:
    return [column for scope in SCOPES for column in (f"score_{scope}", f"rank_{scope}")]


def areas_by_scope(areas: list[dict[str, str]]) -> dict[str, list[str]]:
    counted = [area for area in areas if area["counted"] == "yes"]
    scopes = {"overall": [area["id"] for area in counted]}
    for scope in SCOPES[1:]:
        scopes[scope] = [area["id"] for area in counted if area["group"] == scope]
    return scopes


def score(counts: dict[str, float], selected: list[str]) -> float | None:
    values = [counts.get(area, 0.0) for area in selected]
    if not selected or not any(values):
        return None
    product = 1.0
    for value in values:
        product *= value + 1.0
    return round(product ** (1.0 / len(selected)) * 10.0) / 10.0


def ranks(scores: dict[str, float], names: dict[str, str]) -> dict[str, int]:
    ordered = sorted(scores, key=lambda university: (-scores[university], names[university]))
    result: dict[str, int] = {}
    place, tied, previous = 0, 1, None
    for university in ordered:
        if scores[university] != previous:
            place += tied
            tied = 0
            previous = scores[university]
        tied += 1
        result[university] = place
    return result


def computed() -> dict[str, dict[str, str]]:
    """University ID -> score/rank column -> value, from the current counts."""
    universities = read_rows(UNIVERSITIES)
    counts: dict[str, dict[str, float]] = defaultdict(dict)
    for row in read_rows(AREA_COUNTS):
        counts[row["university"]][row["area"]] = float(row["count"])

    names = {university["id"]: university["name"] for university in universities}
    result: dict[str, dict[str, str]] = {university["id"]: {} for university in universities}
    for scope, selected in areas_by_scope(read_rows(AREAS)).items():
        scores = {}
        for university in universities:
            found = score(counts.get(university["id"], {}), selected)
            if found is not None:
                scores[university["id"]] = found
        ranked = ranks(scores, names)
        for uid in result:
            result[uid][f"score_{scope}"] = str(scores.get(uid, ""))
            result[uid][f"rank_{scope}"] = str(ranked.get(uid, ""))
    return result


def rerank() -> int:
    universities = read_rows(UNIVERSITIES)
    fresh = computed()
    for university in universities:
        university.update(fresh[university["id"]])

    columns = list(universities[0].keys()) if universities else []
    columns = [column for column in columns if column not in score_columns()] + score_columns()
    write_rows(UNIVERSITIES, columns, universities)
    return len(universities)


def main() -> int:
    print(f"ranked {rerank()} universities across {len(SCOPES)} rankings")
    return 0


if __name__ == "__main__":
    sys.exit(main())
