{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.table.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.table.inspect.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.table.inspect.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingTableId": {
        "description": "A table's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.table.inspect` takes.",
    "properties": {
      "table": {
        "$ref": "#/$defs/DrawingTableId"
      }
    },
    "required": [
      "table"
    ],
    "title": "InspectParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "InspectOverride": {
        "description": "One cell an override shows in place of its value.",
        "properties": {
          "column": {
            "type": "string"
          },
          "replaced": {
            "type": "string"
          },
          "row": {
            "type": "string"
          },
          "text": {
            "type": "string"
          }
        },
        "required": [
          "row",
          "column",
          "text",
          "replaced"
        ],
        "type": "object"
      },
      "InspectRow": {
        "description": "One row of a table placed.",
        "properties": {
          "balloons": {
            "description": "How many balloons point at it: a parts list's only.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "key": {
            "description": "What an override names it by.",
            "type": "string"
          },
          "rect_mm": {
            "description": "`[x0, y0, x1, y1]` on the sheet.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          }
        },
        "required": [
          "key",
          "rect_mm"
        ],
        "type": "object"
      },
      "InspectWarning": {
        "description": "One cell whose text doesn't fit its column.",
        "properties": {
          "column": {
            "type": "string"
          },
          "row": {
            "description": "Its row's key; none in the heading.",
            "type": [
              "string",
              "null"
            ]
          },
          "warning": {
            "description": "`width`: a word wider than the column; `height`: more lines than the row holds; `chars`: more\ncharacters than the fit allows.",
            "type": "string"
          }
        },
        "required": [
          "column",
          "warning"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.table.inspect` returns: where a table sits and what it shows, or why it can't draw.",
    "properties": {
      "listed": {
        "description": "The rows it lists before its filter.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "outline_mm": {
        "description": "`[x0, y0, x1, y1]` on the sheet.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": [
          "array",
          "null"
        ]
      },
      "overrides": {
        "items": {
          "$ref": "#/$defs/InspectOverride"
        },
        "type": "array"
      },
      "rows": {
        "description": "The rows it shows, in their order.",
        "items": {
          "$ref": "#/$defs/InspectRow"
        },
        "type": "array"
      },
      "sheet": {
        "type": "string"
      },
      "status": {
        "description": "`ok`, or `failed` with why.",
        "type": "string"
      },
      "table": {
        "type": "string"
      },
      "warnings": {
        "items": {
          "$ref": "#/$defs/InspectWarning"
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
      "table",
      "sheet",
      "status",
      "listed"
    ],
    "title": "InspectResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
