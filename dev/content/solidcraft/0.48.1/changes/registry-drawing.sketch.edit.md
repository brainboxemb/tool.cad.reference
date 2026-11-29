{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.sketch.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-drawing.sketch.edit.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.sketch.edit.md)

[Current command](../commands/drawing.sketch.edit.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.45.0**

```json
"sketch: exact encoded sketch id in the open drawing. Enters that sheet sketch without changing its data or the source design."
```

**0.48.1**

```json
"sketch: exact encoded sketch id in the open drawing; view?: matching open Sheet tile (headless calls omit it). Returns sketching_view for hosted edits, distinct from the encoded drawing view in the reply's view field. Enters that sketch (a sheet's in paper XY millimetres, a drawing view's in model millimetres in its plane) without changing its data or the source design."
```

Native metadata comparison only; runtime compatibility is not verified.
