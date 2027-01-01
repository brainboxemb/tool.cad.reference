{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "datums",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/datums.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/datums.json)

Datum queries: datums and datum

## Upstream example (not replay-verified)

```json
{
  "origin": true,
  "query": "datums"
}
```

## Native reference text

Datum queries: datums and datum

| Query | Fields | Result |
|---|---|---|
| `datums` | `origin` (also the origin datums) | per datum: `uid`, `name`, `type` and its geometry; `display_size` and `display_offset` where set; `"screen_size": true` where Keep Screen Size is on; `folder` where it is in [a folder of the Construction folder](app-and-agents.md#folders-of-sketches-and-construction); a construction plane's or axis's `drawn` (below) |

#### Feature definitions > construction_plane, construction_axis, construction_point > Display size and Keep Screen Size

- The `feature` query lists a construction plane's or axis's
  `display_size` and `display_offset` (left out when none) and
  `"screen_size": true` (left out
  when off): an edit panel reads them while the timeline is rolled back.
  The `datums` and `datum` queries list `"screen_size": true` too.

### Feature definitions > coordinate_system

- **Its datum** is a plane with the frame (as a joint origin's): the
  `datum` and `datums` queries give `type` `plane`, `origin`, `x_axis`,
  `y_axis` and `normal` (Z). So everything that takes a plane with its
  frame takes it: a sketch on it (`sketch.create` with `"plane": "F5"`:
  the sketch's x and y along the frame's X and Y, also with `upright`, and
  its YZ and XZ planes as own frames: [An upright sketch
  frame](sketch-geometry.md#an-upright-sketch-frame)), a joint's or joint
  origin's geometry (the frame itself), Align's plane, and another
  coordinate system's `z_axis` (its Z).

## Datum queries: datums and datum

**Where a construction plane or axis is drawn (`drawn`).** Without a
`display_size` a construction plane or axis is drawn at the size and shape
of what it is made from, worked out with the feature
(`features/construction/drawn.rs`), so it follows the model. The `datums`
and `datum` queries (and a construction feature's preview, under `datum`)
give it as `drawn`:

| Field | Meaning |
|---|---|
| `source` | `fitted` (what it is made from), `display_size` (its resize handles' size) or `default` (nothing to measure) |
| `rect` | a plane's: `center`, `x_axis`, `y_axis` (unit, in the plane), `width`, `height` (mm, the margin included) |
| `segment`, `length` | an axis's: `start`, `end` (along its direction), and the distance between them |
| `size` | with `display_size` and `default`: the square's side, a rectangle's `[width, height]` or the line's length |

- A plane made on or from a face (`offset`, `offset_through_point`,
  `angle`, `tangent`, `tangent_at_point`, `midplane`): a rectangle over
  the faces' outlines seen along its normal (`Kernel::face_boundary`,
  else `Kernel::face_outline`), along their longest straight edge, else
  along the plane's `x_axis`; made from another construction plane, over
  that plane's extent (without its margin).

- A plane through edges or points (and one on a face without an
  outline, and `perpendicular_at_point`, edge-on to its face): a square
  over where it cuts the boxes of the bodies its references are on, else
  over the referenced geometry.

- A plane made through a point (`three_points`, `edge_and_point`,
  `normal_to_line`, `normal_at_point`, `offset_through_point`,
  `tangent_at_point`, `perpendicular_at_point`) is drawn at the size above
  (or the default one), centred on its point as seen along its normal, the
  first one of three.

- An axis: along its edge's, faces', planes' or points' extent, else
  where it passes through their bodies' boxes.

- The margin all round: 5 % of the larger side, at least 3 mm. Nothing
  to measure (a `fixed` or `flange_wall` plane, an offset of an origin
  plane, a `fixed` axis): `default`, 100 mm about the datum's origin.

- A `display_size` draws a square of that side or a rectangle of that
  width and height (a line of that length) about the middle of the fitted
  extent (about the origin, or the point it is made through, without one);
  null brings the fitted extent back. Origin datums, points, joint
  origins and coordinate systems have no `drawn`.

- A plane's `display_offset` moves the `rect` from there and is in its
  `center`; `source` still says what sets the size.

- With Keep Screen Size on, `drawn` is still the size in millimetres.

- Tests: `core/model-tests/api/src/datum_drawn_extent_tests.rs` (a plane
  off a face and one off that plane, an axis along an edge, the default,
  a display size over it, a rectangle, a shift that follows the face and is
  reset, a plane about its first point, the file, an edit followed), the unit tests in
  `features/construction/drawn.rs`; `app.ui-*construction-size`.

## Measure

The distance between an extrusion's end face and a datum plane, and the
area of the end face:

- `Document::analysis(query, json)` (C++ `analysis`) answers `measure`,
  `properties`, `interference`, `section`, `compare_step` and `datums` as
  text (`mitcad-cli`) or pretty JSON.

#### Joints > Joint features > Joint origin feature: joint_origin

- Its datum is a plane with that frame (the `datums` query; a sketch can
  be placed on it); joints use it as `"F9"`. Where a feature wants a line
  or a point (a construction axis or point, a pattern's axis, a Flex item's
  node, a Curve on Face's end), `"F9"` is its z axis through its origin, or
  its origin, as a derived part's mount frame is. It has a light bulb like
  construction geometry (`set_feature_visible`), not a joint's eye.

### Annotations > `geometric_characteristics`

Each is `{"key": "position", "symbol": "⌖", "datums": "optional",
"diameter": true, "modifier": true}`: `datums` `none`, `optional` or
`required`; `diameter` whether it may have a cylindrical zone; `modifier`
whether it takes Ⓜ or Ⓛ.

### Visibility and display > Display size of planes and axes

- The `datums` and `datum` queries list `"display_size"` for a datum that
  has one (left out otherwise); the design file keeps it on the feature
  (`"display_size": 40` or `[220, 30]`, left out when not set), a design
  comparison lists it as a `display_size` change. Deleting the feature
  forgets it; a file with a size on another feature, or two sides on an
  axis, reads without it, a size that is not a positive number or two is
  refused. A plane's `"display_offset": [40, -10]` is listed, kept,
  copied, compared, exported and forgotten the same way.

- **Where it is drawn:** without a `display_size` a construction plane or
  axis is drawn at the size and shape of what it is made from; the
  `datums` and `datum` queries give it as `drawn` ([Datum queries: datums
  and datum](construction-measure.md#datum-queries-datums-and-datum)).

## Folders of sketches and construction

- The `timeline` and `feature` queries list `"folder"` for a feature in one
  (left out otherwise), `datums` and `datum` for construction geometry.
