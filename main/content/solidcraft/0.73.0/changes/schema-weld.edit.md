{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.edit.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.edit.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Edit the manufacturing data of several welds at once (#24180 W65).",
    "properties": {
      "clear": {
        "default": [],
        "description": "Names of those fields to remove.",
        "items": {
          "type": "string"
        },
        "maxItems": 7,
        "type": "array"
      },
      "ids": {
        "description": "The welds, by the identities weld.create returned, each once; 1 to 1000.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 1000,
        "minItems": 1,
        "type": "array"
      },
      "set": {
        "additionalProperties": true,
        "default": null,
        "description": "Fields to set, each as weld.create takes it: process, position, quality, wps, filler,\ntail_text, ndt. A null removes the field.",
        "type": [
          "object",
          "null"
        ]
      }
    },
    "required": [
      "ids"
    ],
    "title": "WeldEditParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The welds edited.",
    "properties": {
      "edited": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "edited"
    ],
    "title": "WeldEdited",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
