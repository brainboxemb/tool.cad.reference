{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.note.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-drawing.note.edit.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.note.edit.md)

[Current command](../commands/drawing.note.edit.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.45.0**

```json
"note: its id; set: {at?: [x, y], content?, cap_mm?: a height, or null for the drawing's, branches?: {remove?: [numbers from 0 as the list is now, each once], add?: [{edge} or {corner}], after those that stay}} → {note, changed: [fields]}. What it belongs to stays: to point at something else, add a new one. One undo step, none when nothing changes; no model is evaluated."
```

**0.48.1**

```json
"note: its id; set: {at?: [x, y], content?, cap_mm?: a height, or null for the drawing's, align?: left, centre or right, branches?: {remove?: [numbers from 0 as the list is now, each once], add?: [{edge} or {corner}], after those that stay}} → {note, changed: [fields]}. What it belongs to stays: to point at something else, add a new one. One undo step, none when nothing changes; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
