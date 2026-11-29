{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "component.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-component.create.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/component.create.md)

[Current command](../commands/component.create.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/bom_quantity ` | **Not present** | `` {"default": null, "description": "What one placement means in a bill of materials, as an expression (`component.metadata.set`'s\n`bom_quantity`). Default: one.", "type": ["string", "null"]} `` |
| ` /properties/virtual ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/virtual `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "default": null,
  "description": "A component with no geometry (grease, paint, a label): listed in bills of materials with\nits quantity, never active, and nothing can be put in it. Only `true`. Default: not virtual.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
