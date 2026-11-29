{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.view.section — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.view.section.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.view.section.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "ArrowSide": {
        "description": "The side of the line, walked from its first point, its arrows point to: the side kept and seen.",
        "enum": [
          "left",
          "right"
        ],
        "type": "string"
      },
      "CuttingLineParam": {
        "additionalProperties": false,
        "description": "A section view's cutting line, as the drawing saves it.",
        "properties": {
          "arrows": {
            "$ref": "#/$defs/ArrowSide"
          },
          "kind": {
            "$ref": "#/$defs/SectionKind"
          },
          "points": {
            "description": "2 to 32 points on the parent view's plane, in model millimetres from its origin: full 2, half\nand aligned 3, offset an even number from 4.",
            "items": {
              "$ref": "#/$defs/Point2"
            },
            "maxItems": 32,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "kind",
          "points",
          "arrows"
        ],
        "type": "object"
      },
      "DrawingViewId": {
        "description": "A view's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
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
      "SectionKind": {
        "description": "full: one straight cut; half: to the middle, then a square turn away from the arrows; offset: legs the first one's way joined by square steps; aligned: two arms about the middle point.",
        "enum": [
          "full",
          "half",
          "offset",
          "aligned"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.view.section` takes: its parent, the cutting line drawn across the parent, and\nwhere it sits.",
    "properties": {
      "line": {
        "$ref": "#/$defs/CuttingLineParam"
      },
      "parent": {
        "$ref": "#/$defs/DrawingViewId"
      },
      "place": {
        "$ref": "#/$defs/PlaceParam",
        "description": "Where it sits: a point (when not given, where the projected view looking its way would sit,\nlined up with its parent, a gap past the parent's boundary)."
      }
    },
    "required": [
      "parent",
      "line"
    ],
    "title": "SectionParams",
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
