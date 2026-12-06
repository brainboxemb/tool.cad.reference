{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "named_selection.apply — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-named_selection.apply.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/named_selection.apply.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Select a named selection's items again, in place of the current selection. Items that no\nlonger exist are skipped. Not an undo step.",
    "properties": {
      "selection": {
        "description": "The named selection, by name.",
        "type": "string"
      }
    },
    "required": [
      "selection"
    ],
    "title": "SelectionApplyParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `named_selection.apply` returns.",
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
      },
      "selection": {
        "type": "string"
      },
      "skipped": {
        "description": "How many of its items no longer exist and were skipped.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "selection",
      "selected",
      "skipped"
    ],
    "title": "SelectionApplied",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
