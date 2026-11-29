{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "view.scale_bar — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-view.scale_bar.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/view.scale_bar.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Show or hide the scale bar in the view's bottom left corner: a bar and the round length it\nstands for in the design's units, at the view's centre in perspective (#375). An application\npreference only: not saved with the design, not an undo step, and never opens a dialog.",
    "properties": {
      "enabled": {
        "description": "True shows the scale bar, false hides it.",
        "type": "boolean"
      }
    },
    "required": [
      "enabled"
    ],
    "title": "ScaleBarParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The accepted scale bar setting, applied by the app.",
    "properties": {
      "enabled": {
        "description": "Whether the scale bar is shown now.",
        "type": "boolean"
      },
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
    "required": [
      "enabled"
    ],
    "title": "ScaleBarResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
