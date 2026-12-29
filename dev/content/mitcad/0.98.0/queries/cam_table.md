{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_table",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/cam_table.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/cam_table.json)

CAM: tool shapes, holders, machine tables and fixtures

## Upstream example (not replay-verified)

```json
{
  "query": "cam_table",
  "setup": 1
}
```

## Native reference text

CAM: tool shapes, holders, machine tables and fixtures

| Query | Fields | Result |
|---|---|---|
| `cam_table` | `setup` | The table of a milling setup's machine as Simulate draws it: `{setup, table}`, `table` null when the machine has none, else `{kind, origin, placed, boxes, holes, hole_diameter, counterbore, mesh}` in the setup's work coordinates (mm): `kind` "t_slot", "grid_plate", "bed" or "part"; `origin` the top's front left corner; `placed` "position" (the table's `position` and the setup's `placement` both known) or "under_stock" (centered under the stock, touching its bottom); `boxes` its material as `{min, max}`; `holes` a grid plate's, `{name, at: [x, y]}`, named by column letter and row number ("A1" front left); `hole_diameter` and `counterbore` (`[diameter, depth]`) or null. `mesh` a part file's own shape (its `boxes` empty): `{vertices, triangles}`, or null. Nothing is checked against the table |
