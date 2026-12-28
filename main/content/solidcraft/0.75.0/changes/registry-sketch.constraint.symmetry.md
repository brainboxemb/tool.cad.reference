{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "sketch.constraint.symmetry — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-sketch.constraint.symmetry.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.constraint.symmetry.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"a, b: two points or two curves (circles/arcs mirror their centres); mode?: endpoints mirrors line ends, lines mirrors two supporting lines about an axis and leaves their ends free to slide (left out: endpoints, or lines for two lines whose ends cannot mirror, such as lines with different dimensioned lengths); line: symmetry line id, or x / y for the sketch's own axes (a curve with that id wins; an axis becomes a linked construction line on it, reported in created); or point (or a point id as line, \"origin\" too): symmetric about that point, each pair joined by a construction line it is the midpoint of; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created)"
```

**0.75.0**

```json
"a, b: two points or two curves (circles/arcs mirror their centres); mode?: endpoints mirrors line ends, lines mirrors two supporting lines about an axis and leaves their ends free to slide (left out: endpoints, or lines for two lines whose ends cannot mirror, such as lines with different dimensioned lengths); line: symmetry line id, or x / y for the sketch's own axes (a curve with that id wins; an axis becomes a linked construction line on it, reported in created), or for 3D points, lines, arcs and splines a plane: xy / yz / xz, a construction plane's name, or {face: [x,y,z], body?} on a planar model face; or point (or a point id as line, \"origin\" too): symmetric about that point, each pair joined by a construction line it is the midpoint of; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created)"
```

Native metadata comparison only; runtime compatibility is not verified.
