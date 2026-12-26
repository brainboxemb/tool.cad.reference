{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.group.ungroup — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.group.ungroup.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.group.ungroup.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"group: id. Turns the group back into plain geometry, its axis staying as a plain construction line. Its held constraints that hold where the geometry is now drive again (a free group's dimensions that are plain numbers scale with it first); the others (a turned group's horizontals, a resized group's dimensions driven by parameters) are removed. Returns curves (the former members), restored and dropped (constraint ids)"
```

**0.73.0**

```json
"group: id. Turns the group back into plain geometry, its axis staying as a plain construction line. Its held constraints that hold where the geometry is now drive again (a free group's dimensions that are plain numbers scale with it first); the others (a turned group's horizontals, a resized group's dimensions driven by parameters) are removed. Returns curves (the former members), restored and dropped (constraint ids); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works"
```

Native metadata comparison only; runtime compatibility is not verified.
