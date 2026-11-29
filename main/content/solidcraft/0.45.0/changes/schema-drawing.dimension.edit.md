{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.dimension.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.dimension.edit.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DimensionSet": {
        "additionalProperties": false,
        "description": "What `drawing.dimension.edit` changes, each only when given. What a dimension measures isn't\none of them: to measure something else, add a new one.",
        "properties": {
          "decimals": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "diameter": {
            "description": "A radial dimension's: its diameter, or its radius.",
            "type": "boolean"
          },
          "direction": {
            "description": "A linear, length or chain dimension's."
          },
          "line_through_mm": {
            "$ref": "#/$defs/Point2",
            "description": "A drag: a point the dimension line passes through, as `text_to_mm`. It sets `offset_mm`, or a\nradial one's `text`, which turns with its leader."
          },
          "offset_mm": {
            "format": "double",
            "type": "number"
          },
          "other_side": {
            "description": "An angle's: π minus the smaller angle.",
            "type": "boolean"
          },
          "override_text": {
            "description": "Text shown instead of the number, or `null` to show the number again.",
            "type": [
              "string",
              "null"
            ]
          },
          "reading": {
            "type": "string"
          },
          "text": true,
          "text_to_mm": {
            "$ref": "#/$defs/Point2",
            "description": "A drag: where the text's centre goes, in paper mm from the sheet's lower-left corner. It sets\n`offset_mm` and `text`."
          }
        },
        "type": "object"
      },
      "DrawingDimensionId": {
        "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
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
    "description": "What `drawing.dimension.edit` takes: the dimension, and what to change.",
    "properties": {
      "dimension": {
        "$ref": "#/$defs/DrawingDimensionId"
      },
      "set": {
        "$ref": "#/$defs/DimensionSet"
      }
    },
    "required": [
      "dimension",
      "set"
    ],
    "title": "EditParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.dimension.edit` returns.",
    "properties": {
      "changed": {
        "description": "The fields the edit changed.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "dimension": {
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "dimension",
      "changed"
    ],
    "title": "EditResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
