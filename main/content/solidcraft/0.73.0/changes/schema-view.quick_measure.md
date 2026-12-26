{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.quick_measure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-view.quick_measure.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/view.quick_measure.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Viewport settings such as Grid and Quick Measurement share `view_toggle` and this contract.\nOmitting the key asks the UI to toggle the setting. An explicit `null` is invalid.",
    "properties": {
      "on": {
        "description": "True shows it or starts it, false hides it or stops it; omitted toggles it.",
        "type": "boolean"
      }
    },
    "title": "DisplayToggleParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What the viewport display toggles answer: the flag they were given, and nothing when the call\nasked for a toggle. The UI applies the echo; the setting is the app's, never saved in the design.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "on": {
        "type": [
          "boolean",
          "null"
        ]
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "title": "DisplayToggleResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
