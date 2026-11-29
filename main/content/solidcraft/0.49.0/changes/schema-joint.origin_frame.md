{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "joint.origin_frame — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-joint.origin_frame.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/joint.origin_frame.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Mark a named joint origin as a frame of its own in robot exports (a tool tip, a sensor mount),\nor stop marking it.",
    "properties": {
      "frame": {
        "description": "Whether robot exports write it.",
        "type": "boolean"
      },
      "origin": {
        "description": "The named joint origin.",
        "type": "string"
      }
    },
    "required": [
      "origin",
      "frame"
    ],
    "title": "OriginFrameParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `joint.origin_frame` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "frame": {
        "description": "Whether robot exports now write it.",
        "type": "boolean"
      },
      "origin": {
        "description": "The joint origin.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "origin",
      "frame"
    ],
    "title": "OriginFrameResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
