---
other_names:
area:
updated:
---

# {{title}}

## What it is
<!-- One paragraph, and how it relates to my interests. -->

## Professors

```dataview
TABLE university, fit, status
FROM "wiki/professors"
WHERE contains(topics, this.file.link)
SORT fit ASC
```

## Key papers
