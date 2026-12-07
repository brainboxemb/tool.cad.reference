{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "solid.remove — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-solid.remove.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/solid.remove.md)

[Current command](../commands/solid.remove.md)

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/component ` | **Not present** | `` {"description": "The component an extrude made with `operation: new_component`. Left out otherwise.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
