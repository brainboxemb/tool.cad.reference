{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.view.link — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-tab.view.link.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/tab.view.link.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "TabViewLinkMode": {
        "description": "Which camera components are linked across the visible Model views.",
        "enum": [
          "off",
          "orientation",
          "zoom",
          "both"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`tab.view.link`: choose which camera components the visible Model views share.",
    "properties": {
      "mode": {
        "$ref": "#/$defs/TabViewLinkMode"
      },
      "window": {
        "description": "The target window. Defaults to the last focused window.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "mode"
    ],
    "title": "TabViewLinkParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "TabViewLinkMode": {
        "description": "Which camera components are linked across the visible Model views.",
        "enum": [
          "off",
          "orientation",
          "zoom",
          "both"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`tab.view.link`: choose which camera components the visible Model views share.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "mode": {
        "$ref": "#/$defs/TabViewLinkMode"
      },
      "window": {
        "description": "The target window. Defaults to the last focused window.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "mode"
    ],
    "title": "TabViewLinkParams",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
