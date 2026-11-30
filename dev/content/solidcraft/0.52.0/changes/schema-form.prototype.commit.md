{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "form.prototype.commit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-form.prototype.commit.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.commit.md)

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
      "operation": {
        "type": [
          "string",
          "null"
        ]
      },
      "targets": {
        "default": [],
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "tolerance": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "title": "Commit",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "title": "AnyValue"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
