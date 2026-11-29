{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.fill.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.fill.edit.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.fill.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Boundary": {
        "additionalProperties": false,
        "properties": {
          "holes": {
            "items": {
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "type": "array"
          },
          "outer": {
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "outer",
          "holes"
        ],
        "type": "object"
      },
      "Paint": {
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "solid",
                "type": "string"
              }
            },
            "required": [
              "kind"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "hatch",
                "type": "string"
              },
              "pattern": {
                "type": "string"
              },
              "pen_width_mm": {
                "format": "double",
                "type": "number"
              }
            },
            "required": [
              "kind",
              "pattern",
              "pen_width_mm"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "boundary": {
        "anyOf": [
          {
            "$ref": "#/$defs/Boundary"
          },
          {
            "type": "null"
          }
        ]
      },
      "fill": {
        "type": "string"
      },
      "paint": {
        "anyOf": [
          {
            "$ref": "#/$defs/Paint"
          },
          {
            "type": "null"
          }
        ]
      }
    },
    "required": [
      "fill"
    ],
    "title": "Edit",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Boundary": {
        "additionalProperties": false,
        "properties": {
          "holes": {
            "items": {
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "type": "array"
          },
          "outer": {
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "outer",
          "holes"
        ],
        "type": "object"
      },
      "Paint": {
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "solid",
                "type": "string"
              }
            },
            "required": [
              "kind"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "hatch",
                "type": "string"
              },
              "pattern": {
                "type": "string"
              },
              "pen_width_mm": {
                "format": "double",
                "type": "number"
              }
            },
            "required": [
              "kind",
              "pattern",
              "pen_width_mm"
            ],
            "type": "object"
          }
        ]
      },
      "Reading": {
        "properties": {
          "boundary": {
            "$ref": "#/$defs/Boundary"
          },
          "fill": {
            "type": "string"
          },
          "paint": {
            "$ref": "#/$defs/Paint"
          },
          "reason": {
            "type": [
              "string",
              "null"
            ]
          },
          "sheet": {
            "type": "string"
          },
          "sketch": {
            "type": "string"
          },
          "status": {
            "$ref": "#/$defs/Status"
          }
        },
        "required": [
          "fill",
          "sheet",
          "sketch",
          "boundary",
          "paint",
          "status"
        ],
        "type": "object"
      },
      "Status": {
        "enum": [
          "current",
          "lost_boundary",
          "failed"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "drawing": {
        "type": "string"
      },
      "fills": {
        "items": {
          "$ref": "#/$defs/Reading"
        },
        "type": "array"
      }
    },
    "required": [
      "drawing",
      "fills"
    ],
    "title": "Readings",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
