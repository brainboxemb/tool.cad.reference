{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_bodies_off",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_bodies_off.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_bodies_off.json)

Simulation: bodies taken off a study

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F1.b0"
  ],
  "query": "simulation_bodies_off",
  "study": "Bracket"
}
```

## Native reference text

Simulation: bodies taken off a study

| Query | Fields | Answer |
|---|---|---|
| `simulation_bodies_off` | `study`, `bodies` as `edit_simulation_study` takes them | `settings`, the same rows for what would go; nothing changes |
