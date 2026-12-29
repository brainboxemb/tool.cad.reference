{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.break — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-sketch.break.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.break.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"curve: id, at: [x,y] (split at the nearest crossing or constrained point on each side, keeping all pieces. At a shared end, the selected curve gets its own end there.) | points: [[x,y]…] (1…1000 positions projected onto the curve, with duplicates merged; a position on a point already held on the curve, such as a Divide Curve point, ends both pieces on that point; on a line or arc this includes a point held at another line's middle, such as a center rectangle's centre). A circle needs two distinct boundaries or projected points. A drawn 3D line or arc splits at the point of it over each place given, into lines or arcs of its circle; the new pieces are in created.wires; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

**0.76.0**

```json
"curve: id, at: [x,y] (split at the nearest crossing or constrained point on each side, keeping all pieces. At a shared end, the selected curve gets its own end there.) | points: [[x,y]…] (1…1000 positions projected onto the curve, with duplicates merged; a position on a point already held on the curve, such as a Divide Curve point, ends both pieces on that point; on a line or arc this includes a point held at another line's middle, such as a center rectangle's centre). A circle needs two distinct boundaries or projected points. A drawn 3D line or arc splits at the point of it over each place given, into lines or arcs of its circle; the new pieces are in created.wires. Breaking a circle of a sketch pattern releases the pattern (released_patterns: ids): the copies stay as ordinary geometry; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

Native metadata comparison only; runtime compatibility is not verified.
