{
  "referenceBackend": "solidcraft",
  "referenceCategory": "canvas",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "canvas.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/canvas.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/canvas.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/canvas.edit.json)

## Input JSON Schema

Change a canvas or decal: its place, size, angle, opacity, mirroring, visibility or name. Keys left out stay as they are. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` canvas ` | [` CanvasRef `](#input-json-schema-type-canvasref) | Yes | The canvas, by id or name. |  |
| ` anchor ` | [` CanvasAnchorParam `](#input-json-schema-type-canvasanchorparam) \| ` null ` | No | The sketch points the image's corners follow, or \`null\` to let its own centre, width and angle place it again. An anchored canvas refuses a new centre, width or angle, Calibrate and Straighten. |  |
| ` angle ` | ` number \| null ` | No | Its new rotation on the plane, in degrees (a number of 1e9 or more is ignored). | default: ` null `; format: ` "double" ` |
| ` center ` | [` Point2 `](#input-json-schema-type-point2) \| ` null ` | No | The image's new centre on its plane, in mm. |  |
| ` flip ` | ` boolean \| null ` | No | Mirror it left to right, or not. | default: ` null ` |
| ` height ` | [` CanvasWidth `](#input-json-schema-type-canvaswidth) \| ` null ` | No | Its new explicit height, in mm (above 0, below 1e7), for non-uniform stretching; or \`null\` to clear it so the height follows the image's aspect again. |  |
| ` locked ` | ` boolean \| null ` | No | Lock it or unlock it. A locked canvas refuses a new centre, width, angle or flip, Calibrate and Delete until it is unlocked; its opacity, visibility and name can still change. | default: ` null ` |
| ` name ` | ` string \| null ` | No | Its new name; blank text keeps the name. | default: ` null ` |
| ` opacity ` | ` number \| null ` | No | Its new opacity, 0 (clear) to 1 (opaque); a value outside is clamped (a number of 1e9 or more is ignored, as if left out). | default: ` null `; format: ` "double" ` |
| ` visible ` | ` boolean \| null ` | No | Show it or hide it. | default: ` null ` |
| ` width ` | [` CanvasWidth `](#input-json-schema-type-canvaswidth) \| ` null ` | No | Its new width, in mm (above 0, below 1e7); its height follows the image unless \`height\` is set. |  |


### Structure: ` anchor `

- ` anyOf 1 ` — [` CanvasAnchorParam `](#input-json-schema-type-canvasanchorparam)
- ` anyOf 2 ` — ` null `

### Structure: ` center `

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` null `

### Structure: ` height `

- ` anyOf 1 ` — [` CanvasWidth `](#input-json-schema-type-canvaswidth)
- ` anyOf 2 ` — ` null `

### Structure: ` width `

- ` anyOf 1 ` — [` CanvasWidth `](#input-json-schema-type-canvaswidth)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CanvasAnchorParam

` object `

The sketch points a canvas's corners follow, as \`canvas.edit\` reads them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bottom_left ` | ` string ` | Yes | The point at the image's bottom-left corner (its id in that sketch, at most 256 bytes). |  |
| ` bottom_right ` | ` string ` | Yes | The point at the image's bottom-right corner. |  |
| ` sketch ` | ` integer ` | Yes | The sketch's feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` top_left ` | ` string \| null ` | No | The point at the image's top-left corner. Left out, the image's height follows its shape. | default: ` null ` |


#### Input JSON Schema type CanvasRef

` number \| string `

A canvas's id (a number) or its name.


#### Input JSON Schema type CanvasWidth

` number `

A width in mm: more than 0.000001 and below 10 000 000. exclusiveMinimum: ` 1e-06 `; exclusiveMaximum: ` 10000000.0 `


#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "CanvasAnchorParam": {
      "additionalProperties": false,
      "description": "The sketch points a canvas's corners follow, as `canvas.edit` reads them.",
      "properties": {
        "bottom_left": {
          "description": "The point at the image's bottom-left corner (its id in that sketch, at most 256 bytes).",
          "type": "string"
        },
        "bottom_right": {
          "description": "The point at the image's bottom-right corner.",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch's feature id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "top_left": {
          "default": null,
          "description": "The point at the image's top-left corner. Left out, the image's height follows its shape.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "sketch",
        "bottom_left",
        "bottom_right"
      ],
      "type": "object"
    },
    "CanvasRef": {
      "description": "A canvas's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "CanvasWidth": {
      "description": "A width in mm: more than 0.000001 and below 10 000 000.",
      "exclusiveMaximum": 10000000.0,
      "exclusiveMinimum": 1e-06,
      "type": "number"
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a canvas or decal: its place, size, angle, opacity, mirroring, visibility or name. Keys\nleft out stay as they are. One undo step.",
  "properties": {
    "anchor": {
      "anyOf": [
        {
          "$ref": "#/$defs/CanvasAnchorParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch points the image's corners follow, or `null` to let its own centre, width and\nangle place it again. An anchored canvas refuses a new centre, width or angle, Calibrate\nand Straighten."
    },
    "angle": {
      "default": null,
      "description": "Its new rotation on the plane, in degrees (a number of 1e9 or more is ignored).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "canvas": {
      "$ref": "#/$defs/CanvasRef",
      "description": "The canvas, by id or name."
    },
    "center": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "type": "null"
        }
      ],
      "description": "The image's new centre on its plane, in mm."
    },
    "flip": {
      "default": null,
      "description": "Mirror it left to right, or not.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "height": {
      "anyOf": [
        {
          "$ref": "#/$defs/CanvasWidth"
        },
        {
          "type": "null"
        }
      ],
      "description": "Its new explicit height, in mm (above 0, below 1e7), for non-uniform stretching; or `null`\nto clear it so the height follows the image's aspect again."
    },
    "locked": {
      "default": null,
      "description": "Lock it or unlock it. A locked canvas refuses a new centre, width, angle or flip, Calibrate\nand Delete until it is unlocked; its opacity, visibility and name can still change.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "Its new name; blank text keeps the name.",
      "type": [
        "string",
        "null"
      ]
    },
    "opacity": {
      "default": null,
      "description": "Its new opacity, 0 (clear) to 1 (opaque); a value outside is clamped (a number of 1e9 or more is ignored, as if left out).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "visible": {
      "default": null,
      "description": "Show it or hide it.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "width": {
      "anyOf": [
        {
          "$ref": "#/$defs/CanvasWidth"
        },
        {
          "type": "null"
        }
      ],
      "description": "Its new width, in mm (above 0, below 1e7); its height follows the image unless `height` is set."
    }
  },
  "required": [
    "canvas"
  ],
  "title": "CanvasEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`canvas.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` canvas ` | ` integer ` | Yes | The canvas's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `canvas.edit` returns.",
  "properties": {
    "canvas": {
      "description": "The canvas's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "canvas"
  ],
  "title": "CanvasEdited",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
canvas: id or name; center?, width?, height?: mm | null (null resets to the image's aspect), angle?: deg, opacity?, flip?, visible?, name?, locked? (a locked canvas refuses center, width, height, angle, flip, Calibrate and Delete); anchor?: {sketch: id, bottom_left, bottom_right: point ids, top_left?: point id} | null (the sketch points the image's corners follow; without top_left the height follows the image; an anchored canvas refuses center, width, height, angle, Calibrate and Straighten)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "canvas",
  "id": "canvas.edit",
  "label": "Edit Canvas",
  "panel": "INSERT",
  "params": "canvas: id or name; center?, width?, height?: mm | null (null resets to the image's aspect), angle?: deg, opacity?, flip?, visible?, name?, locked? (a locked canvas refuses center, width, height, angle, flip, Calibrate and Delete); anchor?: {sketch: id, bottom_left, bottom_right: point ids, top_left?: point id} | null (the sketch points the image's corners follow; without top_left the height follows the image; an anchored canvas refuses center, width, height, angle, Calibrate and Straighten)",
  "ribbon": [
    {
      "group": "Images",
      "in_menu": false,
      "label": "Edit Canvas",
      "tab": "Insert"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
