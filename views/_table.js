// Filterable, sortable table for the pages in views/. Called as
//   await dv.view("views/_table", { rows, columns, filters, picks, sort })
//   rows:    plain objects
//   columns: [{ key, label, link?: row => vault path without .md, url?: true }]
//            `link` makes the cell a link to that page, but only if the page exists;
//            otherwise the cell is plain text. Nothing is ever created by clicking.
//   filters: keys that get a dropdown of their distinct values
//   picks:   starting dropdown values, e.g. { school_dept: "CSE" }
//   sort:    { key, desc }
const { rows, columns, filters = [], picks = {}, sort = {} } = input
const state = { key: sort.key, desc: !!sort.desc, text: "", picks: { ...picks } }
const blank = v => v === null || v === undefined || v === ""
const shown = (col, row) => (blank(row[col.key]) ? "" : String(row[col.key]))

const root = dv.container.createDiv({ cls: "csv-view" })
root.createEl("style", {
  text: `.csv-view-bar { display: flex; flex-wrap: wrap; gap: .5em; align-items: center; margin-bottom: .5em }
.csv-view-count { color: var(--text-muted); font-size: .9em }
.csv-view-scroll { overflow-x: auto }
.csv-view table { font-size: .9em; width: 100% }
.csv-view th { cursor: pointer; white-space: nowrap; user-select: none }`,
})

const bar = root.createDiv({ cls: "csv-view-bar" })
const search = bar.createEl("input", { type: "search", placeholder: "Search…" })
search.oninput = () => { state.text = search.value.toLowerCase(); draw() }
for (const key of filters) {
  const label = columns.find(c => c.key === key)?.label ?? key
  const select = bar.createEl("select", { cls: "dropdown" })
  select.createEl("option", { text: `All: ${label}`, value: "" })
  const values = [...new Set(rows.map(r => r[key]).filter(v => !blank(v)).map(String))]
    .sort((a, b) => a.localeCompare(b, undefined, { numeric: true }))
  for (const v of values) select.createEl("option", { text: v, value: v })
  select.value = state.picks[key] ?? ""
  select.onchange = () => { state.picks[key] = select.value; draw() }
}
const count = bar.createSpan({ cls: "csv-view-count" })
const table = root.createDiv({ cls: "csv-view-scroll" }).createEl("table")

function compare(a, b) {
  const x = a[state.key], y = b[state.key]
  if (blank(x) && blank(y)) return 0
  if (blank(x)) return 1
  if (blank(y)) return -1
  const order = typeof x === "number" && typeof y === "number"
    ? x - y
    : String(x).localeCompare(String(y), undefined, { numeric: true })
  return state.desc ? -order : order
}

function draw() {
  const visible = rows
    .filter(r => Object.entries(state.picks).every(([k, v]) => !v || String(r[k]) === v))
    .filter(r => !state.text || columns.some(c => shown(c, r).toLowerCase().includes(state.text)))
  if (state.key) visible.sort(compare)
  count.setText(`${visible.length} of ${rows.length}`)

  table.empty()
  const head = table.createEl("thead").createEl("tr")
  for (const col of columns) {
    const arrow = state.key === col.key ? (state.desc ? " ▼" : " ▲") : ""
    const th = head.createEl("th", { text: col.label + arrow })
    th.onclick = () => {
      state.desc = state.key === col.key ? !state.desc : false
      state.key = col.key
      draw()
    }
  }
  const body = table.createEl("tbody")
  for (const row of visible) {
    const tr = body.createEl("tr")
    for (const col of columns) {
      const td = tr.createEl("td")
      const text = shown(col, row)
      const path = col.link && col.link(row)
      if (path && app.vault.getAbstractFileByPath(path + ".md")) {
        // Obsidian opens .internal-link elements itself, hover preview included.
        td.createEl("a", { text, cls: "internal-link", href: path, attr: { "data-href": path } })
      } else if (col.url && text.startsWith("http")) {
        td.createEl("a", { text: "link", href: text, cls: "external-link" })
      } else {
        td.setText(text)
      }
    }
  }
}

draw()
