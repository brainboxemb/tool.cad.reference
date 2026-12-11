{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "set_occurrence_transparent",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/set_occurrence_transparent.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/set_occurrence_transparent.json)

Commands \> Visibility and display \> Transparent bodies and occurrences

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/set_occurrence_transparent.json)

## Native command JSON Schema

Draws an occurrence, with what it contains, see-through or opaque. Its reference: model\_reference \{"command": "set\_occurrence\_transparent"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_occurrence_transparent" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` transparent ` | ` boolean ` | Yes | true see-through, false opaque |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_occurrence_transparent",
    "occurrence": "Bracket:1",
    "transparent": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draws an occurrence, with what it contains, see-through or opaque. Its reference: model_reference {\"command\": \"set_occurrence_transparent\"}.",
  "examples": [
    {
      "cmd": "set_occurrence_transparent",
      "occurrence": "Bracket:1",
      "transparent": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_occurrence_transparent"
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
      "type": "string"
    },
    "transparent": {
      "description": "true see-through, false opaque",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "occurrence",
    "transparent"
  ],
  "title": "set_occurrence_transparent",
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
| `set_occurrence_transparent` | `occurrence` (uid, name or path, as for `set_occurrence_visible`), `transparent` | undo step `Make Bracket:1 Transparent` / `Make Bracket:1 Opaque` unless nothing changes; nothing recomputed |
