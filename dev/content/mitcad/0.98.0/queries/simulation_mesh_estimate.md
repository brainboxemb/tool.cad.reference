{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "simulation_mesh_estimate",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/simulation_mesh_estimate.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/simulation_mesh_estimate.json)

Simulation studies: load cases, forces by geometry, reactions and the mesh before the solve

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

Simulation studies: load cases, forces by geometry, reactions and the mesh before the solve

| Query | Fields | Result |
|---|---|---|
| `simulation_mesh_estimate` | `study`, `mesh` (mesh settings in place of the study's) | `study`, `elements`, `at_least`, `nodes`, `bodies` (`name`, `elements`, `at_least`, `refused`), `idealised`, `memory` (`needed`, `limit`, bytes), `fits` |

## Simulation studies: the analysis mesher's diagnosis

`"estimate": true` adds what `simulation_mesh_estimate` would say of the body
at these sizes before meshing it, beside the finished mesh's `elements`;
`cli.mesher_reference` lists the two for each body it meshes and holds each
estimate to how far off it may be (`tools/mesher-reference/estimates.txt`).

## Simulation studies: load cases, forces by geometry, reactions and the mesh before the solve

```json
{"cmd": "edit_simulation_study", "name": "Bracket",
 "loads": [{"name": "Push", "faces": ["F1:side2"], "type": "force", "force": [250, 0, 0],
            "direction": {"type": "normal"}}],
 "load_cases": [{"name": "Working", "loads": [["Push", 1]]},
                {"name": "Limit", "loads": [["Push", 1.5]]}]}
{"query": "simulation_mesh_estimate", "study": "Bracket", "mesh": {"max_size": 2}}
{"cmd": "mesh_simulation_study", "name": "Bracket"}
```

## Simulation studies: drop

**How long it takes** is told before the solve: `simulation_mesh_estimate` has
`solve`: `end` (s), `step` (s), `steps`, `linear_elements`, `seconds` and
`in_words` ("12 min"); null for other studies.
