{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "edit_comment",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/edit_comment.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/edit_comment.json)

Comments

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/edit_comment.json)

## Native command JSON Schema

Changes a comment's text. Result: changed. Its reference: model\_reference \{"command": "edit\_comment"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_comment" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The comment (C3) | minLength: ` 1 ` |
| ` text ` | ` string ` | Yes | Its new text |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_comment",
    "id": "C1",
    "text": "Make this wall 4 mm"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a comment's text. Result: changed. Its reference: model_reference {\"command\": \"edit_comment\"}.",
  "examples": [
    {
      "cmd": "edit_comment",
      "id": "C1",
      "text": "Make this wall 4 mm"
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_comment"
    },
    "id": {
      "description": "The comment (C3)",
      "minLength": 1,
      "type": "string"
    },
    "text": {
      "description": "Its new text",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id",
    "text"
  ],
  "title": "edit_comment",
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

Comments

| Command | Fields | Result |
|---|---|---|
| `edit_comment` | `id`, `text` | `changed`; undo step `Edit Comment C1`, none when the text stays |
