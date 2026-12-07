{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sketch.insert_block",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/sketch.insert_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/sketch.insert_block.json)

Sketch blocks

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/sketch.insert_block.json)

## Native command JSON Schema

Insert Block: an instance of one of the design's sketch blocks, a rigid copy that follows every edit of the block, placed and turned by constraints and dimensions on its points and curves (its base point, its direction line). Result: the editing commands' fields, block, name, instance (k\<n\>). Its reference: model\_reference \{"command": "sketch.insert\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` block ` | ` string ` | Yes | The block, by its name or its number |  |
| ` cmd ` | ` "sketch.insert_block" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` angle ` | ` number ` | No | Its turn from the sketch's x axis, radians (0 when left out) |  |
| ` at ` | ` string ` \| ` array ` of (` number `) | No | Where its base point goes; the origin when left out: an existing point "p\<n\>", or \[x, y\] in mm (numbers: it is read once and cannot follow parameters) |  |


### Structure: ` at `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "angle": 0.5,
    "at": [
      60,
      0
    ],
    "block": "Slot",
    "cmd": "sketch.insert_block",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Insert Block: an instance of one of the design's sketch blocks, a rigid copy that follows every edit of the block, placed and turned by constraints and dimensions on its points and curves (its base point, its direction line). Result: the editing commands' fields, block, name, instance (k<n>). Its reference: model_reference {\"command\": \"sketch.insert_block\"}.",
  "examples": [
    {
      "angle": 0.5,
      "at": [
        60,
        0
      ],
      "block": "Slot",
      "cmd": "sketch.insert_block",
      "sketch": "F1"
    }
  ],
  "properties": {
    "angle": {
      "description": "Its turn from the sketch's x axis, radians (0 when left out)",
      "type": "number"
    },
    "at": {
      "description": "Where its base point goes; the origin when left out: an existing point \"p<n>\", or [x, y] in mm (numbers: it is read once and cannot follow parameters)",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "block": {
      "description": "The block, by its name or its number",
      "type": "string"
    },
    "cmd": {
      "const": "sketch.insert_block"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "block"
  ],
  "title": "sketch.insert_block",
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

Sketch blocks

| Command | Fields | Notes |
|---|---|---|
| `sketch.insert_block` | `sketch`, `block`, `at` ([x, y] or a point, default the origin), `angle` (radians) | Insert Block: an instance, its base point at `at`; refused into the block being edited or a block that holds it; result with `instance` |
