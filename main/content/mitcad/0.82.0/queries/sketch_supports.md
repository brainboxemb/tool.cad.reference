{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "sketch_supports",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/sketch_supports.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/sketch_supports.json)

Design policy

## Native reference text

Design policy

| Query | Fields | Result |
|---|---|---|
| `sketch_supports` | `component` (default: the active one) | `component`; `denied`: owners whose faces and planes its next sketch (made at the marker; while the component has no sketch or modelling feature before the marker, its first, and the first-sketch settings apply) cannot be attached to, `component`, `name`, `reason`; `denied_paths`: the occurrence paths (`O1/O4`, `""` for the root) that show them, with the reason; `sketches`: the reason the component refuses sketches, or null |
