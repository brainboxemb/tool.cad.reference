{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "place_frame",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/place_frame.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/place_frame.json)

Placement by picked geometry \> Belt Drive

## Native reference text

Placement by picked geometry > Belt Drive

| Query | Fields | Result |
|---|---|---|
| `place_frame` | `at` (as a feature takes it) | where the placement puts a part at the timeline marker: `origin`, `x_axis`, `y_axis`, `axis` (the normal); with an `axis` form also `seat` (as `seat_frame` gives it; `diameter` null on an axis on its own); an error with the reason when a reference does not resolve |
