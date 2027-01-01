{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_flight_modes",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_flight_modes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_flight_modes.json)

Simulation: test flight

## Upstream example (not replay-verified)

```json
{
  "query": "simulation_flight_modes",
  "study": "Aircraft1"
}
```

## Native reference text

Simulation: test flight

| Query | Fields | Result |
|---|---|---|
| `simulation_flight_modes` | `study`, `start` | `trim`, `modes`, `stable`, `notes` |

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

**What follows a change.** The results are `current: false` after a change of
the wing, its structure and control surfaces, a part's material or the
placement, and current again when it is undone. `simulation_surfaces`,
`simulation_flight` and `simulation_flight_modes` always have the wing as it is;
solving again brings the results after it. A link to a wing that is deleted
stays in the study, and `simulation_check` names it (`Wing: the wing it is
linked to is gone`); a suppressed or failed one is told too. A surface that has
a Wing Structure's parts as its `bodies` cannot be read off them: the message
says to link it.
