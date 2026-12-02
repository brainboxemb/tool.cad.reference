{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "rename_body",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/rename_body.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/rename_body.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/rename_body.json)

## Native command JSON Schema

Renames a body. Its reference: model\_reference \{"command": "rename\_body"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_body" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | Its new name | minLength: ` 1 ` |
| ` uid ` | ` string ` | Yes | The body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_body",
    "name": "Lid",
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a body. Its reference: model_reference {\"command\": \"rename_body\"}.",
  "examples": [
    {
      "cmd": "rename_body",
      "name": "Lid",
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_body"
    },
    "name": {
      "description": "Its new name",
      "minLength": 1,
      "type": "string"
    },
    "uid": {
      "description": "The body (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid",
    "name"
  ],
  "title": "rename_body",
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

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `rename_body` | `uid` (body), `name` | |

## Folders of the Bodies folder

- Body names are unique within a component (`rename_body` refuses a
  name another body of the same component has); bodies of different
  components may share one, as an imported design's do. A command that
  takes a body by name finds the first body of that name at the marker;
  give the uid where names repeat.
