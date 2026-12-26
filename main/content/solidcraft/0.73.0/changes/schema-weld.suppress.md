{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.suppress — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.suppress.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.suppress.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Suppress welds or bring them back (W87): a suppressed weld keeps its settings, but no bead is\nbuilt or drawn and its symbol is not shown.",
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
      "suppressed": {
        "description": "True: suppress them; false: build and show them again.",
        "type": "boolean"
      }
    },
    "required": [
      "ids",
      "suppressed"
    ],
    "title": "WeldSuppressParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The welds now suppressed or not.",
    "properties": {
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
      },
      "suppressed": {
        "type": "boolean"
      }
    },
    "required": [
      "ids",
      "suppressed"
    ],
    "title": "WeldSuppressed",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
