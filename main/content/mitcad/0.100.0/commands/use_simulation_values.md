{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "use_simulation_values",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/use_simulation_values.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/use_simulation_values.json)

Simulation: parameters and kept results

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/use_simulation_values.json)

## Native command JSON Schema

Puts the parameters' values of a kept result, or of a step of the study's last range, back into the design, and the angle and the speed of a static study's Aircraft Loads into them. Refused where the design has a parameter no more, an expression drives it now or its limits do not take the value. One undo step (none when the design has the values). Result: changed. Give either result or step. Its reference: model\_reference \{"command": "use\_simulation\_values"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "use_simulation_values" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The study, such as a propeller, wind turbine, fan, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study, or a static study |  |
| ` result ` | ` string ` | No | The kept result |  |
| ` step ` | ` integer ` | No | The step of the study's last range (simulation\_range), from 1 | minimum: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "use_simulation_values",
    "name": "Propeller1",
    "result": "Pitch 150"
  },
  {
    "cmd": "use_simulation_values",
    "name": "Propeller1",
    "step": 3
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Puts the parameters' values of a kept result, or of a step of the study's last range, back into the design, and the angle and the speed of a static study's Aircraft Loads into them. Refused where the design has a parameter no more, an expression drives it now or its limits do not take the value. One undo step (none when the design has the values). Result: changed. Give either result or step. Its reference: model_reference {\"command\": \"use_simulation_values\"}.",
  "examples": [
    {
      "cmd": "use_simulation_values",
      "name": "Propeller1",
      "result": "Pitch 150"
    },
    {
      "cmd": "use_simulation_values",
      "name": "Propeller1",
      "step": 3
    }
  ],
  "properties": {
    "cmd": {
      "const": "use_simulation_values"
    },
    "name": {
      "description": "The study, such as a propeller, wind turbine, fan, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study, or a static study",
      "type": "string"
    },
    "result": {
      "description": "The kept result",
      "type": "string"
    },
    "step": {
      "description": "The step of the study's last range (simulation_range), from 1",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "use_simulation_values",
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
| `use_simulation_values` | `name`, and either `result` or `step` (of the last range, from 1) | `changed` |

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

## Simulation: aircraft loads

**A static study's parameters, kept results and range** go by the commands of
"Simulation: parameters and kept results". Besides the listed parameters,
`solve_simulation_range` takes `<load>.angle` (degrees) and `<load>.speed` (m/s)
of an Aircraft Load, which are not listed:

- The load has the row's own flight in place of the solved one; the design and
  the study stay as they are. `use_simulation_values` puts the step's parameters
  into the design and its flight into the load, in one undo step.
