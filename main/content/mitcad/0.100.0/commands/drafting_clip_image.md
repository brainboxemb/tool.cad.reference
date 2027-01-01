{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_clip_image",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_clip_image.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_clip_image.json)

2D drafting \> Images and PDF underlays \> \`drafting\_clip\_image\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_clip_image.json)

## Native command JSON Schema

Clips an image or a PDF underlay of a drawing's 2D drafting (mitcad#5219), one undo step: op new gives a new boundary (points: two opposite corners of a rectangle, or a polygon of three points or more, in the space; inverted keeps what is outside it), on and off apply the boundary it has or not, delete takes the boundary away, invert switches what it keeps. Result: drawing, handle. Its reference: model\_reference \{"command": "drafting\_clip\_image"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_clip_image" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handle ` | ` string ` | Yes | The image or PDF underlay, by its handle |  |
| ` op ` | ` string ` | Yes | What is done to the clip | enum: ` ["new", "on", "off", "delete", "invert"] ` |
| ` inverted ` | ` boolean ` | No | The new boundary keeps what is outside it |  |
| ` points ` | ` array ` of (` array ` of (` number `)) | No | The new boundary's points (op new) |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the entity is in its paper space; left out, in the model space | minimum: ` 0 ` |


### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_clip_image",
    "drawing": "D1",
    "handle": "2A0",
    "op": "new",
    "points": [
      [
        10,
        10
      ],
      [
        60,
        40
      ]
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Clips an image or a PDF underlay of a drawing's 2D drafting (mitcad#5219), one undo step: op new gives a new boundary (points: two opposite corners of a rectangle, or a polygon of three points or more, in the space; inverted keeps what is outside it), on and off apply the boundary it has or not, delete takes the boundary away, invert switches what it keeps. Result: drawing, handle. Its reference: model_reference {\"command\": \"drafting_clip_image\"}.",
  "examples": [
    {
      "cmd": "drafting_clip_image",
      "drawing": "D1",
      "handle": "2A0",
      "op": "new",
      "points": [
        [
          10,
          10
        ],
        [
          60,
          40
        ]
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_clip_image"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "handle": {
      "description": "The image or PDF underlay, by its handle",
      "type": "string"
    },
    "inverted": {
      "description": "The new boundary keeps what is outside it",
      "type": "boolean"
    },
    "op": {
      "description": "What is done to the clip",
      "enum": [
        "new",
        "on",
        "off",
        "delete",
        "invert"
      ],
      "type": "string"
    },
    "points": {
      "description": "The new boundary's points (op new)",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "sheet": {
      "description": "A sheet (from 0): the entity is in its paper space; left out, in the model space",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "handle",
    "op"
  ],
  "title": "drafting_clip_image",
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

#### `drafting_clip_image`

```json
{"cmd": "drafting_clip_image", "drawing": "D1", "handle": "2A", "op": "new", "points": [[10, 60], [35, 85]]}
```

- `op`: `new` with `points` (two opposite corners of a rectangle, or a
  polygon of three points or more, in the space; `inverted` keeps what is
  outside it), `on`, `off` (the boundary kept, not applied), `delete`,
  `invert`. An image or a PDF underlay; `sheet` as above.
