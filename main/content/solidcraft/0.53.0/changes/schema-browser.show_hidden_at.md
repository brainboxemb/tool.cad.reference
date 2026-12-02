{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "browser.show_hidden_at — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-browser.show_hidden_at.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.show_hidden_at.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`browser.show_hidden_at` (#24208): a ray in world space, as the view casts it under the\ncursor. The app fills it in when the command is started by its key or from command search.",
    "properties": {
      "direction": {
        "description": "Which way it runs; any length but zero.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "origin": {
        "description": "Where the ray starts, in mm.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      }
    },
    "required": [
      "origin",
      "direction"
    ],
    "title": "ShowHiddenAtParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `browser.show_hidden_at` returns: the hidden body it showed.",
    "properties": {
      "body": {
        "description": "The body shown again.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "point": {
        "description": "Where the ray first meets it, in mm.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      }
    },
    "required": [
      "body",
      "point"
    ],
    "title": "ShownHiddenBody",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
