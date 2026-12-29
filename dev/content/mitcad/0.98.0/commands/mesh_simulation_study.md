{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "mesh_simulation_study",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/mesh_simulation_study.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/mesh_simulation_study.json)

Simulation studies: load cases, forces by geometry, reactions and the mesh before the solve

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/mesh_simulation_study.json)

## Native command JSON Schema

Meshes a simulation study's bodies without solving it, so that the mesh can be looked at first (simulation\_mesh); solve\_simulation\_study then uses this mesh as long as the bodies, their places and the study's mesh sizes stay as they are. The study needs no supports or loads for it. Ask simulation\_mesh\_estimate first how many elements the sizes give. The design is not changed. Result: study, nodes, elements, bodies (each body's checks), idealized (the beams and shells, which only the solve divides), from\_cache (the mesh was there already). Its reference: model\_reference \{"command": "mesh\_simulation\_study"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "mesh_simulation_study" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The study |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "mesh_simulation_study",
    "name": "Bracket"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Meshes a simulation study's bodies without solving it, so that the mesh can be looked at first (simulation_mesh); solve_simulation_study then uses this mesh as long as the bodies, their places and the study's mesh sizes stay as they are. The study needs no supports or loads for it. Ask simulation_mesh_estimate first how many elements the sizes give. The design is not changed. Result: study, nodes, elements, bodies (each body's checks), idealized (the beams and shells, which only the solve divides), from_cache (the mesh was there already). Its reference: model_reference {\"command\": \"mesh_simulation_study\"}.",
  "examples": [
    {
      "cmd": "mesh_simulation_study",
      "name": "Bracket"
    }
  ],
  "properties": {
    "cmd": {
      "const": "mesh_simulation_study"
    },
    "name": {
      "description": "The study",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "mesh_simulation_study",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Simulation studies: load cases, forces by geometry, reactions and the mesh before the solve

| Command | Fields | Result |
|---|---|---|
| `mesh_simulation_study` | `name` | `study`, `nodes`, `elements`, `bodies` (each body's checks), `idealised`, `from_cache` |

## Simulation studies: load cases, forces by geometry, reactions and the mesh before the solve

- **Generate Mesh:** `mesh_simulation_study` meshes the study's bodies without
  solving. It needs no support and no load. The mesh is the session's, and
  `solve_simulation_study` uses it body by body as long as the body's shape, its
  place and the study's mesh sizes on it stay as they are; a load, a support or
  a material changes no mesh, except a load's `area`, which the mesh is finer
  on. A study without a mesh (a propeller's, a pump's,
  an airflow's, an aircraft's) is refused. Beams and shells are divided by the
  solve and are listed in `idealised`.

```json
{"cmd": "edit_simulation_study", "name": "Bracket",
 "loads": [{"name": "Push", "faces": ["F1:side2"], "type": "force", "force": [250, 0, 0],
            "direction": {"type": "normal"}}],
 "load_cases": [{"name": "Working", "loads": [["Push", 1]]},
                {"name": "Limit", "loads": [["Push", 1.5]]}]}
{"query": "simulation_mesh_estimate", "study": "Bracket", "mesh": {"max_size": 2}}
{"cmd": "mesh_simulation_study", "name": "Bracket"}
```

## Simulation studies: whose results they are

The session keeps results by the study they were solved for, not by its
name: the results of every kind of study, the load steps of a nonlinear
study while it is solved, the mesh of `mesh_simulation_study` and
the range of `solve_simulation_range`. `simulation_studies` gives each study's
`identity`, a whole number:

- It is given when the study is added, copied or read from a file, stays
  through `edit_simulation_study` (`new_name` too), `undo` and `redo`, and is
  given to no other study of the session. No file has it: a design opened
  again has other numbers.

- A study added under a deleted study's name has another `identity` and none
  of the deleted one's results; `undo` brings those back with their study. A
  solve that ends after its study was deleted leaves its results to that one.

- A study added or copied in this session is `solved: false` before its first
  solve, also with `cache` and results of the same inputs in the folder:
  `solve_simulation_study` with `cache` takes those (`from_cache: true`). The
  studies of an opened design read theirs with `cache` as above.
