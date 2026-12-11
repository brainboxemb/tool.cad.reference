{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.standard — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-annotation.standard.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.standard.md)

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
    "description": "What `annotation.standard` takes.",
    "properties": {
      "component": {
        "default": 0,
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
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
    "description": "What `annotation.standard` returns.",
    "properties": {
      "changed": {
        "type": "boolean"
      },
      "component": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "needs_attention": {
        "description": "Frames the new standard refuses (concentricity and symmetry are ISO only): kept, and they\nneed attention.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "standard": {
        "type": "string"
      }
    },
    "required": [
      "component",
      "standard",
      "changed",
      "needs_attention"
    ],
    "title": "StandardResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
