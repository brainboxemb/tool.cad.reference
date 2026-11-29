{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.view.flat — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.view.flat.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.view.flat.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingScale": {
        "description": "The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1. When not given, the largest ISO 5455 scale at which the view fits the sheet's drawing area.",
        "pattern": "^[0-9]+(\\.[0-9]+)?:[0-9]+(\\.[0-9]+)?$",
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
      },
      "QuarterTurn": {
        "description": "How far it is turned on the sheet, counter-clockwise, in degrees: 0 (when not given), 90, 180 or 270.",
        "enum": [
          0,
          90,
          180,
          270
        ],
        "type": "integer"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.view.flat` takes: the sheet, the sheet-metal body whose flat pattern it draws, its\nscale, where its centre goes and how far it is turned.",
    "properties": {
      "body": {
        "description": "The sheet-metal body, by name (the last one made when not given).",
        "type": "string"
      },
      "position_mm": {
        "$ref": "#/$defs/Point2",
        "description": "Where its centre goes, in paper millimetres from the sheet's lower-left corner (the sheet's\ncentre when not given)."
      },
      "scale": {
        "$ref": "#/$defs/DrawingScale",
        "description": "Its scale (when not given, the largest preset at which it lies inside the sheet's drawing\nspace); saved either way."
      },
      "sheet": {
        "description": "The sheet, by id or name.",
        "type": "string"
      },
      "turn": {
        "$ref": "#/$defs/QuarterTurn"
      }
    },
    "required": [
      "sheet"
    ],
    "title": "FlatParams",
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
      "ScaleResult": {
        "description": "The scale the view was drawn at.",
        "properties": {
          "factor": {
            "format": "double",
            "type": "number"
          },
          "fitted": {
            "description": "Whether the scale was worked out to fit the sheet rather than given.",
            "type": "boolean"
          },
          "text": {
            "type": "string"
          }
        },
        "required": [
          "text",
          "factor",
          "fitted"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.view.base`, `drawing.view.projected`, `drawing.view.auxiliary`, `drawing.view.flat` and\n`drawing.view.section` return.",
    "properties": {
      "boundary_mm": {
        "$ref": "#/$defs/BoxResult"
      },
      "letter": {
        "description": "The letter it was given, placed apart from its projection place.",
        "type": [
          "string",
          "null"
        ]
      },
      "outside": {
        "description": "It, when its boundary leaves the sheet's drawing space; it isn't moved back in.",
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
      "scale": {
        "$ref": "#/$defs/ScaleResult",
        "description": "The scale it draws at: given or fitted for a base or flat pattern view, its parent's for a\nprojected one."
      },
      "sheet": {
        "type": "string"
      },
      "view": {
        "description": "The new view.",
        "type": "string"
      }
    },
    "required": [
      "view",
      "sheet",
      "scale",
      "boundary_mm"
    ],
    "title": "CreateResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
