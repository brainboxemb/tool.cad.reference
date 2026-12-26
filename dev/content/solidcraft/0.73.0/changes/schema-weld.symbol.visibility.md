{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.symbol.visibility — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.symbol.visibility.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.symbol.visibility.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Show or hide welds' symbols in the 3D view, each on its own (#24180, W18).",
    "properties": {
      "ids": {
        "description": "Weld identities returned by weld.create: 1 to 10000, each once.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "visible": {
        "description": "True shows their symbols, false hides them.",
        "type": "boolean"
      }
    },
    "required": [
      "ids",
      "visible"
    ],
    "title": "WeldSymbolVisibilityParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The welds whose symbol changed; one already as asked is left out.",
    "properties": {
      "changed": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "visible": {
        "type": "boolean"
      }
    },
    "required": [
      "changed",
      "visible"
    ],
    "title": "WeldSymbolVisibility",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
