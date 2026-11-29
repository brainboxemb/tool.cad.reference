{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "document.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-document.list.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/document.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the designs that are open, in tab order. Reads only.",
    "title": "DocumentListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "OpenDocument": {
        "description": "One open design in `document.list`.",
        "properties": {
          "active": {
            "description": "Whether this is the design every other command acts on.",
            "type": "boolean"
          },
          "dirty": {
            "description": "Whether the design has changes that are not saved.",
            "type": "boolean"
          },
          "document_id": {
            "description": "The design's id, the one `document.revision` gives. Kept while the design stays open,\nthrough saves and renames; another for each design started or opened.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "description": "The design's name, as its tab shows it.",
            "type": "string"
          },
          "path": {
            "description": "The file the design is saved in, or null while it has none.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "document_id",
          "name",
          "path",
          "active",
          "dirty"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `document.list` returns.",
    "properties": {
      "active_document_id": {
        "description": "The `document_id` of the design every other command acts on now.",
        "type": "string"
      },
      "documents": {
        "description": "The open designs, in tab order.",
        "items": {
          "$ref": "#/$defs/OpenDocument"
        },
        "type": "array"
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
      "documents",
      "active_document_id"
    ],
    "title": "DocumentListResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
