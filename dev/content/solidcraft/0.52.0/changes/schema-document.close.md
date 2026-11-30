{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "document.close — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-document.close.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/document.close.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Close the active clean design tab without discarding unsaved changes.",
    "properties": {
      "document_id": {
        "description": "Optional guard: the expected `document_id` of the active design (from `document.list` or\n`document.revision`). Refused if another design is active.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "DocumentCloseParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `document.close` returns: the closed design's id, the design now active, and how many tabs remain.",
    "properties": {
      "closed_document_id": {
        "description": "The `document_id` of the design that was closed.",
        "type": "string"
      },
      "document_id": {
        "description": "The `document_id` of the design now active.",
        "type": "string"
      },
      "documents": {
        "description": "How many design tabs remain open.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "closed_document_id",
      "document_id",
      "documents"
    ],
    "title": "DocumentCloseResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
