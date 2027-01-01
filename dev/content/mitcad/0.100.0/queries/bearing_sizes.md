{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "bearing_sizes",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/bearing_sizes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/bearing_sizes.json)

Printable bearings

## Upstream example (not replay-verified)

```json
{
  "clearance": 0.5,
  "diameter": 8,
  "fit": "bore",
  "query": "bearing_sizes"
}
```

## Native reference text

Printable bearings

| Query | Fields | Result |
|---|---|---|
| `bearing_sizes` | `fit` (`bore` for a shaft, `outside` for a hole) with `diameter` and `clearance` (0.5 mm), or neither; `series` (optional) | `sizes`: `designation`, `series`, `bore`, `outside_diameter`, `width`, `flange` (`diameter`, `thickness`, or null); with `fit` those within `clearance` of `diameter`, the nearest first |
