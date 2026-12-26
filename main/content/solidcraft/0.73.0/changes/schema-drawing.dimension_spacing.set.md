{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.dimension_spacing.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.dimension_spacing.set.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension_spacing.set.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.dimension_spacing.set` takes: the drawing's dimension spacing, on paper, in\nmillimetres. Left out, it keeps its value.",
    "properties": {
      "offset_mm": {
        "default": null,
        "description": "How far a new dimension's line sits from what it measures when add is given no offset or\ndrag: more than 0, at most 5000.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "title": "SpacingParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.dimension_spacing.set` returns.",
    "properties": {
      "changed": {
        "description": "The fields this call changed.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "own": {
        "description": "Whether the drawing keeps a spacing of its own; false: the default, saved as nothing.",
        "type": "boolean"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "spacing": {
        "description": "The spacing the drawing places new dimensions at now, in millimetres."
      }
    },
    "required": [
      "spacing",
      "own",
      "changed"
    ],
    "title": "SpacingResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
