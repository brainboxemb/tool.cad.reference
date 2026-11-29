{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.pattern.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.pattern.delete.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.pattern.delete.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "pattern": {
        "type": "string"
      }
    },
    "required": [
      "pattern"
    ],
    "title": "PatternId",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "drawing": {
        "type": "string"
      },
      "pattern": {
        "type": "string"
      }
    },
    "required": [
      "drawing",
      "pattern"
    ],
    "title": "DeletedPattern",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
