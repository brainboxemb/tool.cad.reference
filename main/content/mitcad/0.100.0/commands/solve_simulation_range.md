{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "solve_simulation_range",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/solve_simulation_range.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/solve_simulation_range.json)

Simulation: parameters and kept results

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/solve_simulation_range.json)

## Native command JSON Schema

Solves a flow study or a static study over a range of one or two of the parameters it lists, for a static study also of the angle of attack or the speed of its Aircraft Loads (Air.angle, Air.speed for a load Air), on a copy of the design: the design, its undo history and the study's present result stay as they are. The steps are solved one at a time, the first parameter the slower one; ask simulation\_range\_estimate first for how many and how long. A step that cannot be made or solved is a row with its failure in words. Result: study, ended ("done" or "cancelled"), steps, and per finished step the numbers and curves in the shape of simulation\_comparison; simulation\_range gives them again with the best step. Its reference: model\_reference \{"command": "solve\_simulation\_range"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "solve_simulation_range" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The study, such as a propeller, wind turbine, fan, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study, or a static study |  |
| ` parameters ` | ` array ` of (` object `) | Yes | The range of one or two of the study's parameters, at most 200 steps in all | minItems: ` 1 `; maxItems: ` 2 ` |
| ` cache ` | ` string ` | No | A results folder: each step's results are taken from it when it has them and written to it (writes files) |  |
| ` gpu ` | ` boolean ` | No | Whether an external flow may be solved on the GPU; false: the CPU only | default: ` true ` |


### Structure: ` parameters `

- ` Array item ` — ` object `
    - ` first ` — ` number \| string ` (required in this object): Its first value: a number in mm, radians or without a unit, or a text with units
    - ` last ` — ` number \| string ` (required in this object): Its last value
    - ` parameter ` — ` string ` (required in this object): The parameter's name, or in a static study \<load\>.angle (degrees) or \<load\>.speed (m/s) of an Aircraft Load
    - ` steps ` — ` integer ` (required in this object): How many values, the first and the last among them; minimum: ` 2 `; maximum: ` 50 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "solve_simulation_range",
    "name": "Propeller1",
    "parameters": [
      {
        "first": "120 mm",
        "last": "180 mm",
        "parameter": "Pitch",
        "steps": 5
      }
    ]
  },
  {
    "cmd": "solve_simulation_range",
    "name": "Spar",
    "parameters": [
      {
        "first": "8 mm",
        "last": "12 mm",
        "parameter": "Tube",
        "steps": 3
      },
      {
        "first": 0,
        "last": 10,
        "parameter": "Air.angle",
        "steps": 5
      }
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Solves a flow study or a static study over a range of one or two of the parameters it lists, for a static study also of the angle of attack or the speed of its Aircraft Loads (Air.angle, Air.speed for a load Air), on a copy of the design: the design, its undo history and the study's present result stay as they are. The steps are solved one at a time, the first parameter the slower one; ask simulation_range_estimate first for how many and how long. A step that cannot be made or solved is a row with its failure in words. Result: study, ended (\"done\" or \"cancelled\"), steps, and per finished step the numbers and curves in the shape of simulation_comparison; simulation_range gives them again with the best step. Its reference: model_reference {\"command\": \"solve_simulation_range\"}.",
  "examples": [
    {
      "cmd": "solve_simulation_range",
      "name": "Propeller1",
      "parameters": [
        {
          "first": "120 mm",
          "last": "180 mm",
          "parameter": "Pitch",
          "steps": 5
        }
      ]
    },
    {
      "cmd": "solve_simulation_range",
      "name": "Spar",
      "parameters": [
        {
          "first": "8 mm",
          "last": "12 mm",
          "parameter": "Tube",
          "steps": 3
        },
        {
          "first": 0,
          "last": 10,
          "parameter": "Air.angle",
          "steps": 5
        }
      ]
    }
  ],
  "properties": {
    "cache": {
      "description": "A results folder: each step's results are taken from it when it has them and written to it (writes files)",
      "type": "string"
    },
    "cmd": {
      "const": "solve_simulation_range"
    },
    "gpu": {
      "default": true,
      "description": "Whether an external flow may be solved on the GPU; false: the CPU only",
      "type": "boolean"
    },
    "name": {
      "description": "The study, such as a propeller, wind turbine, fan, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study, or a static study",
      "type": "string"
    },
    "parameters": {
      "description": "The range of one or two of the study's parameters, at most 200 steps in all",
      "items": {
        "additionalProperties": false,
        "properties": {
          "first": {
            "description": "Its first value: a number in mm, radians or without a unit, or a text with units",
            "type": [
              "number",
              "string"
            ]
          },
          "last": {
            "description": "Its last value",
            "type": [
              "number",
              "string"
            ]
          },
          "parameter": {
            "description": "The parameter's name, or in a static study <load>.angle (degrees) or <load>.speed (m/s) of an Aircraft Load",
            "type": "string"
          },
          "steps": {
            "description": "How many values, the first and the last among them",
            "maximum": 50,
            "minimum": 2,
            "type": "integer"
          }
        },
        "required": [
          "parameter",
          "first",
          "last",
          "steps"
        ],
        "type": "object"
      },
      "maxItems": 2,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "name",
    "parameters"
  ],
  "title": "solve_simulation_range",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Simulation: parameters and kept results

| Command | Fields | Result |
|---|---|---|
| `solve_simulation_range` | `name`, `parameters` (one or two of `{parameter, first, last, steps}`), `cache`, `gpu` (true) | as `simulation_range` |

## Simulation: parameters and kept results

```json
{"cmd": "set_simulation_parameters", "name": "Propeller1", "parameters": ["Pitch"]}
{"cmd": "solve_simulation_range", "name": "Propeller1",
 "parameters": [{"parameter": "Pitch", "first": "120 mm", "last": "180 mm", "steps": 5}]}
{"query": "simulation_range", "study": "Propeller1", "best_by": "efficiency"}
{"cmd": "use_simulation_values", "name": "Propeller1", "step": 4}
```

`mitcad-cli simulate <design> <study> --range "Pitch=120 mm:180 mm:5"` solves a
range of a saved design whose study lists the parameter.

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

## Simulation: whose results they are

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

## Simulation: aircraft loads

**A static study's parameters, kept results and range** go by the commands of
"Simulation: parameters and kept results". Besides the listed parameters,
`solve_simulation_range` takes `<load>.angle` (degrees) and `<load>.speed` (m/s)
of an Aircraft Load, which are not listed:

```json
{"cmd": "solve_simulation_range", "name": "Spar", "parameters": [
  {"parameter": "Pull-up.angle", "first": 0, "last": 10, "steps": 5},
  {"parameter": "SparDiameter", "first": "8 mm", "last": "12 mm", "steps": 3}]}
```

- The load has the row's own flight in place of the solved one; the design and
  the study stay as they are. `use_simulation_values` puts the step's parameters
  into the design and its flight into the load, in one undo step.

- The numbers: for each load case `<load case>.max_displacement` (mm),
  `<load case>.max_von_mises` (MPa) and `<load case>.min_safety_factor`; `mass`
  (kg); for each Aircraft Load `<load>.lift`, `<load>.drag` (N),
  `<load>.lift_coefficient`, `<load>.drag_coefficient` and `<load>.load_factor`.
  There are no curves.

- A step that differs from the one before only by its loads is solved on the same
  mesh.

- `mitcad-cli simulate wing.mitcad Spar --range "Pull-up.angle=0:10:5"`.
