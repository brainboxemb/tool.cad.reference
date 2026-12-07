{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "sketch.set_color — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-sketch.set_color.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.set_color.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Color": {
        "anyOf": [
          {
            "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*#*(?:[0-9A-Fa-f]{2}|\\+[0-9A-Fa-f]){3}[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
            "type": "string"
          },
          {
            "items": {
              "maximum": 255,
              "minimum": 0,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        ],
        "description": "A colour: \"#rrggbb\" or [r, g, b] with values 0–255."
      },
      "SketchTarget": {
        "anyOf": [
          {
            "minimum": 0,
            "type": "integer"
          },
          {
            "type": "string"
          }
        ],
        "description": "The sketch: its feature id or its name (default: the one being edited)."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Give a sketch a colour of its own, or take it away (#18115). While the sketch is not being\nedited, its finished curves take the colour in the view and its icon in the Timeline and\nBrowser is drawn in it; projected, lost, construction, centreline and locked curves, and every\ncurve while the sketch is edited, keep the theme's colours. The colour is saved with the\ndesign and nothing is evaluated again. One undo step.",
    "properties": {
      "color": {
        "anyOf": [
          {
            "$ref": "#/$defs/Color"
          },
          {
            "type": "null"
          }
        ],
        "description": "The colour, `\"#rrggbb\"` or `[r, g, b]` (0–255). `null`, or left out, takes the sketch's\nown colour away: it is drawn in the theme's colours again."
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchTarget"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch. Default: the one being edited."
      }
    },
    "title": "SetColorParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.set_color` returns.",
    "properties": {
      "color": {
        "description": "Its own colour now, as red, green and blue; null when it has none.",
        "items": {
          "format": "uint8",
          "maximum": 255,
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sketch": {
        "description": "The sketch, by feature id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "sketch",
      "color"
    ],
    "title": "SetColorResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
