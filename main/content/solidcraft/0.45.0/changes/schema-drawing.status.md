{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.status — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.status.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.status.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Where the drawing open stands. It takes nothing.",
    "title": "DrawingStatusParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "DimensionStatusResult": {
        "description": "One dimension, in the words `drawing.dimension.inspect` uses.",
        "properties": {
          "dimension": {
            "type": "string"
          },
          "out_of_date": {
            "description": "Its sheet shows it as it last was, or not at all: its view is out of date, or it was read from\nanother model or record than it has now.",
            "type": "boolean"
          },
          "status": {
            "type": "string"
          },
          "why": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "dimension",
          "status"
        ],
        "type": "object"
      },
      "ViewStatusResult": {
        "description": "One view: `current`, `out_of_date`, `placeholder` or `failed`, with why for the last two.",
        "properties": {
          "reason": {
            "type": [
              "string",
              "null"
            ]
          },
          "sheet": {
            "type": "string"
          },
          "status": {
            "type": "string"
          },
          "view": {
            "type": "string"
          }
        },
        "required": [
          "view",
          "sheet",
          "status"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.status` returns.",
    "properties": {
      "dimensions": {
        "description": "Each dimension, in id order.",
        "items": {
          "$ref": "#/$defs/DimensionStatusResult"
        },
        "type": "array"
      },
      "held": {
        "description": "A deferred drawing: its views and dimensions out of date wait for `drawing.update`.",
        "type": "boolean"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "views": {
        "description": "Each view of the drawing, in id order.",
        "items": {
          "$ref": "#/$defs/ViewStatusResult"
        },
        "type": "array"
      },
      "waiting": {
        "description": "How many views are out of date on the sheet page. An automatic drawing's scenes and exports\ndraw from the model at once and don't change it.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "views",
      "dimensions",
      "waiting"
    ],
    "title": "DrawingStatusResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
