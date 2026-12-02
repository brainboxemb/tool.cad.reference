{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "set_body_transparent",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/set_body_transparent.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/set_body_transparent.json)

Commands \> Visibility and display \> Transparent bodies and occurrences

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/set_body_transparent.json)

## Native command JSON Schema

Draws a body see-through or opaque. Its reference: model\_reference \{"command": "set\_body\_transparent"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_body_transparent" ` | Yes |  |  |
| ` transparent ` | ` boolean ` | Yes | See-through or opaque |  |
| ` uid ` | ` string ` | Yes | The body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_body_transparent",
    "transparent": true,
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draws a body see-through or opaque. Its reference: model_reference {\"command\": \"set_body_transparent\"}.",
  "examples": [
    {
      "cmd": "set_body_transparent",
      "transparent": true,
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_body_transparent"
    },
    "transparent": {
      "description": "See-through or opaque",
      "type": "boolean"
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
    "transparent"
  ],
  "title": "set_body_transparent",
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

Commands > Visibility and display > Transparent bodies and occurrences

| Command | Fields | Result |
|---|---|---|
| `set_body_transparent` | `uid`, `transparent` | undo step `Make Body1 Transparent` / `Make Body1 Opaque` unless nothing changes; nothing recomputed; the body must exist at the marker |
