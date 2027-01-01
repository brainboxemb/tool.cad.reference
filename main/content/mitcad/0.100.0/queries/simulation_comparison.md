{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_comparison",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_comparison.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_comparison.json)

Simulation: parameters and kept results

## Upstream example (not replay-verified)

```json
{
  "query": "simulation_comparison",
  "study": "Propeller1"
}
```

## Native reference text

Simulation: parameters and kept results

| Query | Fields | Result |
|---|---|---|
| `simulation_comparison` | `study` | `present`, `rows` and the columns below |

## Simulation: experimental

- **Answers with results** have `experimental` (`true`) and
  `experimental_notice`, the text for the user: "MitCad Simulate is
  experimental: its results can be wrong. Do not size a real part, wing or
  machine by them alone. Check them by hand or with another program." They are
  the answers of `solve_simulation_study` and `solve_simulation_range`, and of
  the queries `simulation_results`, `simulation_report`,
  `simulation_comparison`, `simulation_range`, `simulation_air_forces`,
  `simulation_flight` and `simulation_flight_modes`. An answer with `solved`
  false has no numbers and neither field.

## Linked wings

`same_shape` compares the evaluated wings without the names of their sections;
`change` is the second less the first. Lengths are in mm, volumes in mm³, masses
in kg, `inertia` in kg·mm² about the center of gravity along the design's axes;
of the bodies the structures have, each once. `notes` of a structure name the
parts without a material, which count as steel. To compare how the aircraft
flies with each, link the study to one, solve it and keep the result
(`keep_simulation_result`), link it to the other and solve again:
`simulation_comparison` has both.
