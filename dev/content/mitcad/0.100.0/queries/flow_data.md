{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flow_data",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/flow_data.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/flow_data.json)

Flow data of components

## Upstream example (not replay-verified)

```json
{
  "component": "C2",
  "query": "flow_data"
}
```

## Native reference text

Flow data of components

| Query | Fields | Result |
|---|---|---|
| `flow_data` | `component` (uid or name) or `occurrence` (its component's), or neither | the component's entry (refused without flow data: `… has no flow data`); without fields `components`, the entries of all that the design uses, each component once |
