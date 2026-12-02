{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "component.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-component.list.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/component.list.md)

[Current command](../commands/component.list.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/ComponentNode/properties/link ` | **Not present** | `` {"description": "The linked component that keeps this one for a component of its linked design (see\n`component.links`): it is changed in that design, not here.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
