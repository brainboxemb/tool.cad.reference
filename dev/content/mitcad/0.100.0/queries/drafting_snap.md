{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_snap",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_snap.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_snap.json)

2D drafting \> Snaps and tracking \> \`drafting\_snap\`

## Native reference text

#### `drafting_snap`

```json
{"query": "drafting_snap", "drawing": "D1", "sheet": 0, "at": [70.4, 100.4],
 "aperture": 2.5, "time": 12.75}
```

- `drawing`; `sheet` (from 0): that sheet's paper space, left out the
  model space; `at`: the pointer in the space's unit; `aperture`: how far
  an object snap reaches, in the space's unit (the view: 10 pixels).
- `time` (seconds, any clock that only goes forward): the pointer's
  clock; resting on a snap point acquires it for tracking. Left out,
  nothing is acquired or released.
- `base`, `snap` and `tracking` (the step's base point, an override and
  temporary tracking points) are read from the command line while a
  command runs on that drawing and space; given, they replace them.
- `sheet_snaps` (default false; the application sends it on a sheet):
  the point also snaps to what the sheet's views show of the model, as
  the sheet's Line does (`drawing_pick` with `"want": "snap"` and
  `"quadrants": true`), within the aperture: an edge's end (`endpoint`),
  a straight edge's middle (`midpoint`), a circle's or an arc's `center`
  and its `quadrant`s, whichever snaps run, while the object snaps are
  on; with an override the nearest of its kind, though a point of
  another kind is nearer. The nearer of such a point and the space's own object
  snap holds; the answer's `view` is the view it is of. Where no object
  snap holds and the drawing's Snap to Grid is on (`snap_grid`, `grid` of
  `edit_drawing`), the point lands on the sheet's grid (`guide` `grid`),
  before polar tracking and tracking; with ortho it slides along its
  axis onto the grid.
- `free` (default false): placed freely, as with Shift or Alt held: no
  running snap, no tracking and no grid; ortho and a typed override hold.
- `except`: handles of the space not snapped to (those a drag moves).
- `running_changes` (default none): object snaps turned on or off over the
  drawing's running ones for this query alone, by name
  (`{"midpoint": true, "center": false}`): the application's Object snap
  menu, whose choices are not saved. A kind left out runs as the drawing
  has it. With `sheet_snaps` a kind turned off is not taken from a view
  either: the nearest view point of another kind holds. While
  `object_snaps` is off none of them runs, and an override still holds
  alone.
- Answer: `point` (where a click lands), `snap` (the object snap that
  holds) or `guide` (`polar`, `ortho`, `tracking`, `grid`; neither for a
  free point), `entities` (the handles it is on), `lines` (the guide,
  extension, parallel, perpendicular and tangent lines, `from` and `to`),
  `distance` and `angle` from the base point (radians), `hint` (in
  English, the guide's distance and angle in the drawing's formats:
  `Polar: 100.5000 < 0°`), `acquired` (the tracking points, `at` and
  `snap`) and `looked_at` (how many entities were tested).
- Only what is drawn is snapped to: not an invisible entity, one whose
  layer is off or frozen (in a block too), nor the reference a block is
  edited in place through. A locked layer's entities are snapped to.
- The acquired points are kept per drawing and space for the session,
  not saved.

Code: `core/drafting/src/snap.rs` (`snap/points.rs`, `snap/guides.rs`,
`snap/tracker.rs`), `core/model-api/src/drafting_snap.rs`; the view:
`app/drawings/DraftSnap.cpp`.
Tests: `core/drafting/src/snap/tests.rs` (each snap kind, the guides, the
UCS, the tracker, and a pointer moving over the 100 000-entity drawing
within its per-move budget), `core/model-tests/api/src/drafting_snap_4738_tests.rs`,
`core/model-tests/drawing-views/src/drafting_sheet_snaps_7453_tests.rs`
(`sheet_snaps`, `free`, `except`, `running_changes` on a view, and
`drafting_pick`'s `beside_items`) and the UI tests of
`tools/ui-scripts/drafting-snaps.mitcad-ui` (`tools/ui-drafting-snaps-test.sh`)
and `tools/ui-scripts/drafting-snap-menu-7755.mitcad-ui`
(`tools/ui-drafting-snap-menu-7755-test.sh`).


### 2D drafting: live previews of the running command > `drafting_preview`

- `at`: the pointer, snapped (`drafting_snap`'s `point`), in the space's
  unit. At a `point` step it is the point; at a `distance` or `angle`
  step with a base point its distance or direction from the base; at an
  `entity` step (Trim, Extend, Fillet, Chamfer, Break, Lengthen, a
  dimension's object, …) the entity under it.

## 2D drafting: a dimension by clicking the line

- **`drafting_snap`**: at such a step, an answer for a pointer within
  half the `aperture` of an object of those types, with no object snap
  point (an end, a middle, a centre, a node, a quadrant, a crossing, an
  insertion point) within the `aperture` of the pointer, has
  **`object`** (its handle) and is the pointer itself (`point` = `at`,
  no `snap`, no `guide`): a click there takes the object. A centre found
  from an arc's curve lies far from the pointer and does not hold. None
  with the running object snaps off or an override typed for the point.

- **`drafting_preview`**: `handle` at such a step is the object
  `drafting_snap` named (the step is given it as the click gives it). At
  any step that takes entities of some types (that step, and the
  dimensions' entity steps: `Object to dimension`, Angular's lines,
  Radius's and Arc Length's arcs, a base dimension) with an entity
  given, the answer has **`picked`** (the entity a click takes, after
  the types' choice of the nearest one under a dimension) and
  **`picked_draw`** (it drawn as `draw` is, a polyline's picked side
  alone): the view draws it in the hover color.
