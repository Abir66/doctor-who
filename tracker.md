---
cssclasses: [wide]
---

# Tracker

Needs the **Dataview** community plugin with **"Enable JavaScript queries"** turned on in its settings.

## Universities in progress

```dataviewjs
const unis = await dv.io.csv("data/universities.csv")
const byId = new Map(unis.map(u => [u.id, u]).array())
const pages = dv.pages('"wiki/universities"').where(p => p.status && p.status !== "dropped")
dv.table(["University", "Overall", "AI", "Systems", "Status", "Programs", "Deadline", "Fee", "Fee waiver", "Supervisor first?"],
  pages.sort(p => p.deadline ?? "9999").map(p => {
    const u = byId.get(p.file.name) ?? {}
    return [p.file.link, u.rank_overall, u.rank_ai, u.rank_systems, p.status, p.programs, p.deadline, p.application_fee, p.fee_waiver, p.needs_supervisor]
  }))
```

## Professor shortlist

```dataview
TABLE university, fit, status, taking_students, priority, updated
FROM "wiki/professors"
WHERE fit = "high" OR fit = "medium"
SORT priority ASC, fit ASC
```

## Ready to contact

```dataview
TABLE university, taking_students, updated
FROM "wiki/professors"
WHERE status = "researched" AND fit = "high"
SORT priority ASC
```

## Awaiting reply

```dataview
TABLE university, updated
FROM "wiki/professors"
WHERE status = "contacted"
SORT updated ASC
```

## Top 60 overall, with alumni counts

Alumni counts come from the optional `data/alumni.csv`; "of them CSE" counts rows whose `school_dept` is `CSE` (change it below to your department).

```dataviewjs
const unis = await dv.io.csv("data/universities.csv")
const dept = "CSE"
let alumni = []
try { alumni = (await dv.io.csv("data/alumni.csv"))?.array() ?? [] } catch (e) {}
const count = (id, d) => alumni.filter(a => a.university === id && (!d || a.school_dept === d)).length
dv.table(["#", "University", "AI", "Systems", "Alumni", `of them ${dept}`],
  unis.where(u => u.rank_overall && u.rank_overall <= 60).sort(u => u.rank_overall)
    .map(u => [u.rank_overall,
               app.vault.getAbstractFileByPath(`wiki/universities/${u.id}.md`) ? dv.fileLink(`wiki/universities/${u.id}`, false, u.name) : u.name,
               u.rank_ai, u.rank_systems,
               count(u.id), count(u.id, dept)]))
```
