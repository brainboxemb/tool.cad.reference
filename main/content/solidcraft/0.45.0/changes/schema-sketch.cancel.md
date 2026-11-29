{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.cancel — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.cancel.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.cancel.md)

[Current command](../commands/sketch.cancel.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /anyOf ` | **Not present** | ` [{"$ref": "#/$defs/CancelResult"}, {"$ref": "#/$defs/Cancelled"}] ` |
| ` /description ` | **Not present** | ` "The one Cancel command reports the active receiver's existing reply, without\nconverting model feature ids into drawing object ids or adding a wire tag." ` |
| ` /properties ` | ` {"param_warnings": {"items": {"type": "string"}, "type": "array"}, "removed": {"type": "boolean"}, "sketch": {"format": "uint64", "minimum": 0, "type": "integer"}} ` | **Not present** |
| ` /required ` | ` ["sketch", "removed"] ` | **Not present** |
| ` /type ` | ` "object" ` | **Not present** |

#### Value pair 1: ` /$defs `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "CancelResult": {
    "properties": {
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "removed": {
        "type": "boolean"
      },
      "sketch": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "sketch",
      "removed"
    ],
    "type": "object"
  },
  "Cancelled": {
    "description": "The sheet Cancel reply names its exact drawing, sheet and sketch by encoded ids.",
    "properties": {
      "drawing": {
        "type": "string"
      },
      "removed": {
        "type": "boolean"
      },
      "sheet": {
        "type": "string"
      },
      "sketch": {
        "type": "string"
      }
    },
    "required": [
      "drawing",
      "sheet",
      "sketch",
      "removed"
    ],
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
