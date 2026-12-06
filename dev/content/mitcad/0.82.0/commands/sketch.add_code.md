{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "sketch.add_code",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/sketch.add_code.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/sketch.add_code.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/sketch.add_code.json)

## Native command JSON Schema

A QR code of a text. Its reference: model\_reference \{"command": "sketch.add\_code"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.add_code" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` text ` | ` string ` | Yes | The content |  |
| ` angle ` | ` number ` | No | Its angle, radians |  |
| ` at ` | ` array ` of (` number `) | No | Its lower left corner; default \[0, 0\]: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` ecc ` | ` string ` | No | The error correction level | default: ` "M" `; enum: ` ["L", "M", "Q", "H"] ` |
| ` kind ` | ` string ` | No | The code | enum: ` ["qr"] ` |
| ` module ` | ` number ` | No | A module's size, mm | default: ` 1 ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.add_code",
    "module": 0.8,
    "sketch": "F1",
    "text": "https://example.org"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A QR code of a text. Its reference: model_reference {\"command\": \"sketch.add_code\"}.",
  "examples": [
    {
      "cmd": "sketch.add_code",
      "module": 0.8,
      "sketch": "F1",
      "text": "https://example.org"
    }
  ],
  "properties": {
    "angle": {
      "description": "Its angle, radians",
      "type": "number"
    },
    "at": {
      "description": "Its lower left corner; default [0, 0]: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "sketch.add_code"
    },
    "ecc": {
      "default": "M",
      "description": "The error correction level",
      "enum": [
        "L",
        "M",
        "Q",
        "H"
      ],
      "type": "string"
    },
    "kind": {
      "description": "The code",
      "enum": [
        "qr"
      ],
      "type": "string"
    },
    "module": {
      "default": 1,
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
    "text"
  ],
  "title": "sketch.add_code",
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
| `sketch.add_code` | `text` (the content), `at` (the lower left corner, default [0, 0]), `module` (mm, default 1), `angle`, `kind` (`qr`), `ecc` (`L`, `M` default, `Q`, `H`) (mitcad#473) | a text with `code` (see the sketch definition's `texts`), `texts` [its id]; undo step `Add QR Code to Sketch1`; a content no QR code holds (too long for the level) or a module of no size is refused |
