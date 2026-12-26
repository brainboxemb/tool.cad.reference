{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.limits — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-joint.limits.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.limits.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/index/description ` | ` "Which value, counted from zero (0 for a revolute joint's angle); a negative number is 0.\nDefault: 0." ` | ` "Which value, counted from zero (0 for a revolute joint's angle); a negative number is 0\nand a fraction is refused. Default: 0." ` |

Native metadata comparison only; runtime compatibility is not verified.
