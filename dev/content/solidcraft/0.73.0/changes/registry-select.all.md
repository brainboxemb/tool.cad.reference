{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "select.all — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-select.all.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/select.all.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
""
```

**0.73.0**

```json
"sheet?: with a drawing open, no sketch open and the model not focused, the sheet by its id or its one name (default: the drawing's first sheet; refused otherwise) → selected: how many items are selected now. Replaces the selection: in an open sketch, its curves (construction ones too) and its points on no curve, not projected geometry or the origin; else, with a drawing open and the model not focused, the views, dimensions, balloons, notes, revision tags and tables on that sheet (not placed images); else every shown body. Refused past 10,000 sketch or drawing items; not an undo step"
```

Native metadata comparison only; runtime compatibility is not verified.
