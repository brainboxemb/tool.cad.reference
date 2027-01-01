{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.note.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.note.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.note.edit.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"note: its id; set: {at?: [x, y], content?, cap_mm?: a height, or null for the drawing's, wrap_mm?: a width, or null for lines as long as their text, align?: left, centre or right, branches?: {remove?: [numbers from 0 as the list is now, each once], add?: [{edge}, {corner} or {centre}], after those that stay}} → {note, changed: [fields]}. What it belongs to stays: to point at something else, add a new one. One undo step, none when nothing changes; no model is evaluated."
```

**0.79.0**

```json
"note: its id; set: {at?: [x, y], content?, cap_mm?: a height, or null for the drawing's, wrap_mm?: a width, or null for lines as long as their text, align?: left, centre or right, rotation?: degrees anticlockwise about `at`, 0 for level, branches?: {remove?: [numbers from 0 as the list is now, each once], add?: [{edge}, {corner} or {centre}], after those that stay}} → {note, changed: [fields]}. What it belongs to stays: to point at something else, add a new one. One undo step, none when nothing changes; only a branch added on a view of another configuration evaluates, a scratch copy of the design."
```

Native metadata comparison only; runtime compatibility is not verified.
