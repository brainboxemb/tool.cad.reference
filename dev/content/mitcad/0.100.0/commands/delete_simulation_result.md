{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_simulation_result",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_simulation_result.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_simulation_result.json)

Simulation: parameters and kept results

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_simulation_result.json)

## Native command JSON Schema

Deletes a kept result of a flow study. One undo step. Its reference: model\_reference \{"command": "delete\_simulation\_result"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_simulation_result" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The study, such as a propeller, wind turbine, fan, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study, or a static study |  |
| ` result ` | ` string ` | Yes | The kept result |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_simulation_result",
    "name": "Propeller1",
    "result": "Result 1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a kept result of a flow study. One undo step. Its reference: model_reference {\"command\": \"delete_simulation_result\"}.",
  "examples": [
    {
      "cmd": "delete_simulation_result",
      "name": "Propeller1",
      "result": "Result 1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_simulation_result"
    },
    "name": {
      "description": "The study, such as a propeller, wind turbine, fan, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study, or a static study",
      "type": "string"
    },
    "result": {
      "description": "The kept result",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name",
    "result"
  ],
  "title": "delete_simulation_result",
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
| `delete_simulation_result` | `name`, `result` | |
