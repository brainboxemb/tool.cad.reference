{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.delete.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.delete.md)

[Current command](../commands/sketch.delete.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/entities/description ` | ` "What to delete: curve, point, constraint, wire or link ids." ` | ` "What to delete: curve, point, constraint, wire, link or group ids. A group's id, or its\naxis line, ungroups the group (its curves stay); deleting a group's last member deletes\nthe group and its axis." ` |

Native metadata comparison only; runtime compatibility is not verified.
