{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "markup.image — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-markup.image.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/markup.image.md)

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
    "description": "Attach a picture to a markup, or take one off. Give exactly one of `file` and `remove`. A\npicture is a PNG or a JPEG (by its first bytes), at most 16 MiB, at most 8 a markup. Its bytes\ngo in the design, an entry of their own; the set names the entry.",
    "properties": {
      "by": {
        "default": null,
        "description": "Who attaches it. Default: `agent`.",
        "type": [
          "string",
          "null"
        ]
      },
      "file": {
        "default": null,
        "description": "A picture file to attach.",
        "type": [
          "string",
          "null"
        ]
      },
      "markup": {
        "$ref": "#/$defs/MarkupRef",
        "description": "The markup."
      },
      "name": {
        "default": null,
        "description": "The name the picture is shown with. Default: the file's name.",
        "type": [
          "string",
          "null"
        ]
      },
      "remove": {
        "default": null,
        "description": "A picture's entry (`<guid>.png` or `.jpg`, as `markup.list` gives it) to take off.",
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
    "title": "MarkupImageParams",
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
