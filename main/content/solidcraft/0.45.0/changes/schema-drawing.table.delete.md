{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.table.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.table.delete.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.table.delete.md)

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
    "description": "What `drawing.table.delete` takes.",
    "properties": {
      "table": {
        "$ref": "#/$defs/DrawingTableId"
      }
    },
    "required": [
      "table"
    ],
    "title": "DeleteParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.table.delete` returns.",
    "properties": {
      "balloons": {
        "description": "The balloons that named it, which name no list now.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "table": {
        "type": "string"
      }
    },
    "required": [
      "table"
    ],
    "title": "DeleteResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
