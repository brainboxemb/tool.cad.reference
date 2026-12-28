{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.center_line.between — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.center_line.between.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.center_line.between.md)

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
        "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "A centre line between two straight edges of one view: midway between them when they are\nparallel, otherwise halving the angle between them.",
    "properties": {
      "a": {
        "$ref": "#/$defs/DrawingDimensionEdge",
        "description": "The first straight edge."
      },
      "b": {
        "$ref": "#/$defs/DrawingDimensionEdge",
        "description": "The second straight edge."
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
      "a",
      "b",
      "overshoot_mm"
    ],
    "title": "BetweenParams",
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
      "exact": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "line": {
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "points": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": [
          "array",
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
      "line",
      "view",
      "record",
      "status",
      "exact"
    ],
    "title": "LineResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
