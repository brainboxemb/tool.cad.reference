{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.view.projection_for — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.view.projection_for.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.view.projection_for.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingViewId": {
        "description": "A view's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.view.projection_for` takes: the parent, and a point by its offset from the\nparent's centre.",
    "properties": {
      "offset_mm": {
        "description": "The point, in paper millimetres from the parent's centre: `[dx, dy]`, each at most 10000\neither way.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "parent": {
        "$ref": "#/$defs/DrawingViewId"
      }
    },
    "required": [
      "parent",
      "offset_mm"
    ],
    "title": "ProjectionForParams",
    "type": "object"
  },
  "output": {
    "$defs": {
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
      },
      "ViewResult": {
        "description": "The view's basis as resolved: its name when it has one, the line of sight and the paper axes.",
        "properties": {
          "direction": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "named": {
            "type": [
              "string",
              "null"
            ]
          },
          "origin": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "x": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "y": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        },
        "required": [
          "direction",
          "x",
          "y",
          "origin"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.view.projection_for` returns: the view `drawing.view.projected` would make there.",
    "properties": {
      "direction": {
        "anyOf": [
          {
            "$ref": "#/$defs/ViewResult"
          },
          {
            "type": "null"
          }
        ],
        "description": "Which way it would look, as `drawing.view.inspect` gives it."
      },
      "kind": {
        "description": "`orthographic` (a projected view, lined up), `pictorial` (an isometric view, placed apart) or\n`none`.",
        "type": "string"
      },
      "lined_up": {
        "description": "Whether it would be lined up with its parent.",
        "type": "boolean"
      },
      "projection": {
        "description": "The drawing's projection, `first` or `third`.",
        "type": "string"
      },
      "scale": {
        "anyOf": [
          {
            "$ref": "#/$defs/ScaleResult"
          },
          {
            "type": "null"
          }
        ],
        "description": "The scale it would draw at: its parent's."
      },
      "side": {
        "description": "Where it would sit, as `drawing.view.projected`'s `side` takes it.",
        "type": [
          "string",
          "null"
        ]
      },
      "why": {
        "description": "For `none`: on the parent's centre, or why no view is made from the parent.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "kind",
      "lined_up",
      "projection"
    ],
    "title": "ProjectionForResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
