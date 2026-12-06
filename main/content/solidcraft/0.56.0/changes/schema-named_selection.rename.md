{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "named_selection.rename — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-named_selection.rename.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/named_selection.rename.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Rename a named selection. One undo step.",
    "properties": {
      "name": {
        "description": "The new name, 1 to 128 characters once surrounding spaces are cut; no other named\nselection may have it.",
        "type": "string"
      },
      "selection": {
        "description": "The named selection, by name.",
        "type": "string"
      }
    },
    "required": [
      "selection",
      "name"
    ],
    "title": "SelectionRenameParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `named_selection.rename` returns.",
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
      "selection": {
        "description": "Its name now.",
        "type": "string"
      }
    },
    "required": [
      "selection"
    ],
    "title": "SelectionRenamed",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
