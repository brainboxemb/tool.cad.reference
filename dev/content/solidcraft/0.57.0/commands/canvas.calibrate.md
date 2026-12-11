{
  "referenceBackend": "solidcraft",
  "referenceCategory": "canvas",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "canvas.calibrate",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/canvas.calibrate.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/canvas.calibrate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/canvas.calibrate.json)

## Input JSON Schema

Scale a canvas so that two points on it are a known distance apart: the image is scaled about the first point. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` Point2 `](#input-json-schema-type-point2) | Yes | A point on the canvas's plane, in mm, \[x, y\]: the one the image is scaled about. |  |
| ` b ` | [` Point2 `](#input-json-schema-type-point2) | Yes | Another point on the plane, in mm, \[x, y\], not the same as \`a\`. |  |
| ` canvas ` | [` CanvasRef `](#input-json-schema-type-canvasref) | Yes | The canvas, by id or name. |  |
| ` distance ` | [` Distance `](#input-json-schema-type-distance) | Yes | What the distance from \`a\` to \`b\` really is, in mm (above 0). |  |


### Referenced types

#### Input JSON Schema type CanvasRef

` number \| string `

A canvas's id (a number) or its name.


#### Input JSON Schema type Distance

` number `

A distance in mm: above 0 (more than 0.000000001) and below 1 000 000 000. exclusiveMinimum: ` 1e-09 `; exclusiveMaximum: ` 1000000000.0 `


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
    "CanvasRef": {
      "description": "A canvas's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "Distance": {
      "description": "A distance in mm: above 0 (more than 0.000000001) and below 1 000 000 000.",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": 1e-09,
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
  "description": "Scale a canvas so that two points on it are a known distance apart: the image is scaled about\nthe first point. One undo step.",
  "properties": {
    "a": {
      "$ref": "#/$defs/Point2",
      "description": "A point on the canvas's plane, in mm, [x, y]: the one the image is scaled about."
    },
    "b": {
      "$ref": "#/$defs/Point2",
      "description": "Another point on the plane, in mm, [x, y], not the same as `a`."
    },
    "canvas": {
      "$ref": "#/$defs/CanvasRef",
      "description": "The canvas, by id or name."
    },
    "distance": {
      "$ref": "#/$defs/Distance",
      "description": "What the distance from `a` to `b` really is, in mm (above 0)."
    }
  },
  "required": [
    "canvas",
    "a",
    "b",
    "distance"
  ],
  "title": "CanvasCalibrateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`canvas.calibrate\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` canvas ` | ` integer ` | Yes | The canvas's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` width ` | ` number ` | Yes | Its width now, in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `canvas.calibrate` returns.",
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
    },
    "width": {
      "description": "Its width now, in mm.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "canvas",
    "width"
  ],
  "title": "CanvasCalibrated",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
canvas: id or name; a, b: two points on the canvas plane [x,y]; distance: their true distance (mm): scales the image about a
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "canvas.calibrate",
  "label": "Calibrate Canvas",
  "panel": "",
  "params": "canvas: id or name; a, b: two points on the canvas plane [x,y]; distance: their true distance (mm): scales the image about a",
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
| [0.61.0](../../0.61.0/commands/canvas.calibrate.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/canvas.calibrate.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/canvas.calibrate.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/canvas.calibrate.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/canvas.calibrate.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/canvas.calibrate.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/canvas.calibrate.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/canvas.calibrate.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/canvas.calibrate.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/canvas.calibrate.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/canvas.calibrate.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
