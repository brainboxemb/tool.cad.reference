{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "datums",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/datums.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/datums.json)

Queries \> Analysis queries

## Native reference text

Queries > Analysis queries

| Query | Fields | Result |
|---|---|---|
| `datums` | `origin` (also the origin datums) | per datum: `uid`, `name`, `type` and its geometry; `display_size` where set; a construction plane's or axis's `drawn` (where the application draws it: `rect` or `segment`, `source`, `size`; [Display size of construction planes and axes](#display-size-of-construction-planes-and-axes-mitcad1748)) |

#### Commands > Visibility and display > Display size of construction planes and axes

- The `datums` and `datum` queries list `"display_size"` for a datum that
  has one (left out otherwise); the design file keeps it on the feature
  (`"display_size": 40`, left out when not set), a design comparison lists
  it as a `display_size` change. Deleting the feature forgets it; a file
  with a size on another feature reads without it, a size that is not a
  positive number is refused. Code: `document/browser.rs`. Tests:
  `core/model-tests/api/src/datum_display_size_tests.rs`.

- **Where it is drawn (mitcad#1827, GitHub mitcad/Mitcad#321):** without a
  `display_size` a construction plane or axis is drawn at the size and
  shape of what it is made from, worked out with the feature
  (`features/construction/drawn.rs`), so it follows the model. The
  `datums` and `datum` queries (and a construction feature's preview,
  under `datum`) give it as `drawn`:

### Queries > Analysis queries

- `Document::analysis(query, json)` (C++ `analysis`) answers
  `properties`, `measure`, `interference`, `section`, `compare_step` and
  `datums` as text (`mitcad-cli`) or pretty JSON.

### Joints > Feature definitions

- `joint_origin` (`JointOrigin<n>`): construction geometry of its
  component, a frame on `geometry` (as an origin's) with `frame_override`,
  then moved by `angle` about and `offset` along its z axis and turned
  over by `flip`. Its datum is a plane with that frame (the `datums`
  query; a sketch can be placed on it); joints use it as `"F9"`. It has a
  light bulb like construction geometry. With `mount` it is a mount frame
  of the part (mitcad#525, [Mount frames](commands-2.md#mount-frames)); its `pitch`,
  `cells` and `footprint` are numbers or values of the parameters
  (mitcad#2691).

## Coordinate System

- **Its datum** is a plane with the frame (as a joint origin's): the
  `datum` and `datums` queries give `type` `plane`, `origin`, `x_axis`,
  `y_axis` and `normal` (Z). So everything that takes a plane with its
  frame takes it: a sketch on it (`sketch.create` with `"plane": "F5"`:
  the sketch's x and y along the frame's X and Y), a joint's or joint
  origin's geometry (the frame itself), Align's plane, and another
  coordinate system's `z_axis` (its Z).

### Annotations > Datums and feature control frames

`{"query": "geometric_characteristics"}` lists the characteristics in
that order, each with its rules, for an editor of frames:
`{"key": "position", "symbol": "⌖", "datums": "optional", "diameter":
true, "modifier": true}` (`datums`: `none`, `optional` or `required`;
`diameter`: whether it may have a cylindrical zone; `modifier`: whether
it takes Ⓜ or Ⓛ).
