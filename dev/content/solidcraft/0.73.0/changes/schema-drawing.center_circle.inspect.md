{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.center_circle.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.center_circle.inspect.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.center_circle.inspect.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingCentreCircleId": {
        "description": "Centre circle id, in lowercase Crockford base32",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "circle": {
        "$ref": "#/$defs/DrawingCentreCircleId"
      }
    },
    "required": [
      "circle"
    ],
    "title": "CircleParams",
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
      },
      "HoleResult": {
        "description": "A hole the circle goes through: its centre in the design frame and its radius.",
        "properties": {
          "centre": {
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
          },
          "radius_mm": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "centre",
          "radius_mm"
        ],
        "type": "object"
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
      "circle": {
        "type": "string"
      },
      "exact": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "holes": {
        "items": {
          "$ref": "#/$defs/HoleResult"
        },
        "type": "array"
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
      "circle",
      "view",
      "record",
      "status",
      "exact"
    ],
    "title": "CircleResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
