{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "change_simulation_parameters",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/change_simulation_parameters.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/change_simulation_parameters.json)

Simulation: parameters and kept results

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/change_simulation_parameters.json)

## Native command JSON Schema

Changes parameters a flow study lists: the ordinary parameter edit, so the design itself changes and the study's results are out of date. One undo step for all of them (none when nothing changes). Result: changed (the parameters whose values changed, those that follow among them). Its reference: model\_reference \{"command": "change\_simulation\_parameters"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "change_simulation_parameters" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The study, such as a propeller, wind turbine, fan, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study, or a static study |  |
| ` values ` | ` object ` | Yes | The new value of each parameter by its name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "change_simulation_parameters",
    "name": "Propeller1",
    "values": {
      "Pitch": "160 mm"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes parameters a flow study lists: the ordinary parameter edit, so the design itself changes and the study's results are out of date. One undo step for all of them (none when nothing changes). Result: changed (the parameters whose values changed, those that follow among them). Its reference: model_reference {\"command\": \"change_simulation_parameters\"}.",
  "examples": [
    {
      "cmd": "change_simulation_parameters",
      "name": "Propeller1",
      "values": {
        "Pitch": "160 mm"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "change_simulation_parameters"
    },
    "name": {
      "description": "The study, such as a propeller, wind turbine, fan, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study, or a static study",
      "type": "string"
    },
    "values": {
      "additionalProperties": {
        "description": "A number in mm, radians or without a unit, or a text with units (160 mm)",
        "type": [
          "number",
          "string"
        ]
      },
      "description": "The new value of each parameter by its name",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "name",
    "values"
  ],
  "title": "change_simulation_parameters",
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
| `change_simulation_parameters` | `name`, `values` (`{"Pitch": "160 mm"}`: a number in mm, radians or without a unit, or a text with units) | `changed` |
