{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.view.projected — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.view.projected.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.view.projected.md)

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
      "ProjectedSide": {
        "description": "Where it sits by its parent: left, right, above or below for a projected view (the drawing's projection says which side of the model it shows), or above_right, above_left, below_right or below_left for an isometric (pictorial) view on that diagonal.",
        "enum": [
          "left",
          "right",
          "above",
          "below",
          "above_right",
          "above_left",
          "below_right",
          "below_left"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.view.projected` takes: its parent, the side of it it sits on, and where.",
    "properties": {
      "parent": {
        "$ref": "#/$defs/DrawingViewId"
      },
      "place": {
        "$ref": "#/$defs/PlaceParam",
        "description": "Where it sits (when not given, lined up with its parent, a gap past the parent's boundary)."
      },
      "side": {
        "$ref": "#/$defs/ProjectedSide"
      }
    },
    "required": [
      "parent",
      "side"
    ],
    "title": "ProjectedParams",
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
