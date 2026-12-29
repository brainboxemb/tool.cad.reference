{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "place_frame",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/place_frame.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/place_frame.json)

Placement by picked geometry \> The \`at\` placement

## Upstream example (not replay-verified)

```json
{
  "at": {
    "axis": "F5",
    "offset": 10
  },
  "query": "place_frame"
}
```

## Native reference text

Placement by picked geometry > The `at` placement

| Query | Fields | Result |
|---|---|---|
| `place_frame` | `at` (as a feature takes it) | where the placement puts a part at the timeline marker: `origin`, `x_axis`, `y_axis`, `axis` (the normal); with an `axis` form also `seat` (as `seat_frame` gives it; `diameter` null on an axis on its own); an error with the reason when a reference does not resolve. A construction point offset from a face takes its base from the same face form (`origin`) and its normal (`axis`) ([construction-measure.md](construction-measure.md), "Construction points offset from a face and at coordinates") |

#### Feature definitions > construction_plane, construction_axis, construction_point > Points offset from a face and at coordinates

- On a plane or a planar face the base is `at`, a placement's face form
  ([Placement by picked geometry](holes-machine-elements.md#placement-by-picked-geometry)): `face`
  at `offset1` and `offset2` (`definition.at.offset1`, `…offset2`) from
  the lines `edge1` and `edge2`, on an origin plane from its own axes;
  `near` gives the lines' sides on a plane. The base is where a hole's
  By Pick of the same `at` puts the hole (the `place_frame` query's
  `origin`), the normal its `axis`; `flip` turns the normal round, `align`
  turns nothing on a point, and `at` takes no `offset` of its own (the
  point's `offset` is the distance from the plane).

Code: `PointDefinition::FaceOffset` and `PointDefinition::Coordinates`
(`core/model/src/features/construction/point.rs`), `SpatialSource::Datum`
(`core/sketch/src/spatial.rs`, `source_geometry` in
`core/model/src/features/spatial_sketch.rs`), the commands
`pointOffset` and `pointsFromCoordinates`
(`app/commands/ConstructCommands.cpp`), the 3D sketch's linked-point snap
(`Sketch3dController::addPickedCandidates`).
Tests: `core/model-tests/features-construction/src/point_offset_tests.rs`
(the base on XY, an offset plane and a block's top against the
`place_frame` of the same placement with offsets 0, 5 and -5, Flip; a
taller block, the offset and a distance edited; a sphere face along its
normal at the pick; refusals; rows in the component's frame and in a
Coordinate System turned a quarter, the frame and a value edited, saved and
opened again, one undo for the batch; refused frames; a Flex item routed
through both kinds; a 3D sketch line linked to both, its Pipe made again
when they move), `core/sketch/src/spatial_tests.rs`
(`linked_sources_round_trip_and_keep_their_kind`) and
`app/tests/sketch3d_model.cpp` (the source in words).

# Holes, threads and machine elements

Each feature type, command and query of this topic has one entry here:

- queries: `shaft_groove_sizes` ([Shaft grooves](#shaft-grooves)),
  `hole_sizes` ([Clearance holes and recesses by screw
  size](#clearance-holes-and-recesses-by-screw-size)), `thread_undercut`
  ([Thread undercuts from public tables](#thread-undercuts-from-public-tables)),
  `gear_values` and `gear_link` ([gear](#gear)), `pulley_values`
  ([pulley](#pulley)), `seat_frame` ([Seats on shafts](#seats-on-shafts)),
  `place_frame` ([The `at` placement](#the-at-placement)), `gear_pair`
  ([Gear Pair](#gear-pair)), `belt_drive` and `belt_check` ([Belt
  Drive](#belt-drive)), `gear_drive` and `gear_drive_values` ([Gear
  Drive](#gear-drive)), `cam_thread_standard` and `cam_turn_face` ([Turn
  Threading from the thread table and the picked
  face](#turn-threading-from-the-thread-table-and-the-picked-face));

#### Feature definitions > hole > A hole's placement sketch

In one undo step, named as the hole's add, the model adds a sketch on
that face (`plane: {"face", "body"}`, in the command's `component`) with
a point where each place puts its hole (the `place_frame` origin), each
place's lines projected into it once, linked (a body's edge by its
name, a sketch line as it is, an origin or construction axis as a
datum), and each point's two distances as driving `point_line_distance`
dimensions to them (a number's size, an expression as it is); then the
hole with its placement replaced by `{"type": "sketch_points", "sketch":
<the sketch>, "all": true}`. The reply is `add_feature`'s with `sketch`,
the sketch's uid. All or nothing: a place that does not resolve, a
projection or dimension refused, or the hole refused leaves the design
and its undo history as they were. Refused before anything is added: an
empty list (`placement_sketch lists the places of the holes: one at
least`), a place off a face of a body (`the holes of a placement sketch
are placed on a face of a body`), places on two faces (`... are placed
on one face`), another feature than a hole (`a placement sketch is a
hole's: placement_sketch goes with a hole only`), and `uid`, `after`,
`index` or `fit_faces` with it (both are added at the marker). The
preview takes the field too and shows the definition as it is: the
application gives the holes at the clicked points as a `face` placement,
so the preview makes no sketch and Cancel leaves none.
