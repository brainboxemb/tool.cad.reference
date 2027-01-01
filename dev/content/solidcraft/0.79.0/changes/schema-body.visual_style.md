{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "body.visual_style — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-body.visual_style.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/body.visual_style.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Save a visual style for one or more bodies, or clear their saved style.",
    "oneOf": [
      {
        "required": [
          "body"
        ]
      },
      {
        "required": [
          "bodies"
        ]
      }
    ],
    "properties": {
      "bodies": {
        "description": "Several bodies, by name. Give this or `body`.",
        "items": {
          "type": "string"
        },
        "minItems": 1,
        "type": "array"
      },
      "body": {
        "description": "One body, by name. Give this or `bodies`.",
        "type": "string"
      },
      "style": {
        "description": "The style to save, or `inherit` to follow the view.",
        "enum": [
          "inherit",
          "shaded_with_edges",
          "shaded",
          "wireframe",
          "shaded_with_hidden_edges"
        ],
        "type": "string"
      }
    },
    "required": [
      "style"
    ],
    "title": "BodyVisualStyleParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `body.visual_style` returns.",
    "properties": {
      "bodies": {
        "items": {
          "type": "string"
        },
        "type": "array"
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
      },
      "style": {
        "enum": [
          "inherit",
          "shaded_with_edges",
          "shaded",
          "wireframe",
          "shaded_with_hidden_edges"
        ],
        "type": "string"
      }
    },
    "required": [
      "bodies",
      "style"
    ],
    "title": "BodyVisualStyleResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
