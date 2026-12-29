{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "joint_frame",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/joint_frame.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/joint_frame.json)

Joints \> Joint commands and queries

## Upstream example (not replay-verified)

```json
{
  "geometry": {
    "body": "F2.b0",
    "face": "F2:end_b"
  },
  "occurrence": "O1",
  "query": "joint_frame"
}
```

## Native reference text

Joints > Joint commands and queries

| Query | Fields | Result |
|---|---|---|
| `joint_frame` | `occurrence` (a path from `component`, uids or names; empty: its own geometry), `geometry`, `direction`, `frame_override`, `component` (the root when left out) | the frame the origin gives at the marker, placed by the path into `component`'s coordinates: `origin`, `x_axis`, `y_axis`, `z_axis`; `component` (the one the path ends in) and `local` (the frame in its coordinates); refused for geometry of another component than the path's |

#### Joints > Joint origins > Origins on a point aimed along a direction

A joint's origin on a point (a vertex, a sketch point, a construction
point, the origin point or a fixed point) resolves to the point with its
component's axes. Its `direction` turns that frame, so that a corner is
aimed along one of its edges without a joint origin feature in the part:

- `add_joint` and `add_as_built_joint` take `direction` in an origin; the
  `joint_frame` query takes `direction` beside `geometry`, so that a panel
  shows the turned frame before the joint exists; the `joints` query lists
  each side's `direction`.

### Flexible subassemblies > Where the occurrences inside a flexible occurrence are

- Each placement inside a flexible occurrence is kept for that
  occurrence alone, in its component's coordinates; the occurrence's own
  placement (what the other occurrences show) stays. The instances
  (`instances` query, display, exports), path placements (`joint_frame`,
  joint origins, contact sets' bodies) and the `components` query's
  `transform` and `world` use them; the `components` query's tree entry
  of a flexible occurrence has `flexible` and `joint_values` (per joint
  uid, the motions' values for it).
