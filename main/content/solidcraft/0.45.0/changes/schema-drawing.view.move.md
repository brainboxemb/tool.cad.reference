{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.view.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.view.move.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.view.move.md)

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
    "description": "What `drawing.view.move` takes.",
    "properties": {
      "break_alignment": {
        "default": false,
        "description": "A view lined up with its parent stays on its line unless this is true, and is then placed apart.",
        "type": "boolean"
      },
      "to_mm": {
        "$ref": "#/$defs/Point2",
        "description": "Where its centre is dragged to, in paper millimetres from the sheet's lower-left corner."
      },
      "view": {
        "$ref": "#/$defs/DrawingViewId"
      }
    },
    "required": [
      "view",
      "to_mm"
    ],
    "title": "ViewMoveParams",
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
      },
      "PlaceParam": {
        "description": "Where a saved view's centre sits on its sheet, in paper millimetres.",
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "At this point of the sheet, from its lower-left corner.",
            "properties": {
              "at": {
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
              "at"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "Lined up with its parent, this far along the free axis (a projected view only).",
            "properties": {
              "aligned": {
                "format": "double",
                "type": "number"
              }
            },
            "required": [
              "aligned"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.view.move` returns.",
    "properties": {
      "centre_mm": {
        "description": "Where its centre sits now.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "followers": {
        "description": "The views lined up with it that went with it.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "outside": {
        "description": "Those of them, and it, now outside the sheet's drawing space.",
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
      "place": {
        "$ref": "#/$defs/PlaceParam",
        "description": "Its place now."
      },
      "view": {
        "type": "string"
      }
    },
    "required": [
      "view",
      "place",
      "centre_mm",
      "followers",
      "outside"
    ],
    "title": "ViewMoveResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
