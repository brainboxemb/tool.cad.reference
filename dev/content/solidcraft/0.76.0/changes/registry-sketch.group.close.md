{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.group.close — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-sketch.group.close.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.group.close.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"group?: id (default the sketch's open group). Captures the open group's new shape into the same group, relative to its axis, which did not move: the curves drawn while it was open join it (`added`; projected curves, offset outputs, pattern geometry and text on a path outside the group stay outside: `left_out`), and the constraints wholly inside it are held again. Constraints from outside onto its axis or its points stay as they are. A group left with no curve goes with its axis (`removed`). Returns group, held, added, left_out?, removed?, dof; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works"
```

**0.76.0**

```json
"group?: id (default the sketch's open group). Captures the open group's new shape into the same group, relative to its axis, which did not move: the curves drawn while it was open join it (`added`; projected curves, offset outputs, patterns spanning outside the group and text on a path outside the group stay outside: `left_out`), and the constraints wholly inside it are held again. Constraints from outside onto its axis or its points stay as they are. A group left with no curve goes with its axis (`removed`). Returns group, held, added, left_out?, removed?, dof; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works"
```

Native metadata comparison only; runtime compatibility is not verified.
