{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "simulation_comparison",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/simulation_comparison.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/simulation_comparison.json)

Simulation studies: parameters, kept results and ranges

## Upstream example (not replay-verified)

```json
{
  "query": "simulation_comparison",
  "study": "Propeller1"
}
```

## Native reference text

Simulation studies: parameters, kept results and ranges

| Query | Fields | Result |
|---|---|---|
| `simulation_comparison` | `study` | `present`, `rows` and the columns below |

## Simulation studies: experimental

- **Answers with results** have `experimental` (`true`) and
  `experimental_notice`, the text for the user: "MitCad Simulate is
  experimental: its results can be wrong. Do not size a real part, wing or
  machine by them alone. Check them by hand or with another program." They are
  the answers of `solve_simulation_study` and `solve_simulation_range`, and of
  the queries `simulation_results`, `simulation_report`,
  `simulation_comparison`, `simulation_range`, `simulation_air_forces`,
  `simulation_flight` and `simulation_flight_modes`. An answer with `solved`
  false has no numbers and neither field.
