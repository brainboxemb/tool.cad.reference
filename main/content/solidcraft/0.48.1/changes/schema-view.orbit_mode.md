{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "view.orbit_mode — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-view.orbit_mode.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/view.orbit_mode.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Show or hide a viewport display setting: the Grid, the Ground Shadow or Continuous Orbit. The\nthree commands read the one key the same way (`cmd/view_navigation.rs`'s `view_toggle`), so one\ncontract describes all three. Omitting the key asks the UI to toggle the setting; `null` is not\nomitting it, which is what the handlers have always refused.",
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
