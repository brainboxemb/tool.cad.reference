{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.group.close — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-sketch.group.close.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.group.close.md)

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/left_out/description ` | ` "The ids of the curves drawn while it was open that cannot be members (projected curves,\noffset outputs, pattern geometry, text on a path outside the group, curves of another\ngroup): they stay outside it." ` | ` "The ids of the curves drawn while it was open that cannot be members (projected curves,\noffset outputs, patterns spanning outside the group, text on a path outside the group,\ncurves of another group): they stay outside it." ` |

Native metadata comparison only; runtime compatibility is not verified.
