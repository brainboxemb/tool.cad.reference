{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "component.unlock — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-component.unlock.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/component.unlock.md)

[Current command](../commands/component.unlock.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/joints/description ` | ` "The joints removed, by id." ` | ` "The rigid joints removed, by id (an import saved before rigid groups held its contents\nwith these)." ` |
| ` /properties/rigid_group ` | **Not present** | ` {"description": "The rigid group removed, by id.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
