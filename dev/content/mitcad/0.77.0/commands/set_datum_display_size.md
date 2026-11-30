{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "set_datum_display_size",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/set_datum_display_size.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/set_datum_display_size.json)

Commands \> Visibility and display \> Display size of construction planes and axes

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/set_datum_display_size.json)

## Native command JSON Schema

How large a construction plane (its square's side) or axis (its line) is drawn; only the drawing changes. Its reference: model\_reference \{"command": "set\_datum\_display\_size"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_datum_display_size" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The construction plane or axis | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` size ` | ` number \| null ` | No | mm; null or left out: the default size | exclusiveMinimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_datum_display_size",
    "size": 80,
    "uid": "F3"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "How large a construction plane (its square's side) or axis (its line) is drawn; only the drawing changes. Its reference: model_reference {\"command\": \"set_datum_display_size\"}.",
  "examples": [
    {
      "cmd": "set_datum_display_size",
      "size": 80,
      "uid": "F3"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_datum_display_size"
    },
    "size": {
      "description": "mm; null or left out: the default size",
      "exclusiveMinimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "uid": {
      "description": "The construction plane or axis",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "set_datum_display_size",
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

Commands > Visibility and display > Display size of construction planes and axes

| Command | Fields | Result |
|---|---|---|
| `set_datum_display_size` | `uid` (a construction plane or axis), `size` (mm, greater than 0 and at most 1 000 000; null or left out: drawn fitted to what it is made from, or at the default size) | undo step `Resize Plane1` / `Resize Axis1` unless nothing changes; nothing recomputed |
