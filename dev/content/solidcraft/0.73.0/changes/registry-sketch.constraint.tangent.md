{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.constraint.tangent — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.constraint.tangent.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.constraint.tangent.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Constrain", "in_menu": false, "label": "Tangent", "tab": "Sketch"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"a, b: curves or sketch axes (x / y: the sketch's own axes, unless a curve has that id; an axis becomes a linked construction line on it, reported in created), or the end point of a line or an arc: that end then lies on the other curve (or on the other end point), and its curve is tangent there, in one step (`constraints` lists both); in a 3D sketch, a drawn 3D line and a drawn 3D arc that meet at an end (the line leaves the arc the way it runs on); any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created)"
```

**0.73.0**

```json
"a, b: curves or sketch axes (x / y: the sketch's own axes, unless a curve has that id; an axis becomes a linked construction line on it, reported in created), or the end point of a line or an arc: that end then lies on the other curve (or on the other end point), and its curve is tangent there, in one step (`constraints` lists both); in a 3D sketch, a drawn 3D line, arc or control-point spline (or its end) with another curve (a 2D line, circle or arc, a picked or included model edge, or a drawn 3D arc or line; a drawn 3D line and drawn 3D arc given as whole curves must meet at an end) or with a plane (`xy` / `yz` / `xz`, a construction plane's name, or `{face: [x,y,z], body?}` on a planar model face); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created); if_redundant?: \"refuse\" (in any case) turns away a constraint the sketch already determines. Without it the constraint is kept, and the reply adds redundant: true and determined_by: the constraints that determine it, as \"id (Name)\". A constraint on drawn 3D geometry is not checked"
```

Native metadata comparison only; runtime compatibility is not verified.
