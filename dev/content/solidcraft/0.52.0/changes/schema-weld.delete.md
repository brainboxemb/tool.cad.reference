{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "weld.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-weld.delete.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.delete.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Remove one saved weld graphic.",
    "properties": {
      "id": {
        "description": "Weld identity returned by weld.create.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "id"
    ],
    "title": "WeldDeleteParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Identity of the removed graphic.",
    "properties": {
      "deleted": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "deleted"
    ],
    "title": "WeldDeleted",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
