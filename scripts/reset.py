"""Delete the example pages so a new wiki starts clean.

    python3 scripts/reset.py          # lists what it will delete, asks y/N
    python3 scripts/reset.py --yes    # no question

Deletes every file in wiki/professors, wiki/papers, wiki/universities, wiki/topics,
wiki/notes and raw/ (folders are kept, each with a .gitkeep), and resets index.md and
log.md to empty skeletons. Never touches data/, me/, templates/ or scripts/.
"""

from __future__ import annotations

import sys

from common import ROOT, WIKI

FOLDERS = [WIKI / "professors", WIKI / "papers", WIKI / "universities", WIKI / "topics", WIKI / "notes", ROOT / "raw"]

INDEX = """# Index

Catalog of every wiki page. Agents: read this first, and keep it current.
Format: `- [[page]]: one-line summary (fit, status)`

## Professors

## Universities

## Papers

## Topics

## Notes
"""

LOG = """# Log

Append-only. Newest at the bottom.
Format: `## [YYYY-MM-DD] <operation> | <subject>` followed by what changed.
"""


def ask(prompt: str) -> str:
    try:
        return input(prompt).strip().lower()
    except EOFError:
        return ""


def main() -> int:
    doomed = sorted(p for folder in FOLDERS if folder.exists()
                    for p in folder.rglob("*") if p.is_file() and p.name != ".gitkeep")
    for path in doomed:
        print(f"delete  {path.relative_to(ROOT)}")
    print(f"reset   index.md, log.md\n{len(doomed)} files to delete")
    if "--yes" not in sys.argv[1:] and ask("Go ahead? [y/N] ") != "y":
        print("Nothing changed.")
        return 1
    for path in doomed:
        path.unlink()
    for folder in FOLDERS:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / ".gitkeep").touch()
    (ROOT / "index.md").write_text(INDEX, encoding="utf-8")
    (ROOT / "log.md").write_text(LOG, encoding="utf-8")
    print(f"Deleted {len(doomed)} files; index.md and log.md reset.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
