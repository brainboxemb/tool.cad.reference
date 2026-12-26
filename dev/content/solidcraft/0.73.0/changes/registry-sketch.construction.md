{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.construction — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.construction.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.construction.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Constrain", "in_menu": true, "label": "Normal/Construction", "tab": "Sketch"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"curves: [ids], value?: bool (default: construction unless all of them already are)"
```

**0.73.0**

```json
"curves?: [ids], points?: [point ids], at least one of them (a construction point is left out of a Hole made from the whole sketch; the origin never changes); value?: bool (default: construction unless all of them already are; a control polygon segment stays construction). A centerline made construction stops being one, and a line made normal becomes finite → changed: how many curves and points changed, construction: whether they are construction now; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works"
```

Native metadata comparison only; runtime compatibility is not verified.
