{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.group.make — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-sketch.group.make.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.group.make.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"curves: [ids] (from the selection: its curves, and a selected point as the origin; naming any curve of a text includes the whole text); scale?: fixed|free (default fixed: the group keeps its size, 3 degrees of freedom; free: its proportions, one length dimension sets its size, 4); origin?: point id the group origin goes on (default the curves' bounding-box centre); name? (at most 200 characters); show_constraints?: bool (default false: while the group is closed, the constraints and dimensions it holds are hidden). The curves keep their shape relative to each other and move as one; a construction line is added as the group's axis, from its origin along sketch +X: place the group with a coincident on the origin and turn it with parallel or an angle on the axis. Nothing moves. The constraints wholly inside the curves are held (kept, not solved) until Ungroup. Refused: curves in another group, projected curves, text on a path without its path, offset outputs, pattern geometry. Returns group, axis, origin, held, dof; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works"
```

**0.76.0**

```json
"curves: [ids] (from the selection: its curves, and a selected point as the origin; naming any curve of a text or sketch pattern includes the whole text or pattern); scale?: fixed|free (default fixed: the group keeps its size, 3 degrees of freedom; free: its proportions, one length dimension sets its size, 4); origin?: point id the group origin goes on (default the curves' bounding-box centre); name? (at most 200 characters); show_constraints?: bool (default false: while the group is closed, the constraints and dimensions it holds are hidden). The curves keep their shape relative to each other and move as one; a construction line is added as the group's axis, from its origin along sketch +X: place the group with a coincident on the origin and turn it with parallel or an angle on the axis. Nothing moves. The constraints wholly inside the curves are held (kept, not solved) until Ungroup. Refused: curves in another group, projected curves, text on a path without its path, offset outputs. Returns group, axis, origin, held, dof; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works"
```

Native metadata comparison only; runtime compatibility is not verified.
