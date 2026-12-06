{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.symbol.placed.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.symbol.placed.edit.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.symbol.placed.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingPlacedSymbolId": {
        "description": "A placed symbol's id: 13 characters of lowercase Crockford base32.",
        "type": "string"
      },
      "PlacedSet": {
        "additionalProperties": false,
        "description": "What `drawing.symbol.placed.edit` changes, each only when given. The answers are replaced whole.",
        "properties": {
          "angle": {
            "description": "In degrees.",
            "format": "double",
            "type": "number"
          },
          "answers": {
            "additionalProperties": {
              "type": "string"
            },
            "type": "object"
          },
          "at": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "scale": {
            "format": "double",
            "type": "number"
          }
        },
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.symbol.placed.edit` takes: the placement, and what to change.",
    "properties": {
      "placement": {
        "$ref": "#/$defs/DrawingPlacedSymbolId"
      },
      "set": {
        "$ref": "#/$defs/PlacedSet"
      }
    },
    "required": [
      "placement",
      "set"
    ],
    "title": "PlacedEditParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.symbol.placed.edit` returns.",
    "properties": {
      "changed": {
        "description": "The fields the edit changed.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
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
      }
    },
    "required": [
      "placement",
      "changed"
    ],
    "title": "PlacedEditResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
