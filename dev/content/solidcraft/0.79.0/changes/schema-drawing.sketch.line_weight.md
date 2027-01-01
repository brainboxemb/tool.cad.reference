{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.sketch.line_weight — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.sketch.line_weight.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.sketch.line_weight.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What a sheet sketch's lines, or some of them, are drawn with (#25625).",
    "properties": {
      "curves": {
        "default": null,
        "description": "Its curves' local ids (drawing.sketch.inspect's `curves`); none for the whole sketch.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "line": {
        "description": "A layer's name (`visible`, `hidden`, `tangent`, `centre`, `dimension`, `section_line`,\n`hatching`, `section_outline`, `sketch`), a width in millimetres from 0.05 to 2.11, text with `mm`, `in` or `\"`,\nor `null`: the curves follow the sketch's choice again, the sketch the `sketch` layer."
      },
      "sketch": {
        "description": "Exact encoded sketch id in the open drawing.",
        "type": "string"
      }
    },
    "required": [
      "sketch",
      "line"
    ],
    "title": "LineWeight",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Point": {
        "properties": {
          "at": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fixed": {
            "type": "boolean"
          },
          "id": {
            "type": "string"
          }
        },
        "required": [
          "id",
          "at",
          "fixed"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "constraints": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "curves": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "dof": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "drawing": {
        "type": "string"
      },
      "editing": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "missing_parameters": {
        "description": "Parameters its expressions name that the design doesn't have. The dimensions and points\nthat use them keep their last sizes; give those another expression, or add the parameters\nagain. Left out when there are none.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "name": {
        "type": "string"
      },
      "points": {
        "items": {
          "$ref": "#/$defs/Point"
        },
        "type": "array"
      },
      "sheet": {
        "type": "string"
      },
      "sketch": {
        "type": "string"
      },
      "sketching_view": {
        "description": "Stable host Sheet tile; distinct from the drawing view owning the geometry.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "solved": {
        "type": "boolean"
      },
      "view": {
        "description": "The view it belongs to; left out for a sheet's own sketch.",
        "type": [
          "string",
          "null"
        ]
      },
      "weights": {
        "description": "What its lines are drawn with, as saved: `line` (the whole sketch's: a layer's name or a\nwidth in millimetres) and `curves` (each curve's own, by id); empty when each line is on the\ndrawing's `sketch` layer."
      }
    },
    "required": [
      "drawing",
      "sheet",
      "sketch",
      "name",
      "editing",
      "solved",
      "dof",
      "points",
      "curves",
      "constraints",
      "weights"
    ],
    "title": "Reading",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
