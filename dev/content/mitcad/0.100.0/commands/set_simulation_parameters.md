{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_simulation_parameters",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_simulation_parameters.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_simulation_parameters.json)

Simulation: parameters and kept results

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_simulation_parameters.json)

## Native command JSON Schema

Sets the design's parameters a flow study lists, in place of those it has. Refused: an unknown parameter, a text, a measured one, and one an expression drives (with what drives it). One undo step that recomputes nothing. Result: parameters. Its reference: model\_reference \{"command": "set\_simulation\_parameters"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_simulation_parameters" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The study, such as a propeller, wind turbine, fan, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study, or a static study |  |
| ` parameters ` | ` array ` of (` string `) | Yes | The parameters by name, in the order they are shown; \[\] for none | maxItems: ` 20 ` |


### Structure: ` parameters `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_simulation_parameters",
    "name": "Propeller1",
    "parameters": [
      "Pitch",
      "Chord"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the design's parameters a flow study lists, in place of those it has. Refused: an unknown parameter, a text, a measured one, and one an expression drives (with what drives it). One undo step that recomputes nothing. Result: parameters. Its reference: model_reference {\"command\": \"set_simulation_parameters\"}.",
  "examples": [
    {
      "cmd": "set_simulation_parameters",
      "name": "Propeller1",
      "parameters": [
        "Pitch",
        "Chord"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_simulation_parameters"
    },
    "name": {
      "description": "The study, such as a propeller, wind turbine, fan, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study, or a static study",
      "type": "string"
    },
    "parameters": {
      "description": "The parameters by name, in the order they are shown; [] for none",
      "items": {
        "type": "string"
      },
      "maxItems": 20,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "name",
    "parameters"
  ],
  "title": "set_simulation_parameters",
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
| `set_simulation_parameters` | `name`, `parameters` (names, at most 20, in place of those listed) | `parameters` |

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
