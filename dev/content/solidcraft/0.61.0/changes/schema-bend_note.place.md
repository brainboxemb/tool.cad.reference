{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "bend_note.place — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-bend_note.place.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/bend_note.place.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Move a bend note's label. What is left out stays as it is.",
    "properties": {
      "at": {
        "default": null,
        "description": "The label's offset from the bend, `[x, y, z]` mm in the design's frame.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      },
      "id": {
        "description": "The note's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "reset": {
        "default": null,
        "description": "True: back to the default place first.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "required": [
      "id"
    ],
    "title": "BendNotePlaceParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The result of `bend_note.place`.",
    "properties": {
      "at": {
        "description": "The offset, left out at the default place.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "id"
    ],
    "title": "BendNotePlaced",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
