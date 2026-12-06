{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.symbol.place — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.symbol.place.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.symbol.place.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "AnchorParam": {
        "description": "What a note belongs to.",
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "A sheet, by id or name.",
            "properties": {
              "sheet": {
                "type": "string"
              }
            },
            "required": [
              "sheet"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "view": {
                "$ref": "#/$defs/DrawingViewId"
              }
            },
            "required": [
              "view"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "An edge of the view's model: its leader ends on the edge's middle.",
            "properties": {
              "edge": {
                "additionalProperties": false,
                "properties": {
                  "edge": {
                    "$ref": "#/$defs/DrawingDimensionEdge"
                  },
                  "view": {
                    "$ref": "#/$defs/DrawingViewId"
                  }
                },
                "required": [
                  "view",
                  "edge"
                ],
                "type": "object"
              }
            },
            "required": [
              "edge"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A corner or a centre of the view's model: its leader ends there.",
            "properties": {
              "corner": {
                "additionalProperties": false,
                "properties": {
                  "corner": {
                    "$ref": "#/$defs/DrawingDimensionCorner"
                  },
                  "view": {
                    "$ref": "#/$defs/DrawingViewId"
                  }
                },
                "required": [
                  "view",
                  "corner"
                ],
                "type": "object"
              }
            },
            "required": [
              "corner"
            ],
            "type": "object"
          }
        ]
      },
      "DrawingDimensionCorner": {
        "anyOf": [
          {
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "type": "object"
          }
        ],
        "description": "A corner: a point [x, y, z] in the design's frame, or {point} or {edges: [2 to 16 edges that meet there]}, or {centre: an edge that is a circle or an arc} for its centre (a hole's), with path? as an edge's."
      },
      "DrawingDimensionEdge": {
        "anyOf": [
          {
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "type": "object"
          }
        ],
        "description": "An edge: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top."
      },
      "DrawingSymbolId": {
        "description": "A symbol's id: 13 characters of lowercase Crockford base32.",
        "type": "string"
      },
      "DrawingViewId": {
        "description": "A view's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.symbol.place` takes.",
    "properties": {
      "anchor": {
        "$ref": "#/$defs/AnchorParam"
      },
      "angle": {
        "default": 0.0,
        "description": "Its turn about its insertion point, counter-clockwise, in degrees.",
        "format": "double",
        "type": "number"
      },
      "answers": {
        "additionalProperties": {
          "type": "string"
        },
        "default": {},
        "description": "The text each of its prompts shows here, by key.",
        "type": "object"
      },
      "at": {
        "description": "Where its insertion point sits on paper, in millimetres from its sheet's lower-left corner,\nor from its view's centre.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "scale": {
        "default": 1.0,
        "description": "Its pieces' millimetres times this: 0.01 to 100.",
        "format": "double",
        "type": "number"
      },
      "symbol": {
        "$ref": "#/$defs/DrawingSymbolId"
      }
    },
    "required": [
      "symbol",
      "anchor",
      "at"
    ],
    "title": "PlaceParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A placement as the drawing has it.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "placement": {
        "type": "string"
      },
      "record": {
        "description": "The record, as the drawing saves it (its angle in radians)."
      }
    },
    "required": [
      "placement",
      "record"
    ],
    "title": "PlacedResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
