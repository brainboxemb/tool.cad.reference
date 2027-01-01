{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_measurement",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_measurement.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_measurement.json)

Measurement objects

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_measurement.json)

## Native command JSON Schema

Deletes a measurement. Its reference: model\_reference \{"command": "delete\_measurement"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_measurement" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The annotation (measurement) by its name (Distance1) | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_measurement",
    "name": "Distance1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a measurement. Its reference: model_reference {\"command\": \"delete_measurement\"}.",
  "examples": [
    {
      "cmd": "delete_measurement",
      "name": "Distance1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_measurement"
    },
    "name": {
      "description": "The annotation (measurement) by its name (Distance1)",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "delete_measurement",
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

Measurement objects

| Command | Fields | Result |
|---|---|---|
| `delete_measurement` | `name` | undo step `Delete Distance1` |
