{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.symbol.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.symbol.delete.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.symbol.delete.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Delete welds' symbols from the model, or bring them back (W87): the beads stay.",
    "properties": {
      "ids": {
        "description": "Weld identities returned by weld.create.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "restore": {
        "description": "True: the symbols come back instead.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "required": [
      "ids"
    ],
    "title": "WeldSymbolDeleteParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The welds whose symbols are now deleted or back.",
    "properties": {
      "deleted": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "ids": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "ids",
      "deleted"
    ],
    "title": "WeldSymbolDeleted",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
