{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.revision.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.revision.edit.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.revision.edit.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"row: a row's id; set: {revision?, description?, designer?, checker?, date?: each as typed (a revision is one line); hidden?: left out of the revision table} → {row, rows, next, changed: [fields], warnings?: a change to an issued row, whose copy keeps what it read}. One undo step, none when nothing changes."
```

**0.75.0**

```json
"row: a row's id; set: {revision?, description?, designer?, checker?, date?: each as typed (a revision is one line; a date as drawing.revision.add takes one); hidden?: left out of the revision table} → {row, rows, next, changed: [fields], warnings?: a change to an issued row, whose copy keeps what it read}. One undo step, none when nothing changes."
```

Native metadata comparison only; runtime compatibility is not verified.
