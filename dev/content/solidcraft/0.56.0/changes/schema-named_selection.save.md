{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "named_selection.save — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-named_selection.save.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/named_selection.save.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Keep a selection under a name: the items given, or what is selected now. One undo step.",
    "properties": {
      "items": {
        "default": null,
        "description": "The items, as `select.set` takes them. Default: the current selection.",
        "items": true,
        "type": [
          "array",
          "null"
        ]
      },
      "name": {
        "default": null,
        "description": "The name, at most 128 characters once surrounding spaces are cut; no other named selection\nmay have it. Default: \"Selection\", the next number, and what it holds (\"Selection1 – 3\ncomponents, 2 bodies\").",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "SelectionSaveParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `named_selection.save` returns.",
    "properties": {
      "count": {
        "description": "How many items it holds.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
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
        "description": "The name the selection was kept under.",
        "type": "string"
      }
    },
    "required": [
      "selection",
      "count"
    ],
    "title": "SelectionSaved",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
