---
cssclasses: [wide]
---

# Alumni

All alumni in `data/alumni.csv` (people from my school or network; optional, see `me/profile.md`). Universities in plain text aren't in the university list.

```dataviewjs
let alumni = []
try { alumni = (await dv.io.csv("data/alumni.csv"))?.array() ?? [] } catch (e) {}
if (!alumni.length) dv.paragraph("No data/alumni.csv (optional). It is kept out of git; see data/alumni.example.csv for the format.")
const names = new Map((await dv.io.csv("data/universities.csv")).array().map(u => [u.id, u.name]))

await dv.view("views/_table", {
  rows: alumni.map(a => ({ ...a, uni: names.get(a.university) ?? a.university_name })),
  columns: [
    { key: "name", label: "Name" },
    { key: "uni", label: "University", link: r => r.university ? `wiki/universities/${r.university}` : null },
    { key: "program", label: "Program" },
    { key: "target_program", label: "Field" },
    { key: "intake", label: "Intake" },
    { key: "school_dept", label: "Dept" },
    { key: "school_batch", label: "Batch" },
    { key: "email", label: "Email" },
    { key: "social", label: "Social", url: true },
  ],
  filters: ["school_dept", "program", "intake", "uni"],
  sort: { key: "uni" },
})
```
