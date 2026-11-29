{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "select.invert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-select.invert.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/select.invert.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`select.invert` takes no parameters. It selects, in place of the selected faces, the other\nfaces of their bodies; in place of the selected edges, the other edges of their bodies; and in\nplace of the selected bodies, the other bodies that are shown. A body selected together with\nfaces or edges of it is not swapped for the other bodies: the invert stays inside it. Other\nselected items, such as features or sketch curves, stay selected. Refused when nothing of\nthose three kinds is selected, or when the result would exceed 10,000 items. Not an undo step.",
    "title": "SelectInvertParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `select.set` returns.",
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
