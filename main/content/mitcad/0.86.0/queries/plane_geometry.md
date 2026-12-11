{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "plane_geometry",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/plane_geometry.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/plane_geometry.json)

Selectable bodies and sketches

## Native reference text

## Selectable bodies and sketches

| Command | Fields | Result |
|---|---|---|
| `set_selectable` | `body` (`F2.b0`) or `sketch` (`F4`, a 2D or 3D sketch), exactly one; `occurrence` (the occurrence that places it, a path from the root, `O1/O4`; empty or left out for the root's); `selectable` | undo step `Make Body1 Unselectable` / `Make Body1 Selectable` unless nothing changes; nothing recomputed; neither or both of `body` and `sketch`, a body that is not there at the marker, a feature that is no sketch and an occurrence path that is not there are refused |

- A body's or a sketch's row's **Selectable** (GitHub mitcad/Mitcad#830):
  the application's view does not pick an unselectable item's geometry in
  that occurrence (its faces, edges, vertices and the body; a sketch's
  profiles, curves and points), whatever the filter, Shift or a command's
  input takes; the item stays shown as its light bulb says, and its
  definition and geometry stay as they are. Each entry is one
  occurrence's: of a component placed twice, the other occurrence stays
  selectable. Display state as Isolate's (`document/selectable.rs`, kept
  in `DisplayState::unselectable`): kept in the design file as
  `"display": {"unselectable": [{"body": "F2.b0"}, {"sketch": "F4",
  "occurrence": "O1"}]}` (left out while there is none), per user in a
  project, an undo step that the project's versions leave out.
- The `document` query's `display` has `"unselectable"` with the same
  entries while there are any: only those that are there at the marker
  (a body that exists, a sketch in the design, an occurrence path that is
  placed), so a deleted body or occurrence leaves no entry, and Undo
  brings it back.
- The body geometry in a sketch's plane (`plane_geometry`,
  [commands-2.md](commands-2.md)) leaves an unselectable body out at that
  occurrence, as it leaves out what Isolate hides: the sketch tools
  neither pick nor snap to its edges; `plane_geometry_key` changes with
  it.

Code: `core/model/src/document/selectable.rs` (`Document::set_selectable`,
`Document::unselectable`, `body_unselectable`), the check in
`plane_geometry.rs` (`plane_inputs`). Tests:
`core/model-tests/api/src/selectable_3244_tests.rs` (display state, undo
labels, Undo and Redo, the design file, the refusals, one occurrence of
two, `plane_geometry` and its key), the app's unit test
`browser_unselectable` and the Linux UI test `ui-selectable` (the view's
picks; app/COMMANDS.md, "Selectable bodies and sketches").


## Scripts

A spline in a query's answer (`degree`, `control`, `weights`, `knots`, as
the `sketch` and `plane_geometry` queries give a curve) is compared by
where it runs with `"runs"` in its expected geometry (mitcad#1669):
`{"geometry": {"runs": {"ends": [[52, 6], [68, 6]], "through": [[60, 10]],
"length": 18.5459}}}`: its two ends in either order, points it passes
through (the nearest point of the curve) and its length, each within the
`"runs"` object's own `"tolerance"` in millimetres (default 1e-6), not the
expectation's relative one. A spline the kernel approximates (where two
surfaces cross) has other control points, knots and parameters on another
platform along the same path, so an expectation names where it runs
instead of pinning those (`cli.plane_geometry_bodies`). Lines, circles,
arcs and vertices are compared by their values as before.

### Sketch commands > Sketches on cylindrical and conical faces

`plane` in `sketch.create` (and `sketch.redefine_plane`) takes
`{"face": "F2:side(c1)", "body": "F2.b0", "developed": {"angle": 0.5}}`
(`body` optional, `angle` radians, default 0) for a cylindrical or conical
face of the bodies before the sketch:

- **Body geometry** (`plane_geometry`, mitcad#3324): the face is the
  sketch's plane. The edges and vertices on it (within 1e-5 of the body's
  size: its end circles, straight edges along it) are listed as in the
  plane, as the developments `sketch.project` makes of them; with
  `out_of_plane` the others are listed developed too, with their heights
  above the face ([Out of the plane](commands-2.md#out-of-the-plane)).
  An edge or vertex with a point on a cylinder's axis has no development
  and is left out. `sketch.project` adds the developments themselves
  (`Document::push_projections`), as the evaluation then follows them; it
  used to add the projections along the carrier plane's normal, so that a
  curve whose development is another kind of curve (a cone's end circle, a
  spline) kept that projection with a warning.

## Selectable of a whole occurrence

- Kept as the other entries are: `"display": {"unselectable":
  [{"occurrence": "O1"}]}` in the design file, the `document` query's
  `display.unselectable` while the path is placed. The sketch tools' body
  geometry (`plane_geometry`) leaves the occurrence's bodies out
  (`body_unselectable`).

## The key of a sketch's body geometry

`{"query": "plane_geometry_key", "sketch": "F3"}` answers
`{"key": "<32 hex digits>"}`, a fingerprint of what the sketch's
[`plane_geometry`](commands-2.md#body-geometry-in-a-sketchs-plane) query reads: the
sketch's frame and, for each body it looks at, the body, the version of
its shape (the result that made it), the occurrence path it is seen at
and the transform into the sketch's coordinates. The same key means the
same `plane_geometry` answer, in the plane and with `out_of_plane`
alike, so a client keeps what it read while the key stays. An edit of
the sketch itself (an entity, a constraint or a dimension added) changes
the document's revision but not the key, as the bodies before the sketch
stay; a body before it built again differently, shown or hidden (by its
light bulb or by Isolate, mitcad#1702), or an occurrence moved changes it. The key is cheap (no kernel call), unlike
the out-of-plane answer of a large assembly: hundreds of thousands of
items, seconds to list. Refused as `plane_geometry` is: an unknown
feature, one that is not a sketch, a sketch with no plane yet. Tests:
`core/model-tests/analysis/src/plane_geometry_tests.rs`
(`plane_geometry_key_*`).
