{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drawing_sketch",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drawing_sketch.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drawing_sketch.json)

Drawing sketches \> The design sketch's commands on a drawing sketch

## Native reference text

### The design sketch's commands on a drawing sketch

A drawing sketch keeps the design sketch's own entities, constraints and
dimensions, so the design sketch's `sketch.*` commands edit it too: a
command names it with `"drawing_sketch": {"drawing", "view", "sketch"}`
in place of `"sketch"`, and its points are the sketch's own coordinates
(true size, in mm; the `drawing_sketch` query's `map` puts them on the
sheet). Each command that changes the sketch is one undo step, named as
the design sketch names it with the view and the drawing after it (`Add
Line to Sketch1 in view 1 of Drawing1`). Nothing of the design changes:
the sketch's driving values stay as written in the sketch, and no
parameter is added to the design. Projected curves stay fixed reference
curves, linked to the view's edges.

```json
{"cmd": "sketch.add_line", "drawing_sketch": {"drawing": "Drawing1", "view": 1, "sketch": 1},
 "start": [5, 5], "end": [15, 6]}
{"cmd": "sketch.add_dimension", "drawing_sketch": {"drawing": "Drawing1", "view": 1, "sketch": 1},
 "dimension": {"type": "length", "line": "c3"}, "value": "10 mm"}
{"query": "drawing_sketch", "drawing": "Drawing1", "view": 1, "sketch": 1, "form": "sketch"}
```

- The commands taken are those whose results a drawing sketch keeps
  (points, lines, circles and arcs with their constraints and
  dimensions): `add_point`, `add_line`, `rectangle`, `circle`, `arc`,
  `polygon`, `slot`, `add_constraint` (with `check` too), `add_dimension`,
  `set_dimension`, `set_driven`, `set_signed`, `set_diameter`,
  `set_dimension_text`, `set_active`, `remove`, `set_construction`,
  `set_fixed`, `drag`, `move`, `scale`, `offset`, `mirror`, `trim`,
  `extend`, `break`, `fillet`, `chamfer`, `extend_to_meet`,
  `separate_point`, `add_equal_spacing`, `edit_equal_spacing`,
  `auto_constrain` and the outline repairs `join_open_ends`,
  `close_with_line`, `remove_duplicates`, `merge_regions`,
  `fit_lines_and_arcs`, `check` and `clean_up`, each with the same fields
  as on a design sketch. Any other is refused in words, and so is an edit
  that would leave something else in the sketch. The JSON Schemas of these
  commands (`model_reference {"command": "sketch.add_line"}`) list
  `drawing_sketch` beside `sketch`: one of the two is given.
- A repair's `place`s are in the sketch's own coordinates, `[x, y, 0]`.
- An offset's curves are kept as plain curves, not linked to their
  source: `offset` takes `"constrained": false` and is refused without it.
- A value a command writes by another value of the same sketch (the later
  corners of one `chamfer` follow the first one's) is stored as what that
  value says, since a drawing sketch's values have no names.
- The answer is the design sketch's, with `drawing_sketch` in place of
  `sketch` and the degrees of freedom left (`dof`).
- The `drawing_sketch` query with `"form": "sketch"` answers the sketch
  in the `sketch` query's form (its entities with their solved geometry,
  constraints, dimensions with their expressions and what they measure,
  the solve's status and notices), with `drawing_sketch`, the view's
  `map`, the sketch's own `frame` (the XY plane) and the `projected`
  curves. A drawing sketch has no regions and no profiles.

Code: `core/model-api/src/drawing_sketch_editor.rs`, and
`core/model/src/document/sketch_redirect.rs` (the sketch edits of the
command go to the drawing sketch's definition in place of a sketch
feature). Tests:
`core/model-tests/drawing/src/drawing_sketch_5837_tests.rs`, through the
MCP server `tools/cli/mcp-drawing-sketch-test.py`.


## Drawing sketches

```json
{"cmd": "add_drawing_sketch", "drawing": "Drawing1", "view": 1, "project": true}
{"cmd": "edit_drawing_sketch", "drawing": "Drawing1", "view": 1, "sketch": 1, "edits": [{"op": "line", "points": [[40, 50], [60, 50]]}, {"op": "dimension_at", "at": [[50, 50]], "value": "10 mm"}]}
{"cmd": "delete_drawing_sketch", "drawing": "Drawing1", "view": 1, "sketch": 1}
{"query": "drawing_sketch", "drawing": "Drawing1", "view": 1, "sketch": 1}
```

The `drawing_sketch` query answers its curves (`"id"`, the sheet
geometry, `"width"`, `"pattern"`, `"construction"`, `"reference"`,
`"hidden"`; projected curves are the `"reference"` ones), points, constraints, dimensions (`"value"`,
`"driven"`, `"measured"`), hatches, the view's `map`, whether it shows
the 2D drafting (`model_space`), the degrees of freedom left (`dof`) and
`warnings`. The view's row in `drawing` and the
Drawings panel rows list its sketches.

### Drawing sketches > Editing overlays of a drawing sketch

The `drawing_sketch` query also answers what an open sketch's editing
overlays draw, in sheet millimetres. Everything is mapped
through the view's map and the sketch's turn point by point, so it lies
right at every view scale and turn:

- `marks`, in the same form as the `constraints` of `drafting_view`
  ([2D drafting](drafting.md)): `symbols` (each active constraint's
  `kind` as the sketch names it, beside each item it holds: a point,
  a line's or an arc's middle, a circle's rim at 45°; a coincidence at its
  point only; `state` `redundant` or `conflicting`), `dynamic` (each
  active dimension: `constraint` and `name` its id, `kind`, `expression`
  the driving value as written or what a driven one measures, `text` its
  label, `driven`, `text_at` where its value was placed, and `shape`:
  `linear {a, b, angle}` for lengths and distances, `angular {center,
  start, sweep, reach}` for angles, arc lengths and arc angles, `round
  {center, radius, diameter}` for radii and diameters; other kinds are
  not drawn), `fully_constrained` (the outlines of the sketch's own fully
  constrained curves, flat `x0, y0, x1, y1, …`), `fully`, `groups` and
  `unmet` (1 when the sketch does not solve, with no marks).

- `free`: the ids of the sketch's own curves (projected ones aside) that
  its constraints and dimensions do not yet hold in place.

```json
{"query": "drawing_sketch", "drawing": "Drawing1", "view": 1, "sketch": 1}
→ {…, "marks": {"symbols": [{"constraint": "k1", "kind": "horizontal", "entity": "c3", "at": [150, 200]}],
               "dynamic": [{"constraint": "k2", "kind": "length", "name": "k2", "expression": "10 mm",
                            "text": "10", "driven": false,
                            "shape": {"type": "linear", "a": [140, 200], "b": [160, 200], "angle": 0}}],
               "fully": 0, "groups": 1, "unmet": 0, …},
      "free": ["c3", "c6"], …}
```

The edits the overlays send are the ones above: a dragged point is
`move {point, to}`, a value edited in place is `set_value {dimension,
value}`, and a picked mark deleted is `delete {items}`. `hide` on a
projected curve stays refused: the curve is the view's own edge, which
the view draws and its annotations depend on.
