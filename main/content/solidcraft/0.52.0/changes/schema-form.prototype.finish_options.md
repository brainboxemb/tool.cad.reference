{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "form.prototype.finish_options — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-form.prototype.finish_options.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.finish_options.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "operation": {
        "type": [
          "string",
          "null"
        ]
      },
      "tolerance": {
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "FinishOptions",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "operation": {
        "type": [
          "string",
          "null"
        ]
      },
      "tolerance": {
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "FinishOptions",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
