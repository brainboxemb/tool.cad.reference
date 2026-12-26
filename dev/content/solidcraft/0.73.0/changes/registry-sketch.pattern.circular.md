{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.pattern.circular — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.pattern.circular.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.pattern.circular.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Pattern", "in_menu": false, "label": "Circular", "tab": "Sketch"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"entities: [ids], center: [x,y] or point ref, count: 2…500 (number or unitless expression, retained through edits), angle?: total deg, number or expression (default 360); alignment?: left|center|right (default right); reversed?: bool (default false). Quantity includes the original. Center balances copies around it; reversed flips the direction and extra side for even totals. Partial arcs span angle with angle/(count-1) spacing; full turns use angle/count. Adds associative pattern constraints; a coordinate center creates a constrainable point. Returns pattern and center ids. pattern?: existing pattern id to edit (omitted values retained; surviving instance ids retained). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

**0.73.0**

```json
"entities: [ids], center: [x,y] or point ref, count: a whole number 1…500 (1 keeps the original alone, no copy) or a unitless expression that works out to a whole number 2…500 (retained through edits), angle?: total deg, number or expression (default 360); alignment?: left|center|right (default right); reversed?: bool (default false). Quantity includes the original. Center balances copies around it; reversed flips the direction and extra side for even totals. Partial arcs span angle with angle/(count-1) spacing; full turns use angle/count. Adds associative pattern constraints; a coordinate center creates a constrainable point. Returns pattern and center ids. pattern?: existing pattern id to edit (omitted values retained; surviving instance ids retained); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

Native metadata comparison only; runtime compatibility is not verified.
