{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "clear_face_appearances",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/clear_face_appearances.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/clear_face_appearances.json)

Commands \> Appearances of faces

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/clear_face_appearances.json)

## Native command JSON Schema

Takes every face appearance of a body away. Its reference: model\_reference \{"command": "clear\_face\_appearances"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "clear_face_appearances" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The body | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "clear_face_appearances",
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Takes every face appearance of a body away. Its reference: model_reference {\"command\": \"clear_face_appearances\"}.",
  "examples": [
    {
      "cmd": "clear_face_appearances",
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "cmd": {
      "const": "clear_face_appearances"
    },
    "uid": {
      "description": "The body",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "clear_face_appearances",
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

Commands > Appearances of faces

| Command | Fields | Result |
|---|---|---|
| `clear_face_appearances` | `uid` | undo step `Clear Face Appearances of Body1` unless the body has none |
