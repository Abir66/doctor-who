---
cssclasses: [wide]
---

# Universities

All universities in `data/universities.csv`. Names link only when the university has a page. "My status" comes from the university's page.

```dataviewjs
const unis = (await dv.io.csv("data/universities.csv")).array()
let alumni = []
try { alumni = (await dv.io.csv("data/alumni.csv"))?.array() ?? [] } catch (e) {}
const dept = "CSE"  // your department's code in data/alumni.csv's school_dept
const pages = new Map(dv.pages('"wiki/universities"').array().map(p => [p.file.name, p]))
const here = (id, d) => alumni.filter(a => a.university === id && (!d || a.school_dept === d)).length

await dv.view("views/_table", {
  rows: unis.map(u => ({
    ...u,
    alumni: here(u.id),
    dept: here(u.id, dept),
    status: pages.get(u.id)?.status ?? "",
  })),
  columns: [
    { key: "rank_overall", label: "Overall" },
    { key: "name", label: "University", link: r => `wiki/universities/${r.id}` },
    { key: "rank_ai", label: "AI" },
    { key: "rank_systems", label: "Systems" },
    { key: "rank_theory", label: "Theory" },
    { key: "rank_interdisciplinary", label: "Interdisc." },
    { key: "country", label: "Country" },
    { key: "alumni", label: "Alumni" },
    { key: "dept", label: `${dept} alumni` },
    { key: "status", label: "My status" },
  ],
  filters: ["country", "status"],
  sort: { key: "rank_overall" },
})
```
