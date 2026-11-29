{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "select.all — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-select.all.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/select.all.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`select.all`: in an open sketch it selects every curve of that sketch, construction curves\ntoo, and every point of it that is on no curve; projected geometry and the sketch's origin are\nleft out. With a drawing open and the model not focused it selects the views, dimensions,\nballoons and notes on one of its sheets. Otherwise it selects every shown body. It replaces the selection; refused when that\nwould be more than 10,000 items. Not an undo step. Ctrl+A (Cmd+A).",
    "properties": {
      "sheet": {
        "default": null,
        "description": "With a drawing open and the model not focused: the sheet, by its id or its one name.\nDefault: the drawing's first sheet. Refused otherwise.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "SelectAllParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `select.set` returns.",
    "properties": {
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "selected": {
        "description": "How many items are selected now.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "selected"
    ],
    "title": "SelectSetResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
