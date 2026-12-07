{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "joint.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-joint.list.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/joint.list.md)

[Current command](../commands/joint.list.md)

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/FloatingChain/description ` | ` "Joints joined to nothing grounded, which the solver places none of." ` | ` "Joints joined to nothing grounded, which the solver holds afloat: it keeps one of their parts\nwhere the design has it and places the rest, so driving them moves nothing." ` |

Native metadata comparison only; runtime compatibility is not verified.
