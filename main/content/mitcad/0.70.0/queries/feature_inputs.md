{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "feature_inputs",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/feature_inputs.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/feature_inputs.json)

Feature inputs

## Native reference text

Feature inputs

| Query | Fields | Result |
|---|---|---|
| `feature_inputs` | `uid` (the feature) | `uid`, `name`, `stored` (whether the feature's last build kept inputs), `edges` (the picked edges, one polyline each: `[[x, y, z], …]`, millimetres in the feature's component; empty when none are kept) |
