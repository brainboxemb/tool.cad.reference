{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "named_selection.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-named_selection.list.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/named_selection.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`named_selection.list` takes no parameters.",
    "title": "SelectionListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SelectionEntry": {
        "description": "A named selection, as `named_selection.list` gives it.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "generated": {
            "description": "Whether SolidCraft made the name (then it follows an update); left out when not.",
            "type": "boolean"
          },
          "items": {
            "description": "Its items, as `select.set` takes them.",
            "items": true,
            "type": "array"
          },
          "name": {
            "type": "string"
          }
        },
        "required": [
          "name",
          "items"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `named_selection.list` returns.",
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
      "selections": {
        "description": "The design's named selections, in the order they were made.",
        "items": {
          "$ref": "#/$defs/SelectionEntry"
        },
        "type": "array"
      }
    },
    "required": [
      "selections"
    ],
    "title": "SelectionListResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
