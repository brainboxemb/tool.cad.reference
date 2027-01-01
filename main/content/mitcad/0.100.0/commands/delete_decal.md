{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_decal",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_decal.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_decal.json)

Decals

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_decal.json)

## Native command JSON Schema

Deletes a decal. Its reference: model\_reference \{"command": "delete\_decal"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_decal" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The decal by its name (Decal1) | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_decal",
    "name": "Decal1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a decal. Its reference: model_reference {\"command\": \"delete_decal\"}.",
  "examples": [
    {
      "cmd": "delete_decal",
      "name": "Decal1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_decal"
    },
    "name": {
      "description": "The decal by its name (Decal1)",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "delete_decal",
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

Decals

| Command | Fields | Result |
|---|---|---|
| `delete_decal` | `name` | undo step `Delete Decal1` |
