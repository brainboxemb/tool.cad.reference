{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "timeline.roll_to_start — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-timeline.roll_to_start.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/timeline.roll_to_start.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`timeline.step_back` and `timeline.step_forward` take no parameters: the marker steps one\nfeature from where it is now.",
    "title": "TimelineStepParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `timeline.rollback` and `timeline.roll_to` return.",
    "properties": {
      "features": {
        "description": "How many features the timeline holds.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "marker": {
        "description": "How many features are active now (before the marker); all of them at the end.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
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
      "marker",
      "features"
    ],
    "title": "TimelineMarkerResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
