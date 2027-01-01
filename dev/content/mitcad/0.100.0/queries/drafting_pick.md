{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_pick",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_pick.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_pick.json)

2D drafting \> Model space and paper spaces \> \`drafting\_pick\`

## Native reference text

#### `drafting_pick`

```json
{"query": "drafting_pick", "drawing": "D1", "at": [10, 0.2], "tolerance": 0.5}
```

- The entity of the space (`sheet` as above) nearest to `at` within
  `tolerance` (the space's unit): `entity` (null when none) and its
  `distance`. Through
  the space's spatial index: only the chunks near the point are looked at.
- `types` (DXF types, `["LINE", "LWPOLYLINE"]`, without case):
  only the nearest of those. A dimension is found on its own lines,
  arrowheads and text, not in the box round its points (unless `types`
  asks for dimensions): "2D drafting: a dimension's pick area"
  at the end.
- `beside_items` (default false): only what a click on a sheet with no
  command running selects as drafting, such as a placed symbol: not a
  line, an arc, a circle or a text the sheet lists as an item of its own
  (`drawing`'s annotations), nor a view's frame, nor what cannot be
  selected.
- `window` (two opposite corners) and `pixel` (a length above 0), as in
  `drafting_selection`: the answer's `highlight` then draws the entity
  found.


#### 2D drafting > Snaps and tracking > `drafting_snap`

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

## 2D drafting: a dimension's pick area

- **A step that asks for an entity of some types names them.** The
  prompt of the command line's response has `types` (DXF types) at an
  `entity` step that takes only those: Linear's and Aligned's object
  `["LINE", "ARC", "LWPOLYLINE"]`, Angular's first pick `["ARC",
  "CIRCLE", "LINE", "LWPOLYLINE"]` and its second line `["LINE",
  "LWPOLYLINE"]`, Radius's and Diameter's `["ARC", "CIRCLE",
  "LWPOLYLINE"]` and Arc Length's `["ARC", "LWPOLYLINE"]` (a
  polyline's arc segment), Baseline's and Continue's base `["DIMENSION"]`;
  left out where any entity is taken. The view passes them to
  `drafting_pick` (its `types`), so a click takes the nearest entity of
  those under the pointer. Coordinates typed at such a step pick the
  nearest of those too, and a `pick` input on an entity of another type
  (from a client that does not pass the types) takes the nearest one of
  those at the same place when there is one there; otherwise the entity
  given stays and the command refuses it in words as before.

- **A dimension is found on its own lines and text**: on its dimension
  and extension lines, arcs, arrowheads and the box of its text as the
  dimension layout draws them (`Drawn::distance`), for a click's
  selection, `drafting_pick` and the typed pick alike; the room between
  its lines is the geometry's under it. Where a step asks for dimensions
  (Continue's base) the box round its points still takes it. An
  annotative dimension, whose other scales' drawings are found as well,
  keeps its box.

### 2D drafting: live previews of the running command > `drafting_preview`

- `handle` (optional): the entity under the pointer for an `entity` step,
  as `drafting_pick` found it with the prompt's `types`; left out, the
  nearest entity of those types within the typed pick's reach of `at`.
