{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "resolve_comment",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/resolve_comment.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/resolve_comment.json)

Comments

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/resolve_comment.json)

## Native command JSON Schema

Resolves a comment (from open or addressed). Its reference: model\_reference \{"command": "resolve\_comment"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "resolve_comment" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The comment (C3) | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "resolve_comment",
    "id": "C1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Resolves a comment (from open or addressed). Its reference: model_reference {\"command\": \"resolve_comment\"}.",
  "examples": [
    {
      "cmd": "resolve_comment",
      "id": "C1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "resolve_comment"
    },
    "id": {
      "description": "The comment (C3)",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "resolve_comment",
  "type": "object",
  "x-mitcad-restrictions": [
    "Refused for an MCP client unless Preferences › AI Assistants › Agents may mark to-dos done is on; mark a comment done with address_comment instead.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Comments

| Command | Fields | Result |
|---|---|---|
| `resolve_comment` | `id` | status `resolved` (from open or addressed); undo step `Resolve C1`, none when resolved already. An MCP client's is refused unless *Preferences › AI Assistants › Agents may mark to-dos done* is on (the MCP layer's check; the model does not know who calls) |
