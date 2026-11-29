{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "drawing.center_mark.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-drawing.center_mark.add.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.center_mark.add.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
      "DrawingViewId": {
        "description": "A view's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "edge": {
        "$ref": "#/$defs/DrawingDimensionEdge"
      },
      "overshoot_mm": {
        "format": "double",
        "type": "number"
      },
      "view": {
        "$ref": "#/$defs/DrawingViewId"
      }
    },
    "required": [
      "view",
      "edge",
      "overshoot_mm"
    ],
    "title": "AddParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CandidateResult": {
        "description": "One of the things an ambiguous reference's name finds, or a lead a lost one lists: as it stands,\na repair's pick.",
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "An edge, as `{body, index}` names it.",
            "properties": {
              "edge": {
                "properties": {
                  "body": {
                    "type": "string"
                  },
                  "index": {
                    "format": "uint",
                    "minimum": 0,
                    "type": "integer"
                  }
                },
                "required": [
                  "body",
                  "index"
                ],
                "type": "object"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              }
            },
            "required": [
              "edge"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A point where the named edges meet, in the design's frame.",
            "properties": {
              "corner": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              }
            },
            "required": [
              "corner"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A face, as `{body, index}` names it.",
            "properties": {
              "face": {
                "properties": {
                  "body": {
                    "type": "string"
                  },
                  "index": {
                    "format": "uint",
                    "minimum": 0,
                    "type": "integer"
                  }
                },
                "required": [
                  "body",
                  "index"
                ],
                "type": "object"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              }
            },
            "required": [
              "face"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "candidates": {
        "items": {
          "$ref": "#/$defs/CandidateResult"
        },
        "type": "array"
      },
      "centre": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      },
      "exact": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "mark": {
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "radius_mm": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "record": true,
      "status": {
        "type": "string"
      },
      "view": {
        "type": "string"
      },
      "warnings": {
        "description": "Why its view no longer draws a referenced part, when changed after the annotation was added.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "why": {
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "mark",
      "view",
      "record",
      "status",
      "exact"
    ],
    "title": "MarkResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
