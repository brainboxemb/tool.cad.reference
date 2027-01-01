{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.attach — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.dimension.attach.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.attach.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"dimension: its id; slot: which of its references, as repair names them, and a length's two ends `a` (its first end as measured) and `b`; pick: what that reference goes onto, {edge}, {corner} or {face}, each as add takes it, path? included; dry_run?: true to answer what it would make, changing nothing → what drawing.dimension.inspect answers for it. A reference that reads moves as well as a lost or ambiguous one, and it is named as add names a pick. A corner for a length's end makes it a linear dimension from its other end, measured the way the length was (an aligned, projected length along the line its view showed); two silhouettes of one cylinder make its cylinder dimension, as add has it. Its id, view, place and settings stay; one its view can't measure, or on a part it doesn't draw, is refused in add's words. Saved by name. One undo step, none when nothing changes; no model is evaluated."
```

**0.79.0**

```json
"dimension: its id; slot: which of its references, as repair names them, and a length's two ends `a` (its first end as measured) and `b`; pick: what that reference goes onto, {edge}, {corner} or {face}, each as add takes it, path? included; dry_run?: true to answer what it would make, changing nothing → what drawing.dimension.inspect answers for it. A reference that reads moves as well as a lost or ambiguous one, and it is named as add names a pick. A corner for a length's end makes it a linear dimension from its other end, measured the way the length was (an aligned, projected length along the line its view showed); two silhouettes of one cylinder make its cylinder dimension, as add has it. Its id, view, place and settings stay; one its view can't measure, or on a part it doesn't draw, is refused in add's words. Saved by name. On something else, it no longer shows the tolerance of the sketch dimension it was brought in from (a warning says so). One undo step, none when nothing changes; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
