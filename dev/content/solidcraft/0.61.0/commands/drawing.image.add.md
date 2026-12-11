{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.image.add",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.image.add.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.image.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.image.add.json)

## Input JSON Schema

What \`drawing.image.add\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` file ` | ` string ` | Yes | The PNG or JPEG file to read. Its bytes are saved in the design and its path isn't. |  |
| ` rect_mm ` | ` array ` of (` number `) | Yes | Where it sits, \`\[x0, y0, x1, y1\]\` in millimetres from the sheet's lower-left corner. | minItems: ` 4 `; maxItems: ` 4 ` |
| ` sheet ` | ` string ` | Yes | The sheet it goes on, by id or name. |  |


### Structure: ` rect_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.image.add` takes.",
  "properties": {
    "file": {
      "description": "The PNG or JPEG file to read. Its bytes are saved in the design and its path isn't.",
      "type": "string"
    },
    "rect_mm": {
      "description": "Where it sits, `[x0, y0, x1, y1]` in millimetres from the sheet's lower-left corner.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": "array"
    },
    "sheet": {
      "description": "The sheet it goes on, by id or name.",
      "type": "string"
    }
  },
  "required": [
    "sheet",
    "file",
    "rect_mm"
  ],
  "title": "AddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.image.add\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` format ` | ` string ` | Yes | \`png\` or \`jpeg\`. |  |
| ` image ` | ` string ` | Yes | The placement's id. |  |
| ` pixels ` | ` array ` of (` integer `) | Yes | Its width and height in pixels as it shows, after the file's EXIF orientation. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` pixels `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint32" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.image.add` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "`png` or `jpeg`.",
      "type": "string"
    },
    "image": {
      "description": "The placement's id.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "pixels": {
      "description": "Its width and height in pixels as it shows, after the file's EXIF orientation.",
      "items": {
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "image",
    "format",
    "pixels"
  ],
  "title": "AddResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sheet: id or name; file: a PNG or JPEG, at most 4 MiB and 64 million pixels, read from the file's header before anything decodes it; rect_mm: [x0, y0, x1, y1] from the sheet's lower-left corner → {image, format, pixels}. Its bytes are saved in the design, once however many places it sits, and its path isn't. image is the placement's id. At most 9 MiB of image files a drawing. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.image.add",
  "label": "Add Image",
  "panel": "",
  "params": "sheet: id or name; file: a PNG or JPEG, at most 4 MiB and 64 million pixels, read from the file's header before anything decodes it; rect_mm: [x0, y0, x1, y1] from the sheet's lower-left corner → {image, format, pixels}. Its bytes are saved in the design, once however many places it sits, and its path isn't. image is the placement's id. At most 9 MiB of image files a drawing. One undo step; no model is evaluated.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/drawing.image.add.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.image.add.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.image.add.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.image.add.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.image.add.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.image.add.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.image.add.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.image.add.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.image.add.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
