{
  "referenceBackend": "solidcraft",
  "referenceCategory": "canvas",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "canvas.frame_sketch",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/canvas.frame_sketch.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/canvas.frame_sketch.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/canvas.frame_sketch.json)

## Input JSON Schema

Draw a construction rectangle exactly around a canvas or decal image and anchor the image's corners to it, so the sketch's dimensions and constraints place, turn and size the image. The rectangle goes into the sketch being edited, which the image must lie on (it can then be tied to that sketch's own geometry), or, with no sketch being edited, into a new sketch on the image's plane. The canvas must belong to the active component and follow no sketch yet. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` canvas ` | [` CanvasRef `](#input-json-schema-type-canvasref) | Yes | The canvas, by id or name. |  |
| ` name ` | ` string \| null ` | No | The new sketch's name, when no sketch is being edited. Default: \`\<the canvas's name\> frame\`. | default: ` null ` |


### Referenced types

#### Input JSON Schema type CanvasRef

` number \| string `

A canvas's id (a number) or its name.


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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Draw a construction rectangle exactly around a canvas or decal image and anchor the image's\ncorners to it, so the sketch's dimensions and constraints place, turn and size the image. The\nrectangle goes into the sketch being edited, which the image must lie on (it can then be tied\nto that sketch's own geometry), or, with no sketch being edited, into a new sketch on the\nimage's plane. The canvas must belong to the active component and follow no sketch yet. One\nundo step.",
  "properties": {
    "canvas": {
      "$ref": "#/$defs/CanvasRef",
      "description": "The canvas, by id or name."
    },
    "name": {
      "default": null,
      "description": "The new sketch's name, when no sketch is being edited. Default: `<the canvas's name>\nframe`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "canvas"
  ],
  "title": "CanvasFrameSketchParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`canvas.frame\_sketch\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bottom_left ` | ` string ` | Yes | The ids of the rectangle's points at the image's bottom-left, bottom-right and top-left corners. |  |
| ` bottom_right ` | ` string ` | Yes |  |  |
| ` canvas ` | ` integer ` | Yes | The canvas, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` sketch ` | ` integer ` | Yes | The sketch holding the rectangle, by feature id: the one being edited, or the new one. | minimum: ` 0 `; format: ` "uint64" ` |
| ` top_left ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `canvas.frame_sketch` returns.",
  "properties": {
    "bottom_left": {
      "description": "The ids of the rectangle's points at the image's bottom-left, bottom-right and top-left\ncorners.",
      "type": "string"
    },
    "bottom_right": {
      "type": "string"
    },
    "canvas": {
      "description": "The canvas, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "Its name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch holding the rectangle, by feature id: the one being edited, or the new one.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "top_left": {
      "type": "string"
    }
  },
  "required": [
    "canvas",
    "sketch",
    "name",
    "bottom_left",
    "bottom_right",
    "top_left"
  ],
  "title": "CanvasFramed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
canvas: id or name; name?: the new sketch's name. Draws a construction rectangle exactly around the image, in the sketch being edited (the image must lie on its plane) or else in a new sketch on the canvas's plane, and anchors the image's corners to it: dimension and constrain that rectangle to place and size the image → sketch, bottom_left, bottom_right, top_left (point ids)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "canvas",
  "id": "canvas.frame_sketch",
  "label": "Frame Sketch",
  "panel": "",
  "params": "canvas: id or name; name?: the new sketch's name. Draws a construction rectangle exactly around the image, in the sketch being edited (the image must lie on its plane) or else in a new sketch on the canvas's plane, and anchors the image's corners to it: dimension and constrain that rectangle to place and size the image → sketch, bottom_left, bottom_right, top_left (point ids)",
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
| [0.61.0](../../0.61.0/commands/canvas.frame_sketch.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/canvas.frame_sketch.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/canvas.frame_sketch.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/canvas.frame_sketch.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/canvas.frame_sketch.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/canvas.frame_sketch.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/canvas.frame_sketch.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/canvas.frame_sketch.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/canvas.frame_sketch.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
