{
  "referenceBackend": "solidcraft",
  "referenceCategory": "canvas",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "canvas.straighten",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/canvas.straighten.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/canvas.straighten.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/canvas.straighten.json)

## Input JSON Schema

Turn a canvas so that a line drawn on its image, from \`a\` to \`b\`, gets the direction \`angle\`: 0 makes it horizontal, 90 vertical. The image turns about \`a\`, the shorter way (a line has no arrow, so the turn is at most 90 degrees either way and the image stays the right way up). Its size does not change. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` Point2 `](#input-json-schema-type-point2) | Yes | A point on the canvas's plane, in mm, \[x, y\], on the line: the one the image turns about. |  |
| ` b ` | [` Point2 `](#input-json-schema-type-point2) | Yes | Another point on the line, in mm, \[x, y\], not the same as \`a\`. |  |
| ` canvas ` | [` CanvasRef `](#input-json-schema-type-canvasref) | Yes | The canvas, by id or name. |  |
| ` angle ` | [` StraightenAngle `](#input-json-schema-type-straightenangle) \| ` null ` | No | The direction the line should have on the plane, in degrees from the plane's x axis, counter-clockwise: 0 horizontal, 90 vertical. Default: 0. |  |


### Structure: ` angle `

- ` anyOf 1 ` — [` StraightenAngle `](#input-json-schema-type-straightenangle)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CanvasRef

` number \| string `

A canvas's id (a number) or its name.


#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type StraightenAngle

` number `

A direction in degrees from the plane's x axis, counter-clockwise: 0 horizontal, 90 vertical (below 1 000 000 000 in size). exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "CanvasRef": {
      "description": "A canvas's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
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
    },
    "StraightenAngle": {
      "description": "A direction in degrees from the plane's x axis, counter-clockwise: 0 horizontal, 90 vertical (below 1 000 000 000 in size).",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Turn a canvas so that a line drawn on its image, from `a` to `b`, gets the direction `angle`:\n0 makes it horizontal, 90 vertical. The image turns about `a`, the shorter way (a line has no\narrow, so the turn is at most 90 degrees either way and the image stays the right way up). Its\nsize does not change. One undo step.",
  "properties": {
    "a": {
      "$ref": "#/$defs/Point2",
      "description": "A point on the canvas's plane, in mm, [x, y], on the line: the one the image turns about."
    },
    "angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/StraightenAngle"
        },
        {
          "type": "null"
        }
      ],
      "description": "The direction the line should have on the plane, in degrees from the plane's x axis,\ncounter-clockwise: 0 horizontal, 90 vertical. Default: 0."
    },
    "b": {
      "$ref": "#/$defs/Point2",
      "description": "Another point on the line, in mm, [x, y], not the same as `a`."
    },
    "canvas": {
      "$ref": "#/$defs/CanvasRef",
      "description": "The canvas, by id or name."
    }
  },
  "required": [
    "canvas",
    "a",
    "b"
  ],
  "title": "CanvasStraightenParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`canvas.straighten\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number ` | Yes | Its rotation on the plane now, in degrees: above -180, at most 180. | format: ` "double" ` |
| ` canvas ` | ` integer ` | Yes | The canvas's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` turned ` | ` number ` | Yes | How far it turned, in degrees, counter-clockwise; above -90, at most 90. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `canvas.straighten` returns.",
  "properties": {
    "angle": {
      "description": "Its rotation on the plane now, in degrees: above -180, at most 180.",
      "format": "double",
      "type": "number"
    },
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
    },
    "turned": {
      "description": "How far it turned, in degrees, counter-clockwise; above -90, at most 90.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "canvas",
    "angle",
    "turned"
  ],
  "title": "CanvasStraightened",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
canvas: id or name; a, b: two points on the canvas plane [x,y] along a line of the image; angle?: deg, the direction that line should have (0 horizontal, the default; 90 vertical): turns the image about a, the shorter way
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "canvas",
  "id": "canvas.straighten",
  "label": "Straighten Canvas",
  "panel": "",
  "params": "canvas: id or name; a, b: two points on the canvas plane [x,y] along a line of the image; angle?: deg, the direction that line should have (0 horizontal, the default; 90 vertical): turns the image about a, the shorter way",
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
| [0.61.0](../../0.61.0/commands/canvas.straighten.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/canvas.straighten.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/canvas.straighten.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/canvas.straighten.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/canvas.straighten.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/canvas.straighten.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/canvas.straighten.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/canvas.straighten.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/canvas.straighten.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/canvas.straighten.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/canvas.straighten.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
