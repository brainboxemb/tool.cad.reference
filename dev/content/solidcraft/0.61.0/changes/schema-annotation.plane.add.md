{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.plane.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-annotation.plane.add.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.plane.add.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingDimensionFace": {
        "anyOf": [
          {
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "type": "object"
          }
        ],
        "description": "A face: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's faces as the model lists them), with path? as an edge's."
      },
      "PlaneOnParam": {
        "description": "What an annotation plane lies on: `{plane: \"XY\"}` (an origin plane, XY, XZ or YZ, or a\nconstruction plane by name), `{view: \"front\"}` (a fixed plane square to a standard view:\nfront, back, top, bottom, right or left, through the origin), or `{face}` (a planar face by\npersistent name, which the plane follows), each moved `offset_mm` along its normal.",
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "plane": {
                "type": "string"
              }
            },
            "required": [
              "plane"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "view": {
                "type": "string"
              }
            },
            "required": [
              "view"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "face": {
                "$ref": "#/$defs/DrawingDimensionFace"
              }
            },
            "required": [
              "face"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `annotation.plane.add` takes.",
    "properties": {
      "component": {
        "default": 0,
        "description": "The component it belongs to (default 0, the design's root).",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "name": {
        "default": null,
        "description": "Its name (default: what it lies on, such as \"Front\" or \"XY\").",
        "type": [
          "string",
          "null"
        ]
      },
      "offset_mm": {
        "default": 0.0,
        "description": "How far along its normal from what it lies on, in mm (default 0).",
        "format": "double",
        "type": "number"
      },
      "on": {
        "$ref": "#/$defs/PlaneOnParam"
      }
    },
    "required": [
      "on"
    ],
    "title": "PlaneAddParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "One annotation plane, as the list and the add command give it.",
    "properties": {
      "component": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "datums": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "dimensions": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "frames": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "hidden": {
        "type": "boolean"
      },
      "name": {
        "type": "string"
      },
      "on": {
        "description": "What it lies on, as saved."
      },
      "plane": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "status": {
        "description": "`ok` or `lost` (its face or named plane is gone; it stays where it was last found).",
        "type": "string"
      },
      "why": {
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "plane",
      "component",
      "name",
      "on",
      "status",
      "frames",
      "datums",
      "dimensions",
      "hidden"
    ],
    "title": "PlaneResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
