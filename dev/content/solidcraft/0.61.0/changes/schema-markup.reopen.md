{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "markup.reopen — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-markup.reopen.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/markup.reopen.md)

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
    "description": "Open a resolved or rejected markup again.",
    "properties": {
      "by": {
        "default": null,
        "description": "Who opens it. Default: `agent`.",
        "type": [
          "string",
          "null"
        ]
      },
      "markup": {
        "$ref": "#/$defs/MarkupRef",
        "description": "The markup."
      },
      "reason": {
        "default": null,
        "description": "Why, added to the thread. Default: nothing added.",
        "type": [
          "string",
          "null"
        ]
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
    "title": "MarkupReopenParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The result of a change to a markup.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "image": {
        "description": "`markup.image`: the picture attached.",
        "type": [
          "string",
          "null"
        ]
      },
      "markup": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "removed": {
        "description": "`markup.image`: the picture taken off.",
        "type": [
          "string",
          "null"
        ]
      },
      "status": {
        "description": "Its status after the change.",
        "type": "string"
      }
    },
    "required": [
      "markup",
      "status"
    ],
    "title": "MarkupChanged",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
