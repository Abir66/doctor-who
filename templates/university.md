---
cssclasses: [wide]
status: researching
deadline:
application_fee:
fee_waiver: unknown
needs_supervisor: unknown
programs: [phd]
gre: unknown
min_english:
funding_notes:
sources: []
updated:
---

# {{title}}

```dataviewjs
const id = dv.current().file.name
const u = (await dv.io.csv("data/universities.csv")).find(r => r.id === id)
const r = x => (x === null || x === undefined || x === "") ? "–" : `#${x}`
if (u) dv.paragraph(`**${u.name}** · Overall ${r(u.rank_overall)} · AI ${r(u.rank_ai)} · Systems ${r(u.rank_systems)} · Theory ${r(u.rank_theory)} · Interdisciplinary ${r(u.rank_interdisciplinary)}`)
else dv.paragraph("⚠️ This file name is not an ID in data/universities.csv.")
```

## Faculty quick look
<!-- Written by the research-university skill: ranked good matches and unsure, and a "Not covered" line naming other departments. Dated. Skipped professors go in their own "## Skipped professors" section after Admissions. -->

## Admissions
<!-- Written by the research-admissions skill. Dated "(as of YYYY-MM-DD)", every fact with a source URL. -->

### At a glance

### <Program, e.g. PhD in CS>
<!-- One block per program (PhD CS, PhD ECE, thesis MSc...). Deadlines, fee and waiver, requirements, documents, process, funding. -->

### Gaps for me

### Contacts

## Professors

```dataview
TABLE fit, status, taking_students, topics
FROM "wiki/professors"
WHERE university = this.file.link
SORT priority ASC
```

## Alumni here

```dataviewjs
const id = dv.current().file.name
let alumni = []
try { alumni = (await dv.io.csv("data/alumni.csv"))?.array() ?? [] } catch (e) {}
const rows = alumni.filter(a => a.university === id)
if (!alumni.length) dv.paragraph("No data/alumni.csv (optional; see data/alumni.example.csv).")
else if (!rows.length) dv.paragraph("No alumni here in data/alumni.csv.")
else dv.table(["Name", "Program", "Field", "Intake", "School", "Email", "Social"],
  rows.sort((a, b) => String(b.intake ?? "").localeCompare(String(a.intake ?? ""))).map(a => [a.name, a.program, a.target_program, a.intake,
    `${a.school_dept ?? ""} ${a.school_batch ?? ""}`, a.email, a.social]))
```

## Notes
