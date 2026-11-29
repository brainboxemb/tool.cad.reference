{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.spline.control_polygon — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.spline.control_polygon.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.spline.control_polygon.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "SketchRef": {
        "description": "A sketch's feature id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Expose an editable control point spline’s polygon as construction segments.",
    "properties": {
      "curve": {
        "description": "The spline's curve id.",
        "type": "string"
      },
      "sketch": {
        "$ref": "#/$defs/SketchRef",
        "description": "The sketch (default: the one being edited)."
      }
    },
    "required": [
      "curve"
    ],
    "title": "SplineControlPolygonParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What the creation commands return: what they made and the sketch's solve.",
    "properties": {
      "constraints": {
        "description": "The ids of the constraints made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "created": {
        "description": "What it added: `{points, curves, constraints, dimensions}`."
      },
      "curves": {
        "description": "The ids of the curves made.",
        "items": {
          "type": "string"
        },
        "type": "array"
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
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "curves",
      "constraints",
      "sketch"
    ],
    "title": "DrawResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
