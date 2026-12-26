{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "diagnostics.validation — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-diagnostics.validation.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/diagnostics.validation.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/BodyCrossing ` | See value pair 1 | See value pair 1 |
| ` /properties/crossings ` | **Not present** | `` {"description": "With `prove`: each body two of whose faces cross (an edge runs through the inside of a\nface), the first such edge found in each.", "items": {"$ref": "#/$defs/BodyCrossing"}, "type": ["array", "null"]} `` |

#### Value pair 1: ` /$defs/BodyCrossing `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A body two of whose faces cross: an edge of it runs through the inside of one of its faces.",
  "properties": {
    "at": {
      "description": "A point where the edge passes through the face, in mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "body": {
      "description": "The body, by name.",
      "type": "string"
    },
    "edge": {
      "description": "The edge's index in the body (`None` where the body's record does not name it).",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "face": {
      "description": "The face's index in the body (`None` where the body's record does not name it).",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "body",
    "edge",
    "face",
    "at"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
