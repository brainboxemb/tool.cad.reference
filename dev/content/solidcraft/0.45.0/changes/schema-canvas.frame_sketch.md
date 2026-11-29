{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "canvas.frame_sketch — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-canvas.frame_sketch.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/canvas.frame_sketch.md)

## Native metadata

```json
{
  "input": {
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
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
