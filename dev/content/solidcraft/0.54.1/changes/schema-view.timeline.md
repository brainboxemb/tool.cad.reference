{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "view.timeline — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-view.timeline.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/view.timeline.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`view.timeline`: show or hide the History timeline bar with the design's features. A window\nsetting the app keeps: not saved with the design, not an undo step, and it never opens a dialog.",
    "properties": {
      "visible": {
        "description": "True shows the History timeline bar, false hides it; omitted toggles it.",
        "type": "boolean"
      }
    },
    "title": "TimelinePanelParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `view.timeline` returns: the request echoed. The window applies it to the History timeline\nbar and the design is not changed.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "visible": {
        "description": "The requested state; absent when the call asked to toggle it.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "TimelinePanelResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
