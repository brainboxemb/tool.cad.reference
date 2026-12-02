{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "joint_frame",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/joint_frame.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/joint_frame.json)

Joints \> Commands and queries

## Native reference text

Joints > Commands and queries

| Query | Fields | Result |
|---|---|---|
| `joint_frame` | `occurrence` (a path from `component`, uids or names; empty: its own geometry), `geometry`, `frame_override`, `component` (the root when left out) | the frame the origin gives at the marker, placed by the path into `component`'s coordinates: `origin`, `x_axis`, `y_axis`, `z_axis`; `component` (the one the path ends in) and `local` (the frame in its coordinates); refused for geometry of another component than the path's |

### Joints > Flexible subassemblies

- **Where the occurrences inside it are.** Each placement inside a
  flexible occurrence is kept for that occurrence alone, in its
  component's coordinates; the occurrence's own placement (what the other
  occurrences show) stays. The instances (`instances` query, display,
  exports), path placements (`joint_frame`, joint origins, contact sets'
  bodies) and the `components` query's `transform` and `world` use them;
  its tree entry of a flexible occurrence has `flexible` and
  `joint_values` (per joint uid, the motions' values for it).
