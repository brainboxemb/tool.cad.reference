{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.dimension.repair — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.dimension.repair.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.repair.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"dimension: its id, one that reads lost or ambiguous; slot: which of its references, a or b (a linear dimension's corners, an angle's edges, the faces of silhouettes or of faces), edge (a length's or a radial one's), face (a cylinder's, a sphere's or a cone's), origin (a set's) or a chain's point or a set's target by its number from 0, one that no longer finds the one thing it names; pick: what that reference names now, {edge}, {corner} or {face}, each as add takes it but without path (it keeps its own); a candidate inspect lists of the slot's kind passes back as it stands → what drawing.dimension.inspect answers for it. Saved by name; its id, view, place and settings stay, and one the view can't measure is refused. One undo step; no model is evaluated."
```

**0.73.0**

```json
"dimension: its id, one that reads lost or ambiguous; slot: which of its references, a or b (a linear dimension's corners, an angle's lines, the faces of silhouettes or of faces), edge (a length's or a radial one's), face (a cylinder's, a sphere's or a cone's), origin (a set's) or a chain's point or a set's target by its number from 0, one that no longer finds the one thing it names; pick: what that reference names now, {edge}, {corner} or {face} (an angle's axis takes a face of its cylinder or cone, its edge an edge), each as add takes it but without path (it keeps its own); a candidate inspect lists of the slot's kind passes back as it stands → what drawing.dimension.inspect answers for it. Saved by name; its id, view, place and settings stay, and one the view can't measure is refused. One undo step; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
