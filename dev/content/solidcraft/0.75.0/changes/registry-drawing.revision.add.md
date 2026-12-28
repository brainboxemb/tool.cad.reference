{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.revision.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.revision.add.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.revision.add.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"set?: {revision?, description?, designer?, checker?, date?, hidden?}: the new row's texts (the revision, when not given, the next one: after the highest the drawing has given) → {row: its id, rows, next}. One undo step."
```

**0.75.0**

```json
"set?: {revision?, description?, designer?, checker?, date?, hidden?}: the new row's texts (the revision, when not given, the next one: after the highest the drawing has given; a date is saved as YYYY-MM-DD, read in the order of the drawing's `dates`, other text such as TBC as typed, and so is a date that isn't one day there, with a warning) → {row: its id, rows, next}. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
