{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.conic — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.conic.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.conic.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Create", "in_menu": true, "label": "Conic Curve", "tab": "Sketch"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"start, end, apex: [x,y] or point refs; rho?: 0…1 (default 0.5: parabola). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

**0.73.0**

```json
"start, end, apex: [x,y] or point refs; rho?: 0…1 (default 0.5: parabola); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

Native metadata comparison only; runtime compatibility is not verified.
