{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_parameters",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_parameters.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_parameters.json)

Simulation: parameters and kept results

## Upstream example (not replay-verified)

```json
{
  "query": "simulation_parameters",
  "study": "Propeller1"
}
```

## Native reference text

Simulation: parameters and kept results

| Query | Fields | Result |
|---|---|---|
| `simulation_parameters` | `study` | `parameters`: `name`, `value`, `text`, `min`, `max`, `problem` |
