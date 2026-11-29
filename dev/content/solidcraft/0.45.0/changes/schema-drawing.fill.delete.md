{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.fill.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.fill.delete.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.fill.delete.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "fill": {
        "type": "string"
      }
    },
    "required": [
      "fill"
    ],
    "title": "FillId",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "drawing": {
        "type": "string"
      },
      "fill": {
        "type": "string"
      }
    },
    "required": [
      "drawing",
      "fill"
    ],
    "title": "DeletedFill",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
