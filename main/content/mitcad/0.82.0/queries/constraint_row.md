{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "constraint_row",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/constraint_row.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/constraint_row.json)

Assembly constraints

## Native reference text

Assembly constraints

| Query | Fields | Result |
|---|---|---|
| `constraint_row` | `a`, `b` (references; `occurrence` from `component`, uids or names), `a2`, `b2`, `type` (optional), `parallel` (a center's, default false), `component` (the active one when left out) | `kinds` {`a`, `b`: `point`, `plane`, `axis`, `circle`, `cylinder`, `sphere`}, `types` (those the references fit, the likeliest first: two circles an insert, a circle and a cylinder an axis insert, a cylinder or sphere with a plane, or spheres, a tangent, else an align), `type` (the first), `measures` (in the component at the marker: `offset` a's origin above b's plane or a points' distance, `angle` between the z axes, `twist` a's x axis about b's z); with `type`: `fits` and `error`, and `reference` (`a`, `a2`, `b` or `b2`) when a center's error is about one reference |

## Assembly constraints

- **Lock rotation.** An insert (either) with `lock_rotation` also holds
  the turn about the axis: a's x axis at `angle` about b's z axis from
  b's x axis. The application records the turn where the picks are
  (the `constraint_row` query's `twist`); without `angle` it is 0.

## Center between two faces, held parallel

- **Refusals** (the row fails at recompute, named: `row 1 (center): …`;
  the `constraint_row` query with `type` `center` and `parallel` gives the
  same `error` and the `reference` it is about, which the panels show at
  that field): with `parallel`, a point or a sphere as `a` (or as `b`
  without `b2`): `a point or a sphere has no direction to hold parallel:
  pick a planar or cylindrical face, a circular edge or an axis`; `a2`
  not of `a`'s kind (`held parallel, the two moving faces of a center are
  both planar or both cylindrical`); `a` and `a2` not parallel (`the two
  moving faces of a center are not parallel`); with or without it, `b` or
  `b2` not planar (`a center between two faces takes two planar faces`)
  and `b` and `b2` not parallel (`the two faces of a center are not
  parallel`).
