{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "markup.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-markup.delete.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/markup.delete.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "MarkupRef": {
        "anyOf": [
          {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          {
            "type": "string"
          }
        ],
        "description": "A markup: its number in the set, or its guid (32 hexadecimal digits)."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Delete a markup and its pictures.",
    "properties": {
      "markup": {
        "$ref": "#/$defs/MarkupRef",
        "description": "The markup."
      },
      "set": {
        "default": null,
        "description": "The set's file. Default: the one beside the design's file.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "markup"
    ],
    "title": "MarkupDeleteParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The result of `markup.delete`: the number that was removed.",
    "properties": {
      "deleted": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "deleted"
    ],
    "title": "MarkupDeleted",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
