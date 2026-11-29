{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "inspect.section.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-inspect.section.delete.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.section.delete.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Show a saved section in place of the one on show (`inspect.section.show`).",
    "properties": {
      "section": {
        "description": "The saved section, by name.",
        "type": "string"
      }
    },
    "required": [
      "section"
    ],
    "title": "SectionNamedParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `inspect.section.delete` returns.",
    "properties": {
      "deleted": {
        "description": "The name of the saved section that is gone.",
        "type": "string"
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
    "title": "SectionDeleted",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
