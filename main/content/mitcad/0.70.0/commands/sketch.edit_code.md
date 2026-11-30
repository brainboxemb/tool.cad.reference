{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "sketch.edit_code",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/sketch.edit_code.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/sketch.edit_code.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/sketch.edit_code.json)

## Native command JSON Schema

Changes a QR code. Its reference: model\_reference \{"command": "sketch.edit\_code"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.edit_code" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The code (t\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` angle ` | ` number ` | No | Its angle, radians |  |
| ` at ` | ` array ` of (` number `) | No | Its lower left corner: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` ecc ` | ` string ` | No | The error correction level | enum: ` ["L", "M", "Q", "H"] ` |
| ` module ` | ` number ` | No | A module's size, mm |  |
| ` text ` | ` string ` | No | The content |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.edit_code",
    "ecc": "H",
    "id": "t5",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a QR code. Its reference: model_reference {\"command\": \"sketch.edit_code\"}.",
  "examples": [
    {
      "cmd": "sketch.edit_code",
      "ecc": "H",
      "id": "t5",
      "sketch": "F1"
    }
  ],
  "properties": {
    "angle": {
      "description": "Its angle, radians",
      "type": "number"
    },
    "at": {
      "description": "Its lower left corner: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "sketch.edit_code"
    },
    "ecc": {
      "description": "The error correction level",
      "enum": [
        "L",
        "M",
        "Q",
        "H"
      ],
      "type": "string"
    },
    "id": {
      "description": "The code (t<n>)",
      "type": "string"
    },
    "module": {
      "description": "A module's size, mm",
      "type": "number"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "text": {
      "description": "The content",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "id"
  ],
  "title": "sketch.edit_code",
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

Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.edit_code` | `id` (`t5`), and any of `text`, `at`, `module`, `angle`, `ecc` | undo step `Edit QR Code in Sketch1`; refused as `sketch.add_code` |
