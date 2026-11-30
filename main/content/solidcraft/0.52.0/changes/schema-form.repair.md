{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "form.repair — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-form.repair.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/form.repair.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "feature": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "feature"
    ],
    "title": "Edit",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "error": {
        "type": "string"
      },
      "feature": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "form": true
    },
    "required": [
      "feature",
      "error",
      "form"
    ],
    "title": "RepairReply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
