{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.section.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-inspect.section.list.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.section.list.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/SectionBox ` | See value pair 1 | See value pair 1 |
| ` /$defs/SectionEntry/properties/box ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/SectionBox"}, {"type": "null"}], "description": "The box it cuts to, when its planes are the three slices of one."} ` |

#### Value pair 1: ` /$defs/SectionBox `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A box a section cuts to, in the world (mm).",
  "properties": {
    "around": {
      "description": "The bodies it was put around, when `around` named some.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "max": {
      "description": "Its highest corner.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "min": {
      "description": "Its lowest corner.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "note": {
      "description": "Why nothing shows, when no visible body reaches into the box.",
      "type": [
        "string",
        "null"
      ]
    },
    "size": {
      "description": "Its size along X, Y and Z.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "min",
    "max",
    "size"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
