{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.symbol.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.symbol.delete.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.symbol.delete.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingSymbolId": {
        "description": "A symbol's id: 13 characters of lowercase Crockford base32.",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.symbol.delete` takes.",
    "properties": {
      "symbol": {
        "$ref": "#/$defs/DrawingSymbolId"
      }
    },
    "required": [
      "symbol"
    ],
    "title": "DeleteParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.symbol.delete` returns.",
    "properties": {
      "symbol": {
        "type": "string"
      }
    },
    "required": [
      "symbol"
    ],
    "title": "DeleteResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
