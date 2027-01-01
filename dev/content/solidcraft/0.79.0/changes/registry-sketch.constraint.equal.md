{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.constraint.equal — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-sketch.constraint.equal.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.constraint.equal.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"a, b: two lines, two circles/arcs or two ellipses (both half-axes alike) (in a 3D sketch, a drawn 3D line with any line or a drawn 3D arc with any circle or arc, 2D curves and model edges included); or curves: [2 to 200 lines, circles/arcs or ellipses, all of one kind], each made equal to the first, in one step, with no check for redundancy; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created); if_redundant?: \"refuse\" (in any case) turns away a constraint the sketch already determines. Without it the constraint is kept, and the reply adds redundant: true and determined_by: the constraints that determine it, as \"id (Name)\". A constraint on drawn 3D geometry is not checked"
```

**0.79.0**

```json
"a, b: two lines (same length), two circles/arcs (same radius), two ellipses (both half-axes alike), or a 2D line and a circular arc (the line matches the length along the arc). In 3D, a drawn 3D line with any line or a drawn 3D arc with any circle or arc, 2D curves and model edges included. Or curves: [a 2D pair as above, or 3 to 200 lines, circles/arcs or ellipses, all of one kind], each made equal to the first in one step, with no check for redundancy; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created); if_redundant?: \"refuse\" (in any case) turns away a constraint the sketch already determines. Without it the constraint is kept, and the reply adds redundant: true and determined_by: the constraints that determine it, as \"id (Name)\". A constraint on drawn 3D geometry is not checked"
```

Native metadata comparison only; runtime compatibility is not verified.
