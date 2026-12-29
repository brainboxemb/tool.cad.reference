{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "simulation_range",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/simulation_range.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/simulation_range.json)

Simulation studies: parameters, kept results and ranges

## Upstream example (not replay-verified)

```json
{
  "best_by": "efficiency",
  "goal": "highest",
  "query": "simulation_range",
  "study": "Propeller1"
}
```

## Native reference text

Simulation studies: parameters, kept results and ranges

| Query | Fields | Result |
|---|---|---|
| `simulation_range` | `study`, `best_by`, `goal` (`highest`, `lowest`) | `solved`, `current`, `ended`, `steps`, `range`, `rows`, `best` and the columns below |

## Simulation studies: parameters, kept results and ranges

| Command | Fields | Result |
|---|---|---|
| `set_simulation_parameters` | `name`, `parameters` (names, at most 20, in place of those listed) | `parameters` |
| `change_simulation_parameters` | `name`, `values` (`{"Pitch": "160 mm"}`: a number in mm, radians or without a unit, or a text with units) | `changed` |
| `keep_simulation_result` | `name`, `result` (its name; the next free `Result 1` when left out) | `result` |
| `rename_simulation_result` | `name`, `result`, `new_name` | `result` |
| `delete_simulation_result` | `name`, `result` | |
| `use_simulation_values` | `name`, and either `result` or `step` (of the last range, from 1) | `changed` |
| `solve_simulation_range` | `name`, `parameters` (one or two of `{parameter, first, last, steps}`), `cache`, `gpu` (true) | as `simulation_range` |

```json
{"cmd": "set_simulation_parameters", "name": "Propeller1", "parameters": ["Pitch"]}
{"cmd": "solve_simulation_range", "name": "Propeller1",
 "parameters": [{"parameter": "Pitch", "first": "120 mm", "last": "180 mm", "steps": 5}]}
{"query": "simulation_range", "study": "Propeller1", "best_by": "efficiency"}
{"cmd": "use_simulation_values", "name": "Propeller1", "step": 4}
```

`mitcad-cli simulate <design> <study> --range "Pitch=120 mm:180 mm:5"` solves a
range of a saved design whose study lists the parameter.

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
