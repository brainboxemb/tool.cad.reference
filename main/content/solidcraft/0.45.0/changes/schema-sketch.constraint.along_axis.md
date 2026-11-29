{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.constraint.along_axis — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.constraint.along_axis.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.constraint.along_axis.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "AxisName": {
        "description": "x, y or z, in any case.",
        "pattern": "^[XxYyZz]$",
        "type": "string"
      },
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
    "description": "Make drawn 3D lines parallel to an axis.",
    "properties": {
      "axis": {
        "$ref": "#/$defs/AxisName",
        "description": "The axis of the sketch's 3D space (its component's, for a sketch in a component)."
      },
      "line": {
        "default": null,
        "description": "A drawn 3D line's id.",
        "type": [
          "string",
          "null"
        ]
      },
      "lines": {
        "default": null,
        "description": "Several drawn 3D lines' ids, each made parallel to the axis.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "sketch": {
        "$ref": "#/$defs/SketchRef",
        "description": "The sketch (default: the one being edited)."
      }
    },
    "required": [
      "axis"
    ],
    "title": "AlongAxisParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.constraint.along_axis` returns.",
    "properties": {
      "constraints": {
        "description": "The constraint ids, one per line (an existing one when the line already had it).",
        "items": {
          "type": "string"
        },
        "type": "array"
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
      "constraints",
      "sketch"
    ],
    "title": "AlongAxisResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
