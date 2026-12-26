{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-joint.delete.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.delete.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/link/description ` | `` "The motion link to delete, by its index in `joint.list`'s `links` (a negative number is\n0). Wins over `joint`; not read when `origin` is given." `` | `` "The motion link to delete, by its index in `joint.list`'s `links` (a negative number is\n0, a fraction is refused). Wins over `joint`; not read when `origin` is given." `` |

Native metadata comparison only; runtime compatibility is not verified.
