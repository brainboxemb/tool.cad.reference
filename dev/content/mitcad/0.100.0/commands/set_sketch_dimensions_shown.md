{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_sketch_dimensions_shown",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_sketch_dimensions_shown.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_sketch_dimensions_shown.json)

Show Dimensions of a sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_sketch_dimensions_shown.json)

## Native command JSON Schema

Show Dimensions of a sketch: its dimensions drawn while it is shown and not edited. Its reference: model\_reference \{"command": "set\_sketch\_dimensions\_shown"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_sketch_dimensions_shown" ` | Yes |  |  |
| ` shown ` | ` boolean ` | Yes | Drawn or not |  |
| ` sketch ` | ` string ` | Yes | The sketch | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_sketch_dimensions_shown",
    "shown": true,
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show Dimensions of a sketch: its dimensions drawn while it is shown and not edited. Its reference: model_reference {\"command\": \"set_sketch_dimensions_shown\"}.",
  "examples": [
    {
      "cmd": "set_sketch_dimensions_shown",
      "shown": true,
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_sketch_dimensions_shown"
    },
    "shown": {
      "description": "Drawn or not",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "shown"
  ],
  "title": "set_sketch_dimensions_shown",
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

Show Dimensions of a sketch

| Command | Fields | Result |
|---|---|---|
| `set_sketch_dimensions_shown` | `sketch` (a planar sketch, `F3`), `shown` | undo step `Show Dimensions of Sketch1` / `Hide Dimensions of Sketch1` unless nothing changes; nothing recomputed; a feature that is not there, or one that is not a planar sketch (a 3D sketch, a plane), is refused |

## Show Dimensions of a sketch

```json
{"cmd": "set_sketch_dimensions_shown", "sketch": "F1", "shown": true}
```
