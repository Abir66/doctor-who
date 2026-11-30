---
cssclasses: [wide]
---

# Areas

The official research areas (`data/areas.csv`). The table below ranks universities within one area by CSRankings paper count, papers 2016–2026. Pick an area from the dropdown.

```dataviewjs
const areas = (await dv.io.csv("data/areas.csv")).array()
dv.table(["ID", "Area", "Group", "Ranked"],
  areas.map(a => [a.id, a.label, a.group, a.counted === "yes" ? "yes" : "no (not a CSRankings area)"]))
```

## Universities by area

```dataviewjs
const areas = new Map((await dv.io.csv("data/areas.csv")).array().map(a => [a.id, a]))
const names = new Map((await dv.io.csv("data/universities.csv")).array().map(u => [u.id, u.name]))
const counts = (await dv.io.csv("data/university_area_counts.csv")).array()

const byArea = {}
for (const c of counts) (byArea[c.area] ??= []).push(c)
const rows = []
for (const [area, list] of Object.entries(byArea)) {
  list.sort((a, b) => b.count - a.count)
  list.forEach((c, i) => rows.push({
    rank: i + 1,
    university: c.university,
    name: names.get(c.university),
    area: areas.get(area)?.label ?? area,
    group: areas.get(area)?.group,
    count: Math.round(c.count * 10) / 10,
  }))
}

await dv.view("views/_table", {
  rows,
  columns: [
    { key: "rank", label: "#" },
    { key: "name", label: "University", link: r => `wiki/universities/${r.university}` },
    { key: "area", label: "Area" },
    { key: "group", label: "Group" },
    { key: "count", label: "Paper count" },
  ],
  filters: ["area", "group"],
  picks: { area: "Machine learning" },
  sort: { key: "rank" },
})
```
