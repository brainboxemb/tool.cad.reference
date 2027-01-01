{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.repair — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.dimension.repair.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.repair.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"dimension: its id, one that reads lost or ambiguous; slot: which of its references, a or b (a linear dimension's corners, an angle's lines, the faces of silhouettes or of faces), edge (a length's or a radial one's), face (a cylinder's, a sphere's or a cone's), origin (a set's), a chain's point or a set's target by its number from 0, circle (a pitch one's), or a or b (a dimension between centres' ends, an angle's lines between centre lines), one that no longer finds the one thing it names; pick: what that reference names now, {edge}, {corner} or {face} (an angle's axis takes a face of its cylinder or cone, its edge an edge), each as add takes it but without path (it keeps its own), or for a deleted centre annotation another of the same view by its id, {centre: {mark}, {line_end: {line, end: a or b}}, {line}, {circle} or {radius: {circle, hole}}}, as add names them; a candidate inspect lists of the slot's kind passes back as it stands → what drawing.dimension.inspect answers for it. Saved by name; its id, view, place and settings stay, and one the view can't measure is refused. One undo step; no model is evaluated."
```

**0.79.0**

```json
"dimension: its id, one that reads lost or ambiguous; slot: which of its references, a or b (a linear dimension's corners, an angle's lines, the faces of silhouettes or of faces), edge (a length's or a radial one's), face (a cylinder's, a sphere's or a cone's), origin (a set's), a chain's point or a set's target by its number from 0, circle (a pitch one's), or a or b (a dimension between centres' ends, an angle's lines between centre lines), one that no longer finds the one thing it names; pick: what that reference names now, {edge}, {corner} or {face} (an angle's axis takes a face of its cylinder or cone, its edge an edge), each as add takes it but without path (it keeps its own), or for a deleted centre annotation another of the same view by its id, {centre: {mark}, {line_end: {line, end: a or b}}, {line}, {circle} or {radius: {circle, hole}}}, as add names them; a candidate inspect lists of the slot's kind passes back as it stands → what drawing.dimension.inspect answers for it. Saved by name; its id, view, place and settings stay, and one the view can't measure is refused. Unless the pick is what the sketch dimension it was brought in from measures, it no longer shows that one's tolerance (a warning says so). One undo step; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
