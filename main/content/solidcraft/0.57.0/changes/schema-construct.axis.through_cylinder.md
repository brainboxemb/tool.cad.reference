{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "construct.axis.through_cylinder — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-construct.axis.through_cylinder.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/construct.axis.through_cylinder.md)

[Current command](../commands/construct.axis.through_cylinder.md)

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/component ` | **Not present** | `` {"description": "The component an extrude made with `operation: new_component`. Left out otherwise.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
