{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.dimension.from_model — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-drawing.dimension.from_model.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.dimension.from_model.md)

[Current command](../commands/drawing.dimension.from_model.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.45.0**

```json
"view: a saved view's id; sketch?: a sketch's id or name (only its dimensions); feature?: a feature's id or name (only its own dimensions and its sketch's); body?: a body's name (only dimensions of features that made a face of it); the filters narrow together → {added: [{dimension, from}], skipped: [{from, reason, why, shown_as?}]}, in timeline order, then the sketch's own order: the model's own dimensions brought into the view as dimensions of the drawing, each placed where drawing.dimension.add places one (they can overlap: nothing is laid out). from is {kind: sketch, sketch, constraint} or {kind: feature, feature, param}. A sketch's Length, Distance, DistanceX, DistanceY, Radius, Diameter and Angle come in on a view that sees the sketch face on, found at the sketch's points on the model; an extrude's Distance comes in as the distance between its two caps. Each is kept only when it reads the model dimension's value. reason is one of a closed list: already_shown (a dimension of the drawing shows it: shown_as), not_supported, driven (a driven sketch dimension), not_face_on, not_found (no edge, corner or face, or several, at its points), not_drawn (the view doesn't draw its body), unmeasurable, value_differs (what was found reads another value), in_component (a sketch or feature of a placed component, not supported yet). Each model dimension shows once on the drawing: deleting its dimension frees it. One undo step; none when nothing is added."
```

**0.48.1**

```json
"view: a saved view's id; sketch?: a sketch's id or name (only its dimensions); feature?: a feature's id or name (only its own dimensions and its sketch's); body?: a body's name (only dimensions of features that made a face of it); the filters narrow together → {added: [{dimension, from}], skipped: [{from, reason, why, shown_as?}]}, in timeline order, then the sketch's own order: the model's own dimensions brought into the view as dimensions of the drawing, each placed where drawing.dimension.add places one (they can overlap: nothing is laid out). from is {kind: sketch, sketch, constraint} or {kind: feature, feature, param}. A sketch's Length, Distance, DistanceX, DistanceY, Radius, Diameter and Angle come in on a view that sees the sketch face on, found at the sketch's points on the model; an extrude's Distance comes in as the distance between its two caps, a box's Length, Width and Height as the distance between its two faces along x, y or z, a fillet's Radius and a hole's Diameter as the radial dimension of a circular edge of that size on a face it made. Each is kept only when it reads the model dimension's value. reason is one of a closed list: already_shown (a dimension of the drawing shows it: shown_as), not_supported, driven (a driven sketch dimension), not_face_on, not_found (no edge, corner or face, or several, at its points), not_drawn (the view doesn't draw its body), unmeasurable, value_differs (what was found reads another value), in_component (a sketch or feature of a placed component, not supported yet). Each model dimension shows once on the drawing: deleting its dimension frees it. One undo step; none when nothing is added."
```

Native metadata comparison only; runtime compatibility is not verified.
