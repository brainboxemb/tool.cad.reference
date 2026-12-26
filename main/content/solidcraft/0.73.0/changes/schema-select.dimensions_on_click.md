{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "select.dimensions_on_click — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-select.dimensions_on_click.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/select.dimensions_on_click.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`select.dimensions_on_click`: whether a plain click on a face also shows the dimensions that\nmade it, to drag or type (#6642). A window setting: the design, its history and the selection\nare untouched.",
    "properties": {
      "on": {
        "default": null,
        "description": "True shows the dimensions on a face click, false only selects; omitted switches between the two.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "DimensionsOnClickParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `select.dimensions_on_click` returns: the request echoed. The window applies it to its\npreference; the design is not changed and nothing is added to undo.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "on": {
        "description": "The requested state; absent when the call asked to switch.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "title": "DimensionsOnClick",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
