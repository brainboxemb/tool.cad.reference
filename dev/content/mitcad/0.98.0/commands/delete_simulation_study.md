{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "delete_simulation_study",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/delete_simulation_study.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/delete_simulation_study.json)

Simulation studies

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/delete_simulation_study.json)

## Native command JSON Schema

Deletes a simulation study. One undo step. Its reference: model\_reference \{"command": "delete\_simulation\_study"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_simulation_study" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The study |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_simulation_study",
    "name": "Bracket"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a simulation study. One undo step. Its reference: model_reference {\"command\": \"delete_simulation_study\"}.",
  "examples": [
    {
      "cmd": "delete_simulation_study",
      "name": "Bracket"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_simulation_study"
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
  "title": "delete_simulation_study",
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

Simulation studies

| Command | Fields | Result |
|---|---|---|
| `delete_simulation_study` | `name` | undo step `Delete Bracket` |
