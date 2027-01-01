{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "view.body_styles — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-view.body_styles.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/view.body_styles.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Apply saved body styles or temporarily draw every body in the view's visual style.",
    "properties": {
      "enabled": {
        "description": "True uses the styles saved in the design. False leaves them saved but ignores them.",
        "type": "boolean"
      }
    },
    "required": [
      "enabled"
    ],
    "title": "BodyStylesParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The window applies this setting without changing the design or the view's visual style.",
    "properties": {
      "enabled": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "enabled"
    ],
    "title": "BodyStylesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
