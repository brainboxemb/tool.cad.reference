{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.slot.center_to_center — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.slot.center_to_center.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.slot.center_to_center.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Create", "in_menu": true, "label": "Center to Center Slot", "tab": "Sketch"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"p0, p1: arc centres (a coordinate may be an expression over the design's parameters, such as [\"-L/4\", 0]: the point is then fixed and follows them) (the first arc in the returned curves is at the p1 end, the second at the p0 end), width: number or expression (an expression naming a parameter is a dimension driven by it); returns centre_line (construction, between the arc centres) and middle (the point held at its midpoint); connect?: bool (default true: a new point landing exactly on an existing point, the origin too, is joined to it: merged into it when neither point is special (the origin, linked, fixed, placed by or named in expressions, owned by a pattern or offset), otherwise made coincident with it; a point placed by expressions is not joined; `sketch.point` with an `id` keeps its point and makes it coincident). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

**0.73.0**

```json
"p0, p1: arc centres (a coordinate may be an expression over the design's parameters, such as [\"-L/4\", 0]: the point is then fixed and follows them) (the first arc in the returned curves is at the p1 end, the second at the p0 end), width: number or expression (an expression naming a parameter is a dimension driven by it); returns centre_line (construction, between the arc centres) and middle (the point held at its midpoint); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; connect?: bool (default true: a new point landing exactly on an existing point, the origin too, is joined to it: merged into it when neither point is special (the origin, linked, fixed, placed by or named in expressions, owned by a pattern or offset), otherwise made coincident with it; a point placed by expressions is not joined; `sketch.point` with an `id` keeps its point and makes it coincident). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

Native metadata comparison only; runtime compatibility is not verified.
