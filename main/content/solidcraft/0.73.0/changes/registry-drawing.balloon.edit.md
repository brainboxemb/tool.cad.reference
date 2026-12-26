{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.balloon.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.balloon.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.balloon.edit.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"balloon: its id; set: {at?: [x, y], tip?: [x, y] or null (manual arrow tip on paper in mm from the view's centre, or null to return it to its edge), along?: 0..1 or null, parts_list?: a table's id, or null to read the only list} → {balloon, changed: [fields]}. The part it numbers stays: to number another part, add a new one. One undo step, none when nothing changes; no model is evaluated."
```

**0.73.0**

```json
"balloon: its id; set: {at?: [x, y], the balloon's centre on paper in mm from the view's centre, tip?: [x, y] or null (manual arrow tip on paper in mm from the view's centre, or null to return it to its edge), along?: 0..1 or null, parts_list?: a table's id, or null to read the only list} → {balloon, changed: [fields]}. The part it numbers stays: to number another part, add a new one. One undo step, none when nothing changes; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
