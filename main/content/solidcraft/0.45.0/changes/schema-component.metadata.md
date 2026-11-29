{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "component.metadata — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-component.metadata.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/component.metadata.md)

[Current command](../commands/component.metadata.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/bom_quantity ` | **Not present** | ` {"description": "What one placement means in a bill of materials, as an expression, or null when it has\nnone (one piece). Not given for the design.", "type": ["string", "null"]} ` |
| ` /properties/material ` | **Not present** | ` {"description": "Its static material (what its bill of materials rows say it is made of), or null when it\nhas none. Not given for the design.", "type": ["string", "null"]} ` |
| ` /properties/virtual ` | **Not present** | ` {"description": "Whether it is virtual: no geometry, listed in bills of materials. Not given for the design.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
