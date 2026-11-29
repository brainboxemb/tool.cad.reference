{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "move_occurrence",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/move_occurrence.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/move_occurrence.json)

Feature definitions \> move, align, scale

## Native reference text

### move, align, scale

```json
{"type": "move", "bodies": ["F2.b0"], "copy": false,
 "transform": {"type": "translate_xyz", "x": 10, "y": 5, "z": 0}}
```

`transform`: `{"type": "free", "matrix": [[r00, r01, r02, tx], [r10, …],
[r20, …]]}` (a rotation and a translation), `translate_xyz` (`x`, `y`,
`z`), `translate_along` (`axis`, `distance`), `rotate` (`axis`, `angle`,
right-handed), `point_to_point` (`from`, `to`), `point_to_position`
(`point`, `x`, `y`, `z`). A moved body keeps its id and face names; with
`copy` the moved copies are new bodies `<move>.b<j>` with faces
`<move>:inst1(<face>)` (a copy that does not move is a copy and paste).
A rotation and a translation (a `move` or an `align`) place the body as
a location on its own shape (mitcad#838, `Kernel::move_shape`): its faces
keep their geometry and the display meshes they have, so the view meshes
nothing again; the body before the move is not changed. A mirror or a
scale makes a transformed copy.

A point or an axis may be geometry of another component, picked where an
occurrence shows it (mitcad#699): `from_occurrence`, `to_occurrence`,
`point_occurrence` or `axis_occurrence` beside the reference is that
occurrence's absolute path from the root (`"O1/O4"`; `""` the root), as
`pattern_at_points` gives its points' occurrences. `move`,
`move_occurrence` and `move_face` take them alike:

```json
{"type": "move_occurrence", "occurrences": ["O2"],
 "transform": {"type": "point_to_point",
   "from": {"body": "F2.b0", "vertex": "V{…}"}, "from_occurrence": "O2",
   "to": {"body": "F2.b0", "vertex": "V{…}"}, "to_occurrence": "O1"}}
```

The reference is resolved in the component the path ends in (a vertex
of its body, a sketch point or construction point of it), placed where
the occurrence puts it at the feature's point of the timeline, and taken
into the coordinates of the feature's component (its first occurrence).
So two copies of one component are told apart, and the move follows when
either occurrence moves later. A point on an occurrence the feature
itself moves is where it was before this motion. Sketches and
construction geometry must be in the component the path ends in
(`Sketch1 is in B, not in Root`); a path that leads nowhere fails the
feature. Without an occurrence a reference is in the feature's
component's coordinates, as in earlier versions (and a body of another
component fails the feature: `body F2.b0 (from Extrude1) belongs to
Part; …`); definitions are written back without the fields they did not
have. Moving an occurrence a path runs through to another parent is
refused. Tests: `core/model-tests/assembly/src/component_tests.rs`
(`a_move_of_an_occurrence_takes_points_where_their_occurrences_place_them`,
`a_move_of_an_occurrence_tells_the_copies_of_a_component_apart`,
`a_move_takes_a_sketch_point_of_another_component_by_its_occurrence`,
`a_move_without_occurrences_takes_its_points_in_its_component_as_before`).

```json
{"type": "align", "bodies": ["F2.b0"],
 "from": {"type": "plane", "plane": {"body": "F2.b0", "face": "F2:start(…)"}},
 "to": {"type": "plane", "plane": "xy"}, "flip": false, "angle": 0}
```

`from` and `to` are `{"type": "point", "point": …}`, `{"type": "axis",
"axis": …}` or `{"type": "plane", "plane": …}`: a point goes onto a
point, line or plane; an axis onto an axis (direction and line; circle
centres meet); a plane onto a plane with the normals opposite (faces
against each other) and origins together (a face's middle). `flip` turns
the moved geometry over; `angle` turns about the target axis or normal.

```json
{"type": "scale", "bodies": ["F2.b0"], "point": "origin",
 "scale": {"type": "uniform", "factor": 2}}
```

`scale`: `{"type": "uniform", "factor"}` or `{"type": "non_uniform", "x",
"y", "z"}` along the model axes; factors greater than zero. A non-uniform
scale turns faces into B-splines (names stay).
