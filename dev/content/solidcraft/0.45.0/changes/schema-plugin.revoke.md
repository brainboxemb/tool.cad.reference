{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "plugin.revoke — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-plugin.revoke.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/plugin.revoke.md)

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
    "title": "RevokeParams",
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
      "revoked": {
        "description": "Whether anything was approved for it.",
        "type": "boolean"
      }
    },
    "required": [
      "id",
      "revoked"
    ],
    "title": "RevokeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
