{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "component.rename — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-component.rename.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.rename.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "component, name" ` | ` "component: id or name (0 or \"root\" for the design); name: 1 to 128 characters, trimmed. Placements still named after it follow. Refused for a component a linked design keeps → component, name" ` |
| ` ribbon ` | **Not present** | ` [] ` |

Native metadata comparison only; runtime compatibility is not verified.
