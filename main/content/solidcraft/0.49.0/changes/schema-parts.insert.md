{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "parts.insert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-parts.insert.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/parts.insert.md)

[Current command](../commands/parts.insert.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/material ` | **Not present** | ` {"default": null, "description": "Physical material for the generated solid (default: \"Steel\").", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
