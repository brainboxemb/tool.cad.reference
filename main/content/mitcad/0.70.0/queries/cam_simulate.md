{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "cam_simulate",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/cam_simulate.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/cam_simulate.json)

CAM: stock simulation

## Native reference text

CAM: stock simulation

| Query | Fields | Result |
|---|---|---|
| `cam_simulate` | `setup`, `until` (`{operation (id), move (index in its toolpath)}`; the end when left out), `frames` (moves to take snapshots after, at most 1000), `resolution` (mm), `max_nodes`, `tolerance` (thicknesses up to it count as none; 0.01 mm), `result` (`heights`, the default, or `remaining`) | `{setup, work, grid: {origin, step, nx, ny, bottom, top}, until (the last move cut), rapid_cuts: [{message, operation, move, leg, depth, at}], removed (mm³), lowest}`; with `heights`: `initial` and `heights` (runs before and after), `frames: [{operation, move, runs}]` (each the changes since the snapshot before, the first since `initial`) and `part` (runs; with bodies); with bodies: `remaining: {tolerance, max, mean, volume, area, thickest: [{at, model, thickness}], gouge, gouges, beside, beside_volume, part_nodes, beside_nodes}` (the places in work coordinates and in the model, the thickest first, apart by the smallest tool's diameter). Refused while an operation fails |

## CAM: turning on a lathe

- **`cam_simulate`:** `{"turning": true, work, stock {z, inner, outer},
  left, left_at, gouges, rapid_cuts}`: the stock's section cut by the
  program (radii per Z, `resolution` apart, 0.05 mm), the most material
  left over the part, where tools cut into it and rapids that cut.
