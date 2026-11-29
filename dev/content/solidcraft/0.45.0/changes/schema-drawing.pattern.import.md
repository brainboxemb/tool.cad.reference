{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.pattern.import — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.pattern.import.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.pattern.import.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Builtin": {
        "enum": [
          "lines_45",
          "cross_hatch"
        ],
        "type": "string"
      },
      "Units": {
        "enum": [
          "mm",
          "inches"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "oneOf": [
      {
        "additionalProperties": false,
        "properties": {
          "kind": {
            "const": "pat",
            "type": "string"
          },
          "scale": {
            "default": 1.0,
            "format": "double",
            "type": "number"
          },
          "source": {
            "type": "string"
          },
          "units": {
            "$ref": "#/$defs/Units"
          }
        },
        "required": [
          "kind",
          "source"
        ],
        "type": "object"
      },
      {
        "additionalProperties": false,
        "properties": {
          "kind": {
            "const": "builtin",
            "type": "string"
          },
          "pattern": {
            "$ref": "#/$defs/Builtin"
          }
        },
        "required": [
          "kind",
          "pattern"
        ],
        "type": "object"
      }
    ],
    "title": "PatternImport"
  },
  "output": {
    "$defs": {
      "Family": {
        "properties": {
          "angle": {
            "format": "double",
            "type": "number"
          },
          "dashes": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "type": "array"
          },
          "delta_x": {
            "format": "double",
            "type": "number"
          },
          "delta_y": {
            "format": "double",
            "type": "number"
          },
          "origin": {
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
          "angle",
          "origin",
          "delta_x",
          "delta_y",
          "dashes"
        ],
        "type": "object"
      },
      "PatternReading": {
        "properties": {
          "description": {
            "type": "string"
          },
          "families": {
            "items": {
              "$ref": "#/$defs/Family"
            },
            "type": "array"
          },
          "id": {
            "type": "string"
          },
          "name": {
            "type": "string"
          }
        },
        "required": [
          "id",
          "name",
          "description",
          "families"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "drawing": {
        "type": "string"
      },
      "patterns": {
        "items": {
          "$ref": "#/$defs/PatternReading"
        },
        "type": "array"
      }
    },
    "required": [
      "drawing",
      "patterns"
    ],
    "title": "Patterns",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
