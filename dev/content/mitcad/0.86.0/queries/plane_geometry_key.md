{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "plane_geometry_key",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/plane_geometry_key.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/plane_geometry_key.json)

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


## Body geometry in a sketch's plane

`{"query": "plane_geometry", "sketch": "F3"}` (mitcad#256,
`document/plane_geometry.rs`) lists the edges and vertices of the visible
bodies before the sketch that lie in its plane, in sketch coordinates:
what the sketch Dimension tool picks and the drawing tools snap to
(mitcad#258, mitcad#1967), each projected (`sketch.project`, linked) only when a
dimension or a point is made from it. The answer is an array:

- A sketch on a cylindrical or conical face (mitcad#3324,
  [Sketches on cylindrical and conical faces](commands.md#sketches-on-cylindrical-and-conical-faces)):
  its face is its plane. An edge counts when its points (a line's ends
  and seven points between them, 25 points of another curve) lie on the
  face's (unbounded) surface within 1e-5 of the body's size, a vertex
  when its point does; each is its development, as `sketch.project`
  makes it (an end circle of a cylinder a line once around it). A body
  whose enclosing box, as a ball about its middle, stays off the surface
  is skipped. Out of the plane the others are developed as well, an edge
  across the face, whose development has no length, as `kind` `point`;
  `path` holds the sketch points of the face's points nearest to theirs
  with their heights above the face along its outward normal there (a
  line's nine points), `height` that of its middle point. An edge or
  vertex with a point on a cylinder's axis has no development and is
  left out. The key (`plane_geometry_key`) also follows the face's size
  and place.
