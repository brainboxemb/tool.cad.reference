{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "doc.info — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-doc.info.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/doc.info.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`doc.info` reads no keys.",
    "title": "DocInfoParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "DiskStamp": {
        "description": "A design file's size and time when the design was opened from it or last saved to it.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "len": {
            "description": "The file's size in bytes.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "modified_ns": {
            "description": "Its modification time in nanoseconds since the Unix epoch, as a decimal string (larger than a\nJSON number holds exactly); null where the file system keeps no time.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "len",
          "modified_ns"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `doc.info` returns. In a plugin run: the design the run started on, as it was before the run.",
    "properties": {
      "disk": {
        "anyOf": [
          {
            "$ref": "#/$defs/DiskStamp"
          },
          {
            "type": "null"
          }
        ],
        "description": "The file's size and time when the design was opened or last saved; null without a file, in\nthe browser, or when they could not be read then."
      },
      "document_id": {
        "description": "This open design's id, as `document.revision` gives it.",
        "type": "string"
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
      },
      "path": {
        "description": "The design's file; null until it is first saved.",
        "type": [
          "string",
          "null"
        ]
      },
      "read_only": {
        "description": "Opened read-only: a save to its own file is refused.",
        "type": "boolean"
      },
      "unsaved": {
        "description": "It has changes its file does not hold (as `document.inspect`'s `dirty`).",
        "type": "boolean"
      }
    },
    "required": [
      "path",
      "read_only",
      "unsaved",
      "disk",
      "document_id"
    ],
    "title": "DocInfoResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
