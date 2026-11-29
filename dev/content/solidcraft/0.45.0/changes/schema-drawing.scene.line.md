{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.scene.line — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.scene.line.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.scene.line.md)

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
    "description": "The line under a point of one sheet of the open drawing. Read-only.",
    "properties": {
      "band_mm": {
        "default": 1.0,
        "description": "How far from a line the point may be and still name it, in paper millimetres: 0 or more (1\nwhen not given).",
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
    "title": "SheetLineParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "LineHitResult": {
        "description": "The line a point names: its view, what drew it in `drawing.view.snapshot`'s words, and how far\nthe point is from it.",
        "properties": {
          "body": {
            "description": "Its body's name in its definition.",
            "type": "string"
          },
          "distance_mm": {
            "format": "double",
            "type": "number"
          },
          "occurrence": {
            "description": "The occurrences that place its body, from the design's root.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "reference": {
            "description": "Whether the body is a reference part.",
            "type": "boolean"
          },
          "source": {
            "$ref": "#/$defs/LineSourceResult"
          },
          "view": {
            "type": "string"
          }
        },
        "required": [
          "view",
          "occurrence",
          "body",
          "reference",
          "source",
          "distance_mm"
        ],
        "type": "object"
      },
      "LineSourceResult": {
        "description": "What drew a line: an edge of the body (as `model.edges` numbers them), or a silhouette across\none of its faces.",
        "oneOf": [
          {
            "properties": {
              "edge": {
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              },
              "kind": {
                "const": "edge",
                "type": "string"
              },
              "tangent": {
                "type": "boolean"
              }
            },
            "required": [
              "kind",
              "edge",
              "tangent"
            ],
            "type": "object"
          },
          {
            "properties": {
              "face": {
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              },
              "kind": {
                "const": "silhouette",
                "type": "string"
              }
            },
            "required": [
              "kind",
              "face"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.scene.line` returns: the line, or null when the point names none.",
    "properties": {
      "line": {
        "anyOf": [
          {
            "$ref": "#/$defs/LineHitResult"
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
      "line"
    ],
    "title": "SheetLineResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
