{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_flat_pattern",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/remove_flat_pattern.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/remove_flat_pattern.json)

Commands \> remove\_flat\_pattern

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/remove_flat_pattern.json)

## Native command JSON Schema

Removes a body's Flat Pattern. Its reference: model\_reference \{"command": "remove\_flat\_pattern"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The sheet-metal body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` cmd ` | ` "remove_flat_pattern" ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "body": "F3.b0",
    "cmd": "remove_flat_pattern"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes a body's Flat Pattern. Its reference: model_reference {\"command\": \"remove_flat_pattern\"}.",
  "examples": [
    {
      "body": "F3.b0",
      "cmd": "remove_flat_pattern"
    }
  ],
  "properties": {
    "body": {
      "description": "The sheet-metal body (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "cmd": {
      "const": "remove_flat_pattern"
    }
  },
  "required": [
    "cmd",
    "body"
  ],
  "title": "remove_flat_pattern",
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

### remove_flat_pattern

Removes a sheet-metal body's Flat Pattern item; the body then develops with
the settings a new item would get. An MCP model command.

```json
{"cmd": "remove_flat_pattern","body":"F3.b0"}
```

One undo step that recomputes nothing. A body without an item is refused in
words, the body named as the browser names it (`Bracket has no Flat
Pattern`). Code: `core/model/src/document/flat_patterns.rs`.
