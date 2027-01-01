{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_motion_study",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_motion_study.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_motion_study.json)

Motion studies and contact sets \> Motion study and contact set commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_motion_study.json)

## Native command JSON Schema

Deletes a motion study. Its reference: model\_reference \{"command": "delete\_motion\_study"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_motion_study" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The motion study by its name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_motion_study",
    "name": "Swing"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a motion study. Its reference: model_reference {\"command\": \"delete_motion_study\"}.",
  "examples": [
    {
      "cmd": "delete_motion_study",
      "name": "Swing"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_motion_study"
    },
    "name": {
      "description": "The motion study by its name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "delete_motion_study",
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

Motion studies and contact sets > Motion study and contact set commands and queries

| Command | Fields | Result |
|---|---|---|
| `delete_motion_study` | `name` | `{}`; undo step `Delete Study1` |
