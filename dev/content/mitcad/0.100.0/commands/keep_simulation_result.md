{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "keep_simulation_result",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/keep_simulation_result.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/keep_simulation_result.json)

Simulation: parameters and kept results

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/keep_simulation_result.json)

## Native command JSON Schema

Keeps a flow study's present result under a name with the design: its numbers and curves, the values of the study's parameters and its settings, no mesh and no flow field. Refused without a result, while it is being solved and when it is out of date. One undo step. Result: result (the name). Its reference: model\_reference \{"command": "keep\_simulation\_result"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "keep_simulation_result" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The study, such as a propeller, wind turbine, fan, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study, or a static study |  |
| ` result ` | ` string ` | No | The result's name; the next free Result 1 when left out |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "keep_simulation_result",
    "name": "Propeller1",
    "result": "Pitch 150"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Keeps a flow study's present result under a name with the design: its numbers and curves, the values of the study's parameters and its settings, no mesh and no flow field. Refused without a result, while it is being solved and when it is out of date. One undo step. Result: result (the name). Its reference: model_reference {\"command\": \"keep_simulation_result\"}.",
  "examples": [
    {
      "cmd": "keep_simulation_result",
      "name": "Propeller1",
      "result": "Pitch 150"
    }
  ],
  "properties": {
    "cmd": {
      "const": "keep_simulation_result"
    },
    "name": {
      "description": "The study, such as a propeller, wind turbine, fan, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study, or a static study",
      "type": "string"
    },
    "result": {
      "description": "The result's name; the next free Result 1 when left out",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "keep_simulation_result",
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
| `keep_simulation_result` | `name`, `result` (its name; the next free `Result 1` when left out) | `result` |

## Linked wings

`same_shape` compares the evaluated wings without the names of their sections;
`change` is the second less the first. Lengths are in mm, volumes in mm³, masses
in kg, `inertia` in kg·mm² about the center of gravity along the design's axes;
of the bodies the structures have, each once. `notes` of a structure name the
parts without a material, which count as steel. To compare how the aircraft
flies with each, link the study to one, solve it and keep the result
(`keep_simulation_result`), link it to the other and solve again:
`simulation_comparison` has both.
