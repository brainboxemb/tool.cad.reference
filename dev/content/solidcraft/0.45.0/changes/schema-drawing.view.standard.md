{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.view.standard — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.view.standard.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.view.standard.md)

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
      "DrawingView": {
        "anyOf": [
          {
            "enum": [
              "front",
              "back",
              "top",
              "bottom",
              "left",
              "right",
              "iso_front_right",
              "iso_front_left",
              "iso_back_right",
              "iso_back_left",
              "iso"
            ],
            "type": "string"
          },
          {
            "additionalProperties": false,
            "properties": {
              "direction": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "origin": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "up": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              }
            },
            "required": [
              "direction",
              "up"
            ],
            "type": "object"
          }
        ],
        "description": "Which way the view looks: a named view (front when not given; iso is iso_front_right), or {direction, up, origin?}: the line of sight, the way up the paper (not along the direction) and the point the view's plane passes through (the world origin when not given)."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.view.standard` takes: the sheet, and how its standard views are drawn and spaced.",
    "properties": {
      "gap_mm": {
        "description": "The paper gap between neighbouring views, 0 to 1000 mm (20 when not given).",
        "format": "double",
        "type": "number"
      },
      "iso": {
        "description": "Whether an isometric view goes in the fourth corner (true when not given).",
        "type": "boolean"
      },
      "scale": {
        "$ref": "#/$defs/DrawingScale",
        "description": "The scale they are all drawn at (when not given, the largest preset at which all of them lie\ninside the sheet's drawing space and off its title block); saved either way."
      },
      "sheet": {
        "description": "The sheet, by id or name.",
        "type": "string"
      },
      "view": {
        "$ref": "#/$defs/DrawingView",
        "description": "Which way the main view looks (front when not given); the other two are projected from it."
      }
    },
    "required": [
      "sheet"
    ],
    "title": "StandardParams",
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
    "description": "What `drawing.view.standard` returns.",
    "properties": {
      "iso": {
        "description": "The isometric view, a base view of its own, when one was asked for.",
        "type": [
          "string",
          "null"
        ]
      },
      "outside": {
        "description": "Those whose boundary leaves the sheet's drawing space or lies over its title block, at a\ngiven scale that doesn't fit; none is moved back in.",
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
      "right": {
        "description": "The view beside it, lined up with it: its right view in the drawing's projection.",
        "type": "string"
      },
      "scale": {
        "$ref": "#/$defs/ScaleResult",
        "description": "The scale they all draw at."
      },
      "sheet": {
        "type": "string"
      },
      "top": {
        "description": "The view above or below it, lined up with it: its top view in the drawing's projection.",
        "type": "string"
      },
      "view": {
        "description": "The main view, a base view.",
        "type": "string"
      }
    },
    "required": [
      "view",
      "top",
      "right",
      "sheet",
      "scale"
    ],
    "title": "StandardResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
