{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.constraint.vertical — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.constraint.vertical.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.constraint.vertical.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Constrain", "in_menu": true, "label": "Vertical", "tab": "Sketch"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"line: id | points: [a, b] (point ids or {midpoint: line_id}, as for sketch.constraint.horizontal_vertical); makes the line vertical, or one point plumb above the other, whichever way the line or points run now"
```

**0.73.0**

```json
"line: id | points: [refs] (2 to 200 distinct point ids or {midpoint: line_id}, as for sketch.constraint.horizontal_vertical); makes the line vertical, or all points share one x coordinate, whichever way the line or points run now; for more than two points, redundant and determined_by in the reply describe only the first pair; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; if_redundant?: \"refuse\" (in any case) turns away a constraint the sketch already determines. Without it the constraint is kept, and the reply adds redundant: true and determined_by: the constraints that determine it, as \"id (Name)\". A constraint on drawn 3D geometry is not checked"
```

Native metadata comparison only; runtime compatibility is not verified.
