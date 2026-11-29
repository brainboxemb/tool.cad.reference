{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.balloon.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.balloon.edit.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.balloon.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "BalloonSet": {
        "additionalProperties": false,
        "description": "What `drawing.balloon.edit` changes, each only when given. What a balloon points at isn't one\nof them: to number another part, add a new one.",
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
          "parts_list": {
            "anyOf": [
              {
                "$ref": "#/$defs/DrawingTableId"
              },
              {
                "type": "null"
              }
            ],
            "description": "The parts list it reads, or `null` to read its sheet's only one, else the drawing's."
          }
        },
        "type": "object"
      },
      "DrawingBalloonId": {
        "description": "A balloon's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "DrawingTableId": {
        "description": "A table's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.balloon.edit` takes: the balloon, and what to change.",
    "properties": {
      "balloon": {
        "$ref": "#/$defs/DrawingBalloonId"
      },
      "set": {
        "$ref": "#/$defs/BalloonSet"
      }
    },
    "required": [
      "balloon",
      "set"
    ],
    "title": "EditParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.balloon.edit` returns.",
    "properties": {
      "balloon": {
        "type": "string"
      },
      "changed": {
        "description": "The fields the edit changed.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "balloon",
      "changed"
    ],
    "title": "EditResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
