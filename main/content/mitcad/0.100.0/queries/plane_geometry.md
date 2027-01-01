{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "plane_geometry",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/plane_geometry.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/plane_geometry.json)

Visibility and display \> Selectable bodies, sketches and occurrences

## Native reference text

### Selectable bodies, sketches and occurrences

| Command | Fields | Result |
|---|---|---|
| `set_selectable` | `body` (`F2.b0`) or `sketch` (`F4`, a 2D or 3D sketch), at most one; `occurrence` (the occurrence that places it, a path from the root, `O1/O4`; empty or left out for the root's; with neither `body` nor `sketch`: the occurrence itself); `selectable` | undo step `Make Body1 Unselectable` / `Make Body1 Selectable` (`Make Part:1 Unselectable` for an occurrence, by its name). Refused: both `body` and `sketch`, neither with an empty `occurrence`, a body that is not there at the marker, a feature that is no sketch, an occurrence path that is not placed |

- A body's, a sketch's or a component row's **Selectable**: the
  application's view does not pick an unselectable item's geometry in
  that occurrence (its faces, edges, vertices and the body; a sketch's
  profiles, curves and points; for an occurrence, everything it places,
  the occurrences inside it too), whatever the filter, Shift or a
  command's input takes; the item stays shown as its light bulb says, and
  its definition and geometry stay as they are. Each entry is one
  occurrence's: of a component placed twice, the other occurrence stays
  selectable.
- **A whole occurrence** (`{"cmd": "set_selectable", "occurrence": "O1",
  "selectable": false}`) turned unselectable adds only its own entry; the
  view then picks nothing it places, whatever the entries inside it say,
  and those entries stay. Turned selectable again, its own entry and
  every entry inside it go in the same undo step (a body's or a sketch's
  entry in that occurrence and any entry of an occurrence inside it,
  `Unselectable::within`), so that the view picks all it places again;
  nothing changes, and no undo step is made, while none of them is there.
- Display state as the folders' eyes (`document/selectable.rs`, kept in
  `DisplayState::unselectable`): kept in the design file as `"display":
  {"unselectable": [{"body": "F2.b0"}, {"sketch": "F4", "occurrence":
  "O1"}, {"occurrence": "O3"}]}` (left out while there is none).
- The `document` query's `display` has `"unselectable"` with the same
  entries while there are any: only those that are there at the marker (a
  body that exists, a sketch in the design, an occurrence path that is
  placed), so a deleted body or occurrence leaves no entry, and Undo
  brings it back.
- The entries stay on the same parts through Make Unique, Reparent
  Occurrence, Move Features into a Component, Replace with a Link and
  Discard History ([Component links in copies and
  moves](assemblies.md#component-links-in-copies-and-moves)).
- The body geometry in a sketch's plane (`plane_geometry`,
  [Body geometry in a sketch's plane](sketch-projections.md#body-geometry-in-a-sketchs-plane))
  leaves an unselectable body out at that occurrence (every body of an
  unselectable occurrence), as it leaves out what Isolate hides: the
  sketch tools neither pick nor snap to its edges; `plane_geometry_key`
  changes with it.

Code: `core/model/src/document/selectable.rs` (`Document::set_selectable`,
`Document::unselectable`, `body_unselectable`,
`Unselectable::is_occurrence`), the check in `plane_geometry.rs`
(`plane_inputs`). Tests:
`core/model-tests/api/src/selectable_3244_tests.rs` (display state, undo
labels, Undo and Redo, the design file, the refusals, one occurrence of
two, `plane_geometry` and its key),
`core/model-tests/assembly/src/selectability_tests.rs` (whole
occurrences), the app's unit test `browser_unselectable` and the Linux UI
test `ui-selectable` (the view's picks; app/COMMANDS.md, "Selectable
bodies and sketches" and "Selectable components and the view's
Selectable").


## Scripts

A spline in a query's answer (`degree`, `control`, `weights`, `knots`, as
the `sketch` and `plane_geometry` queries give a curve) is compared by
where it runs with `"runs"` in its expected geometry:
`{"geometry": {"runs": {"ends": [[52, 6], [68, 6]], "through": [[60, 10]],
"length": 18.5459}}}`: its two ends in either order, points it passes
through (the nearest point of the curve) and its length, each within the
`"runs"` object's own `"tolerance"` in millimetres (default 1e-6), not the
expectation's relative one. A spline the kernel approximates (where two
surfaces cross) has other control points, knots and parameters on another
platform along the same path, so an expectation names where it runs
instead of pinning those (`cli.plane_geometry_bodies`). Lines, circles,
arcs and vertices are compared by their values.

### Sketch commands > Sketches on round faces

`plane` in `sketch.create` (and `sketch.redefine_plane`) takes
`{"face": "F2:side(c1)", "body": "F2.b0", "developed": {"angle": 0.5}}`
(`body` optional, `angle` radians, default 0) for a cylindrical or conical
face of the bodies before the sketch (faces that are general cones and
cylinders: [Surface Loft to a point from curves or edges; sketches on
general cones and
cylinders](sweeps-surfaces.md#sketches-on-general-cones-and-cylinders)):

- **Body geometry** (`plane_geometry`): the face is the sketch's plane.
  The edges and vertices on it (within 1e-5 of the body's size: its end
  circles, straight edges along it) are listed as in the plane, as the
  developments `sketch.project` makes of them; with `out_of_plane` the
  others are listed developed too, with their heights above the face
  ([Out of the plane](sketch-projections.md#out-of-the-plane)). An edge
  or vertex with a point on a cylinder's axis has no development and is
  left out. `sketch.project` adds the developments themselves
  (`Document::push_projections`), which the evaluation then follows.

### Body geometry in a sketch's plane > The key of a sketch's body geometry

`{"query": "plane_geometry_key", "sketch": "F3"}` answers `{"key": "<32
hex digits>"}`, a fingerprint of what the sketch's
[`plane_geometry`](#body-geometry-in-a-sketchs-plane) query reads: the
sketch's frame and, for each body it looks at, the body, the version of its
shape (the result that made it), the occurrence path it is seen at and the
transform into the sketch's coordinates. The same key means the same
`plane_geometry` answer, in the plane and with `out_of_plane` alike, so a
client keeps what it read while the key stays. An edit of the sketch itself
(an entity, a constraint or a dimension added) changes the document's
revision but not the key, as the bodies before the sketch stay; a body
before it built again differently, shown or hidden (by its light bulb or by
Isolate), or an occurrence moved changes it. The key is cheap (no kernel
call), unlike the out-of-plane answer of a large assembly: hundreds of
thousands of items, seconds to list. Refused as `plane_geometry` is: an
unknown feature, one that is not a sketch, a sketch with no plane yet.
Tests: `core/model-tests/analysis/src/plane_geometry_tests.rs`
(`plane_geometry_key_*`).

## Geometry a later feature moves

While a sketch edit holds the placements (`set_marker` with
`hold_placements`, [Where a sketch edit shows the
components](sketch-geometry.md#where-a-sketch-edit-shows-the-components)),
a feature after the sketch, a joint or a Move, may move another component
relative to the sketch's. A linked projection of its geometry would have it
where it is before that feature, away from where it is shown. So, for the
two components' geometry only when such a feature moves one against the
other (by more than the model's tolerance):

- `plane_geometry` (in the plane, `out_of_plane` and `section`) lists the
  geometry where the design shows it, and its key follows.

## Projected edges stored as splines

A body may store an edge that is a circle, an arc or a straight line as a
B-spline: a sheet that a later sheet feature builds again from its regions
stores the rims of its holes and its straight sides so. A sketch takes such
an edge as what it is:

- `sketch.project` of an edge, a face or an open edge gives a `circle`, an
  `arc` (with the edge's own ends) or a `line` for an edge that runs on one
  within 1e-6 mm, whatever the body stores, as the `edges` query with
  `geometry` reads it. `plane_geometry` lists it with that `kind`.

### Components and occurrences > Selectable of a whole occurrence

- Kept as the other entries are: `"display": {"unselectable":
  [{"occurrence": "O1"}]}` in the design file, the `document` query's
  `display.unselectable` while the path is placed. The sketch tools' body
  geometry (`plane_geometry`) leaves the occurrence's bodies out
  (`body_unselectable`).
