{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "delete_appearance",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/delete_appearance.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/delete_appearance.json)

Commands \> Appearances

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/delete_appearance.json)

## Native command JSON Schema

Deletes a document appearance; bodies and faces that used it get the default look. Result: bodies, faces. Its reference: model\_reference \{"command": "delete\_appearance"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_appearance" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The appearance |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_appearance",
    "id": "red_gloss"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a document appearance; bodies and faces that used it get the default look. Result: bodies, faces. Its reference: model_reference {\"command\": \"delete_appearance\"}.",
  "examples": [
    {
      "cmd": "delete_appearance",
      "id": "red_gloss"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_appearance"
    },
    "id": {
      "description": "The appearance",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "delete_appearance",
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

Commands > Appearances

| Command | Fields | Result |
|---|---|---|
| `delete_appearance` | `id` | `bodies`: those that used it, which get the default look, and `faces` (`{"body", "face"}`) that used it, which get their body's, in the same undo step `Delete Appearance Red` |
