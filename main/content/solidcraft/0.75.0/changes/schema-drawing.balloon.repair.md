{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.balloon.repair — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.balloon.repair.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.balloon.repair.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/DrawingReferencePick/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/DrawingReferencePick/description `

**0.74.0**

```json
"What a reference names now: {edge: an edge}, {corner: a corner} or {face: a face}, each as drawing.dimension.add takes it but without path (the reference keeps its own); a candidate inspect lists is one as it stands."
```

**0.75.0**

```json
"What a reference names now: {edge: an edge}, {corner: a corner} or {face: a face}, each as drawing.dimension.add takes it but without path (the reference keeps its own); a candidate inspect lists is one as it stands. A centre annotation is named again by {centre: {mark}, {line_end: {line, end}}, {line}, {circle} or {radius: {circle, hole}}}, each by its id."
```

Native metadata comparison only; runtime compatibility is not verified.
