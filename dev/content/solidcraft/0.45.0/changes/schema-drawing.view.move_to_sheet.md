{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.view.move_to_sheet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.view.move_to_sheet.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.view.move_to_sheet.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingViewId": {
        "description": "A view's id: 13 characters of lowercase Crockford base32.",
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
    "description": "What `drawing.view.move_to_sheet` takes.",
    "properties": {
      "break_alignment": {
        "default": false,
        "description": "A view lined up with its parent moves only when this is true, and is then placed apart.",
        "type": "boolean"
      },
      "position_mm": {
        "$ref": "#/$defs/Point2",
        "description": "Where its centre goes, in paper millimetres from the sheet's lower-left corner."
      },
      "sheet": {
        "description": "The sheet, by id or name.",
        "type": "string"
      },
      "view": {
        "$ref": "#/$defs/DrawingViewId"
      }
    },
    "required": [
      "view",
      "sheet"
    ],
    "title": "MoveParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BoxResult": {
        "description": "A box on the sheet, in paper millimetres.",
        "properties": {
          "max": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "min": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "min",
          "max"
        ],
        "type": "object"
      },
      "OutsideResult": {
        "description": "A view whose boundary leaves its sheet's drawing space, and where it sits.",
        "properties": {
          "boundary_mm": {
            "$ref": "#/$defs/BoxResult"
          },
          "unmeasured": {
            "description": "With nothing to measure, why its boundary is the placeholder's, as `extents.provenance`\nnames it in `drawing.view.inspect`.",
            "type": [
              "string",
              "null"
            ]
          },
          "view": {
            "type": "string"
          }
        },
        "required": [
          "view",
          "boundary_mm"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.view.move_to_sheet` and `drawing.view.copy_to_sheet` return.",
    "properties": {
      "outside": {
        "description": "Those of them whose boundary leaves the sheet's drawing space; none is moved back in.",
        "items": {
          "$ref": "#/$defs/OutsideResult"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sheet": {
        "type": "string"
      },
      "view": {
        "description": "The view moved, or its copy.",
        "type": "string"
      },
      "views": {
        "description": "Every view moved or made: the view's first, then the views lined up with it.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "view",
      "sheet",
      "views"
    ],
    "title": "ToSheetResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
