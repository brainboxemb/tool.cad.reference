{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "document.activate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-document.activate.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/document.activate.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Show an open design in its tab and make it the one every other command acts on.",
    "properties": {
      "document_id": {
        "description": "The design's id, as `document.list` or `file.new` with `new_tab` gives it.",
        "type": "string"
      }
    },
    "required": [
      "document_id"
    ],
    "title": "DocumentActivateParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `document.activate` returns: the design now shown.",
    "properties": {
      "document_id": {
        "description": "The design now active.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "Its name.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "path": {
        "description": "The file it is saved in, or null while it has none.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "document_id",
      "name",
      "path"
    ],
    "title": "DocumentActivateResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
