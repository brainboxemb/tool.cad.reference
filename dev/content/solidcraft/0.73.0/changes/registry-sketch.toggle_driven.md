{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.toggle_driven — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.toggle_driven.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.toggle_driven.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"constraint: dimension id, driven?: bool (default toggles); a driving dimension gets a parameter with its current value"
```

**0.73.0**

```json
"constraint: dimension id, driven?: bool (default toggles), name?: a read-only parameter that holds the value while the dimension is driven; a driving dimension gets a parameter with its current value, named as its read-only parameter was when it had one; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. A blank `name` is ignored. Any other `name` is refused in a sheet sketch, and ignored when the dimension is driving after the call. Otherwise `name` is refused when it is not a valid parameter name or another parameter has it. When a dimension that stays driven already has a read-only parameter, `name` renames that parameter. Making a dimension driving (driven: false, or a toggle of a driven one) works only in the sketch being edited, because its check reads that sketch → constraint, driven, param? (the read-only parameter's name, when the call gives `name` and the dimension is driven after it), sketch"
```

Native metadata comparison only; runtime compatibility is not verified.
