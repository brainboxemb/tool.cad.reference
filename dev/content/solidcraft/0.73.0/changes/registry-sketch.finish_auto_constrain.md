{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.finish_auto_constrain — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.finish_auto_constrain.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.finish_auto_constrain.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Finish Sketch", "in_menu": true, "label": "Finish with AutoConstrain", "tab": "Sketch"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"like AutoConstrain, then Finish Sketch"
```

**0.73.0**

```json
"like AutoConstrain (tolerance?, angle_tolerance?, dimensions?, datum?), then Finish Sketch; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works"
```

Native metadata comparison only; runtime compatibility is not verified.
