{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.scene.hit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.scene.hit.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.scene.hit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
    "description": "What is under a point of one sheet of the open drawing. Read-only.",
    "properties": {
      "band_mm": {
        "default": 0.0,
        "description": "How near a box's edge counts as on it, in paper millimetres: 0 or more (0 when not given).",
        "format": "double",
        "type": "number"
      },
      "point_mm": {
        "$ref": "#/$defs/Point2",
        "description": "The point, in paper millimetres from the sheet's lower-left corner."
      },
      "sheet": {
        "description": "The sheet, by id or name.",
        "type": "string"
      }
    },
    "required": [
      "sheet",
      "point_mm"
    ],
    "title": "SheetHitParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "HitResult": {
        "description": "The object a point hit, with its kind as `drawing.scene`'s objects give it, and whether the point\nis on its box's edge.",
        "properties": {
          "kind": {
            "type": "string"
          },
          "object": {
            "type": "string"
          },
          "on_edge": {
            "type": "boolean"
          }
        },
        "required": [
          "object",
          "kind",
          "on_edge"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.scene.hit` returns: the object, or null when the point hits nothing.",
    "properties": {
      "hit": {
        "anyOf": [
          {
            "$ref": "#/$defs/HitResult"
          },
          {
            "type": "null"
          }
        ]
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "hit"
    ],
    "title": "SheetHitResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
