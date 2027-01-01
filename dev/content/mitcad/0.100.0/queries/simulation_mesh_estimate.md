{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_mesh_estimate",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_mesh_estimate.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_mesh_estimate.json)

Simulation: load cases, forces and reactions

## Upstream example (not replay-verified)

```json
{
  "mesh": {
    "max_size": 2
  },
  "query": "simulation_mesh_estimate",
  "study": "Bracket"
}
```

## Native reference text

Simulation: load cases, forces and reactions

| Query | Fields | Result |
|---|---|---|
| `simulation_mesh_estimate` | `study`, `mesh` (mesh settings in place of the study's) | `study`, `elements`, `at_least`, `nodes`, `bodies` (`name`, `elements`, `at_least`, `refused`), `idealised`, `memory` (`needed`, `limit`, bytes), `fits` |

## Simulation: the mesher's diagnosis

`"estimate": true` adds what `simulation_mesh_estimate` would say of the body
at these sizes before meshing it, beside the finished mesh's `elements`;
`cli.mesher_reference` lists the two for each body it meshes and holds each
estimate to how far off it may be (`tools/mesher-reference/estimates.txt`).

## Simulation: load cases, forces and reactions

```json
{"cmd": "edit_simulation_study", "name": "Bracket",
 "loads": [{"name": "Push", "faces": ["F1:side2"], "type": "force", "force": [250, 0, 0],
            "direction": {"type": "normal"}}],
 "load_cases": [{"name": "Working", "loads": [["Push", 1]]},
                {"name": "Limit", "loads": [["Push", 1.5]]}]}
{"query": "simulation_mesh_estimate", "study": "Bracket", "mesh": {"max_size": 2}}
{"cmd": "mesh_simulation_study", "name": "Bracket"}
```

## Simulation: drop

**How long it takes** is told before the solve: `simulation_mesh_estimate` has
`solve`: `end` (s), `automatic`, `step` (s), `steps`, `linear_elements`,
`seconds` and `in_words` ("12 min"); null for other studies. The step follows
from the sizes the mesh is expected to have, its finer places included, and from
`mass_scaling`; `steps` and `seconds` are for all of `end`. Without `time`
`automatic` is true: the solve ends sooner when the impact is over, so they are
a cautious upper estimate, and `in_words` says "up to about 12 min, if the
whole planned time is solved". The clock is an estimate and no limit. It is a
forecast from the study's settings and stays the same after a solve; what the
solve took is in its results.
