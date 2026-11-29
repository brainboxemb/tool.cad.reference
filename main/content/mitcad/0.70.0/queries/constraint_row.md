{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "constraint_row",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/constraint_row.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/constraint_row.json)

Assembly constraints

## Native reference text

Assembly constraints

| Query | Fields | Result |
|---|---|---|
| `constraint_row` | `a`, `b` (references; `occurrence` from `component`, uids or names), `a2`, `b2`, `type` (optional), `component` (the active one when left out) | `kinds` {`a`, `b`: `point`, `plane`, `axis`, `circle`, `cylinder`, `sphere`}, `types` (those the references fit, the likeliest first: two circles an insert, a circle and a cylinder an axis insert, a cylinder or sphere with a plane, or spheres, a tangent, else an align), `type` (the first), `measures` (in the component at the marker: `offset` a's origin above b's plane or a points' distance, `angle` between the z axes, `twist` a's x axis about b's z); with `type`: `fits` and `error` |

## Assembly constraints

- **Lock rotation.** An insert (either) with `lock_rotation` also holds
  the turn about the axis: a's x axis at `angle` about b's z axis from
  b's x axis. The application records the turn where the picks are
  (the `constraint_row` query's `twist`); without `angle` it is 0.
