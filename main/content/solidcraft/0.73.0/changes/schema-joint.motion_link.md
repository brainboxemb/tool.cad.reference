{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.motion_link — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-joint.motion_link.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.motion_link.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/ia/description ` | ` "Which of a's values drives, counted from zero (a negative number is 0). Default: 0." ` | ` "Which of a's values drives, counted from zero (a negative number is 0, a fraction\nis refused). Default: 0." ` |
| ` /properties/ib/description ` | ` "Which of b's values follows, counted from zero (a negative number is 0). Default: 0." ` | ` "Which of b's values follows, counted from zero (a negative number is 0, a fraction\nis refused). Default: 0." ` |
| ` /properties/offset/description ` | ` "The offset in b's units (degrees for an angle, mm for a distance), or an expression.\nDefault: 0." ` | ` "The offset in b's units (degrees for an angle, mm for a distance), or an expression the\noffset then follows when the parameters it names change. Default: 0." ` |

Native metadata comparison only; runtime compatibility is not verified.
