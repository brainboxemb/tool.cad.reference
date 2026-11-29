{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.update — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.update.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.update.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Lets the drawing open draw from the model as it is now. It takes nothing.",
    "title": "DrawingUpdateParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.update` returns.",
    "properties": {
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "waiting": {
        "description": "How many views wait to be drawn on the sheet page. For a deferred drawing a command that reads\ntheir sheet draws them too; an automatic drawing's scenes and exports draw from the model at\nonce and leave this as it is.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "waiting"
    ],
    "title": "DrawingUpdateResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
