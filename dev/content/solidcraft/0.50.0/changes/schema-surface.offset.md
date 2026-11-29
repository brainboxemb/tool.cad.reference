{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "surface.offset — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-surface.offset.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/surface.offset.md)

[Current command](../commands/surface.offset.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/stays_surface ` | **Not present** | ` {"default": null, "description": "A result whose shells close stays a surface body, which Stitch makes a solid. Default:\ntrue. False makes a solid of it, as features saved before it keep.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
