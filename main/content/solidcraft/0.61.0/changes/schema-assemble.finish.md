{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "assemble.finish — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-assemble.finish.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/assemble.finish.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "No parameters: an empty object, as the handlers take it.",
    "title": "NoParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `assemble.begin`, `assemble.finish` and `assemble.cancel` return.",
    "properties": {
      "assembling": {
        "description": "Whether Assemble mode is open now.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "steps": {
        "description": "How many changes were made in the mode: kept as one undo step by Finish, dropped by\nCancel; 0 from Begin.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "assembling",
      "steps"
    ],
    "title": "ModeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
