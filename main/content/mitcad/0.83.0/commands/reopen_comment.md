{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "reopen_comment",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/reopen_comment.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/reopen_comment.json)

Comments

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/reopen_comment.json)

## Native command JSON Schema

Opens a comment again, with an optional reply saying why. Its reference: model\_reference \{"command": "reopen\_comment"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "reopen_comment" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The comment (C3) | minLength: ` 1 ` |
| ` author ` | ` string ` | No | Set by MCP to the client's name; a value given is replaced |  |
| ` text ` | ` string ` | No | A reply saying why |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "reopen_comment",
    "id": "C1",
    "text": "The wall is still 2 mm"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Opens a comment again, with an optional reply saying why. Its reference: model_reference {\"command\": \"reopen_comment\"}.",
  "examples": [
    {
      "cmd": "reopen_comment",
      "id": "C1",
      "text": "The wall is still 2 mm"
    }
  ],
  "properties": {
    "author": {
      "description": "Set by MCP to the client's name; a value given is replaced",
      "type": "string"
    },
    "cmd": {
      "const": "reopen_comment"
    },
    "id": {
      "description": "The comment (C3)",
      "minLength": 1,
      "type": "string"
    },
    "text": {
      "description": "A reply saying why",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "reopen_comment",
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
| `reopen_comment` | `id`, optional `text` (a reply saying why) and `author` | status `open`; undo step `Reopen C1`. An open comment without a `text` changes nothing; with one it gets the reply |
