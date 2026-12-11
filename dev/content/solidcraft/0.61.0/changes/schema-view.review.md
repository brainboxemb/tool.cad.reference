{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "view.review — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-view.review.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/view.review.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Show or hide the navigation bar. A window setting the app keeps, not saved with the design; the\nsame optional flag as the other viewport toggles, under the key this command uses.",
    "properties": {
      "visible": {
        "description": "True shows the bar, false hides it; omitted toggles it.",
        "type": "boolean"
      }
    },
    "title": "NavigationBarParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `view.navigation_bar` answers: the flag it was given, and nothing when the call asked for\na toggle.",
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
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "NavigationBarResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
