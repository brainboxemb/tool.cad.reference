{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.sketch.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.sketch.create.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.sketch.create.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "name": {
        "type": [
          "string",
          "null"
        ]
      },
      "owner": {
        "description": "Exact sheet id in the open drawing, as returned by drawing.inspect.",
        "type": "string"
      }
    },
    "required": [
      "owner"
    ],
    "title": "Create",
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
      "solved": {
        "type": "boolean"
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
      "constraints"
    ],
    "title": "Reading",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
