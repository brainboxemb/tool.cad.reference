{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "simulation_range_estimate",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/simulation_range_estimate.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/simulation_range_estimate.json)

Simulation studies: parameters, kept results and ranges

## Upstream example (not replay-verified)

```json
{
  "parameters": [
    {
      "first": "120 mm",
      "last": "180 mm",
      "parameter": "Pitch",
      "steps": 5
    }
  ],
  "query": "simulation_range_estimate",
  "study": "Propeller1"
}
```

## Native reference text

Simulation studies: parameters, kept results and ranges

| Query | Fields | Result |
|---|---|---|
| `simulation_range_estimate` | `study`, `parameters`, `gpu` | `steps`, `seconds`, `note` |
