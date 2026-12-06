{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.standard — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.gdt.standard.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.standard.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "GdtStandard": {
        "description": "iso: ISO 1101:2017 with ISO 5459:2024; asme: ASME Y14.5-2018",
        "enum": [
          "iso",
          "asme"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "standard": {
        "$ref": "#/$defs/GdtStandard"
      }
    },
    "required": [
      "standard"
    ],
    "title": "StandardParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "changed": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "needs_attention": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "standard": {
        "type": "string"
      }
    },
    "required": [
      "standard",
      "changed"
    ],
    "title": "StandardResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
