{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "place_frame",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/place_frame.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/place_frame.json)

Placement by picked geometry \> Belt Drive

## Native reference text

Placement by picked geometry > Belt Drive

| Query | Fields | Result |
|---|---|---|
| `place_frame` | `at` (as a feature takes it) | where the placement puts a part at the timeline marker: `origin`, `x_axis`, `y_axis`, `axis` (the normal); with an `axis` form also `seat` (as `seat_frame` gives it; `diameter` null on an axis on its own); an error with the reason when a reference does not resolve |

## Construction points offset from a face and at coordinates

- On a plane or a planar face the base is `at`, a placement's face form
  ([Placement by picked geometry](commands-2.md#placement-by-picked-geometry)): `face`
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
