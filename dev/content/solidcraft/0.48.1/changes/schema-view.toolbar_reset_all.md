{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "view.toolbar_reset_all — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-view.toolbar_reset_all.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/view.toolbar_reset_all.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`view.toolbar_reset_all`: put every toolbar tab's buttons back to their defaults (#11471).\nIt takes no parameters.",
    "title": "ToolbarResetAllParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `view.toolbar_reset_all` returns: nothing to report. The window resets its toolbar\ncustomisation; the design is not changed and nothing is added to undo.",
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
      }
    },
    "title": "ToolbarResetAll",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
