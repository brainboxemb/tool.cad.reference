{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.trim — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-sketch.trim.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.trim.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"curve: id, at: [x,y] (the piece to remove: between the nearest crossings or points constrained onto the curve). Trimming a line, circle or arc that has offsets, or a piece of an offset's copy (from one curve, or from several lines and arcs), releases the offset first (offset_released: curve ids): each copy keeps following its source at the offset's distance, held by dimensions that keep the offset's parameter; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

**0.76.0**

```json
"curve: id, at: [x,y] (the piece to remove: between the nearest crossings or points constrained onto the curve). Trimming a line, circle or arc that has offsets, or a piece of an offset's copy (from one curve, or from several lines and arcs), releases the offset first (offset_released: curve ids): each copy keeps following its source at the offset's distance, held by dimensions that keep the offset's parameter. Cutting a curve of a sketch pattern releases the pattern (released_patterns: ids): the copies stay as ordinary geometry; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

Native metadata comparison only; runtime compatibility is not verified.
