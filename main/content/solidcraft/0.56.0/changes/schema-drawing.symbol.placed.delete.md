{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.symbol.placed.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.symbol.placed.delete.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.symbol.placed.delete.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingPlacedSymbolId": {
        "description": "A placed symbol's id: 13 characters of lowercase Crockford base32.",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.symbol.placed.delete` takes.",
    "properties": {
      "placement": {
        "$ref": "#/$defs/DrawingPlacedSymbolId"
      }
    },
    "required": [
      "placement"
    ],
    "title": "PlacedDeleteParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.symbol.placed.delete` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "placement": {
        "type": "string"
      }
    },
    "required": [
      "placement"
    ],
    "title": "PlacedDeleteResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
