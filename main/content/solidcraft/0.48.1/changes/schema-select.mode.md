{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "select.mode — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-select.mode.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/select.mode.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Choose what a click on the model picks while no dialog or tool takes the pick: faces, edges\nand vertices; the face's whole body; the feature that made it; the innermost placement or the\ntop-level component holding it; or sketch geometry only. A window setting: the design, its\nhistory and the selection are untouched.",
    "properties": {
      "mode": {
        "description": "The selection mode.",
        "enum": [
          "faces",
          "bodies",
          "features",
          "parts",
          "components",
          "sketch"
        ],
        "type": "string"
      }
    },
    "required": [
      "mode"
    ],
    "title": "SelectModeParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `select.mode` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "mode": {
        "description": "The selection mode now on.",
        "enum": [
          "faces",
          "bodies",
          "features",
          "parts",
          "components",
          "sketch"
        ],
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
    "required": [
      "mode"
    ],
    "title": "SelectModeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
