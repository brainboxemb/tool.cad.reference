{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "plugin.remove — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-plugin.remove.html"
}

**Added** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Current command](../commands/plugin.remove.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "id": {
        "type": "string"
      }
    },
    "required": [
      "id"
    ],
    "title": "RemoveParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "id": {
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "removed": {
        "type": "boolean"
      }
    },
    "required": [
      "id",
      "removed"
    ],
    "title": "RemoveResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
