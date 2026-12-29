{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "rename_simulation_result",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/rename_simulation_result.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/rename_simulation_result.json)

Simulation studies: parameters, kept results and ranges

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/rename_simulation_result.json)

## Native command JSON Schema

Gives a kept result of a flow study another name. One undo step. Result: result (the name). Its reference: model\_reference \{"command": "rename\_simulation\_result"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_simulation_result" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The propeller, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study |  |
| ` new_name ` | ` string ` | Yes | Its new name, free in the study |  |
| ` result ` | ` string ` | Yes | The kept result |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_simulation_result",
    "name": "Propeller1",
    "new_name": "Pitch 150",
    "result": "Result 1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Gives a kept result of a flow study another name. One undo step. Result: result (the name). Its reference: model_reference {\"command\": \"rename_simulation_result\"}.",
  "examples": [
    {
      "cmd": "rename_simulation_result",
      "name": "Propeller1",
      "new_name": "Pitch 150",
      "result": "Result 1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_simulation_result"
    },
    "name": {
      "description": "The propeller, pump, external flow (kind airflow) or aircraft (kind aerodynamics) study",
      "type": "string"
    },
    "new_name": {
      "description": "Its new name, free in the study",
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
    "result",
    "new_name"
  ],
  "title": "rename_simulation_result",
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

Simulation studies: parameters, kept results and ranges

| Command | Fields | Result |
|---|---|---|
| `rename_simulation_result` | `name`, `result`, `new_name` | `result` |
