{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "browser.name_order — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-browser.name_order.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.name_order.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "PlacementPath": {
        "description": "A placement, by the occurrence ids from the design down.",
        "items": {
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 64,
        "minItems": 0,
        "type": "array"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set the display order under one assembly, keeping placements in their folders.",
    "properties": {
      "direction": {
        "description": "Manual keeps the existing order, including any drag-and-drop changes.",
        "enum": [
          "manual",
          "ascending",
          "descending"
        ],
        "type": "string"
      },
      "path": {
        "$ref": "#/$defs/PlacementPath",
        "description": "Occurrence ids from the design down. The empty path means the design."
      }
    },
    "required": [
      "path",
      "direction"
    ],
    "title": "BrowserNameOrderParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `browser.order` and `browser.name_order` return: nothing but the warnings.",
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
      }
    },
    "title": "BrowserOrdered",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
