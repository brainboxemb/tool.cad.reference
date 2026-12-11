{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.begin — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-annotation.begin.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.begin.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `annotation.begin` takes.",
    "properties": {
      "plane": {
        "default": null,
        "description": "The annotation plane the tools put annotations on (none: the first tool picks one).",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "BeginParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `annotation.begin`, `annotation.finish` and `annotation.cancel` return.",
    "properties": {
      "annotating": {
        "description": "Whether Annotate mode is open now.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "plane": {
        "description": "Its active annotation plane.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "steps": {
        "description": "The changes made in the mode that Finish kept as one step, or Cancel took back.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "annotating",
      "plane",
      "steps"
    ],
    "title": "ModeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
