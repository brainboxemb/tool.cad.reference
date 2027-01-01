{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "calibrate_image_reference",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/calibrate_image_reference.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/calibrate_image_reference.json)

Image references

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/calibrate_image_reference.json)

## Native command JSON Schema

Scales an image reference so that two points or two pixels lie a distance apart. Result: scale (a pixel's new size, mm). Its reference: model\_reference \{"command": "calibrate\_image\_reference"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "calibrate_image_reference" ` | Yes |  |  |
| ` distance ` | ` number ` | Yes | Their distance, mm | exclusiveMinimum: ` 0 ` |
| ` name ` | ` string ` | Yes | The image reference by its name (Image1) | minLength: ` 1 ` |
| ` pixels ` | ` array ` of (` array ` of (` number `)) | No | Instead of points: two pixels \[u, v\] | minItems: ` 2 `; maxItems: ` 2 ` |
| ` points ` | ` array ` of (` array ` of (` number `)) | No | Instead of pixels: two design points | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` pixels `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` points `

- ` Array item ` — ` array ` of (` number `): A design point, projected onto the image's plane; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "calibrate_image_reference",
    "distance": 450,
    "name": "Image1",
    "pixels": [
      [
        112,
        640
      ],
      [
        1530,
        640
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
  "description": "Scales an image reference so that two points or two pixels lie a distance apart. Result: scale (a pixel's new size, mm). Its reference: model_reference {\"command\": \"calibrate_image_reference\"}.",
  "examples": [
    {
      "cmd": "calibrate_image_reference",
      "distance": 450,
      "name": "Image1",
      "pixels": [
        [
          112,
          640
        ],
        [
          1530,
          640
        ]
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "calibrate_image_reference"
    },
    "distance": {
      "description": "Their distance, mm",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "name": {
      "description": "The image reference by its name (Image1)",
      "minLength": 1,
      "type": "string"
    },
    "pixels": {
      "description": "Instead of points: two pixels [u, v]",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "points": {
      "description": "Instead of pixels: two design points",
      "items": {
        "description": "A design point, projected onto the image's plane",
        "items": {
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "name",
    "distance"
  ],
  "title": "calibrate_image_reference",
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

Image references

| Command | Fields | Result |
|---|---|---|
| `calibrate_image_reference` | `name`, `pixels` (two `[u, v]`) or `points` (two design points, projected onto the image's plane), `distance` (mm, greater than zero) | `scale`, the new size of a pixel; undo step `Calibrate Image1`. Refused: two points that are the same pixel |

## Image references

```json
{"cmd": "insert_image_reference", "path": "plan.png", "plane": "xy", "at": [0, 0, 0]}
{"cmd": "calibrate_image_reference", "name": "Image1", "pixels": [[112, 640], [1530, 640]], "distance": 450}
{"cmd": "edit_image_reference", "name": "Image1", "opacity": 0.35, "through": true}
```

The design file keeps them as `"image_references"`, each with its
settings (`visible` left out when shown, `center`, `angle` and `flip`
when not zero) and `image`: `{format, width, height, data}` (`data`
base64); a file whose bytes are not the image its fields say, or with a
name twice, is refused. They are left out when there are none.
