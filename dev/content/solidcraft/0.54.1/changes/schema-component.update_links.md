{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "component.update_links — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-component.update_links.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/component.update_links.md)

[Current command](../commands/component.update_links.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/LinkFailure/properties/cycle ` | **Not present** | ` {"description": "If the update would form a cycle, the source paths in order, ending at the repeated file.", "items": {"type": "string"}, "type": ["array", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
