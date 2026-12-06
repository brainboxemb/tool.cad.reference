{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "minimum_distance",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/minimum_distance.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/minimum_distance.json)

Minimum distance

## Native reference text

Minimum distance

| Query | Fields | Result |
|---|---|---|
| `minimum_distance` | `name` (a kept minimum distance), or `first`, `second` and `clearance` as above (a definition not kept: the application's panel before OK) | `distance` (mm, 0 where the selections touch or one lies inside the other), `points` ([the closest point on the first selection, the one on the second], design coordinates), `touching` (closer than 1e-6 mm), `inside`, `first` and `second` (the picks the points lie on: `pick`, the index of the selection's pick it comes from, its `body`, `face`, `edge`, `vertex`, `occurrence`, and the body's `name`), `pairs` (the pairs of picks), `measured` (the pairs measured); with a clearance `clearance` and `within_clearance` (true when the distance is less than the clearance) |
