{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "assembly.constraint.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-assembly.constraint.create.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/assembly.constraint.create.md)

[Current command](../commands/assembly.constraint.create.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/a/description ` | ` "Side a's reference: a joint origin, as joint.create takes it (a face for a plane, a circle\nfor an axis, a point)." ` | ` "Side a's reference: a joint origin, as joint.create takes it (a face for a plane, a circle\nfor an axis, a point). A round face given as a face is its axis where the rule needs one." ` |

Native metadata comparison only; runtime compatibility is not verified.
