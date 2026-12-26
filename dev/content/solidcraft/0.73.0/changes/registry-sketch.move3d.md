{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.move3d — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.move3d.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.move3d.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"wire: drawn 3D curve or point id, index?: fit point, or control point of a control point spline (default 0) | point: a point on the sketch plane (`l1.end`, `p3`: a line's or an arc's end, a fit point of a spline, a lone point; needs 3D Sketch on); to: [x,y,z] | by: [dx,dy,dz] (world); points joined to it move too, and the sketch's 3D constraints are solved with the moved point held where it was put (refused when they cannot hold it there, or when it is fixed). A `point` on the plane first turns the lines, arcs and fit-point splines through it (or the lone point) into drawn 3D curves through the same places (an arc into an exact 3D arc), which `curves` lists (`wire` and `index` say where the point is now); their constraints and dimensions go. Circles, ellipses, conics and control-point or closed splines through it, and an arc's centre, are refused"
```

**0.73.0**

```json
"wire: drawn 3D curve or point id, index?: fit point, or control point of a control point spline (default 0) | point: a point on the sketch plane (`l1.end`, `p3`: a line's or an arc's end, a fit point of a spline, a lone point; needs 3D Sketch on); to: [x,y,z] | by: [dx,dy,dz] (world); points joined to it move too, and the sketch's 3D constraints are solved with the moved point held where it was put (refused when they cannot hold it there, or when it is fixed). A `point` on the plane first turns the lines, arcs and fit-point splines through it (or the lone point) into drawn 3D curves through the same places (an arc into an exact 3D arc), which `curves` lists (`wire` and `index` say where the point is now); their constraints and dimensions go. Circles, ellipses, conics and control-point or closed splines through it, and an arc's centre, are refused; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works"
```

Native metadata comparison only; runtime compatibility is not verified.
