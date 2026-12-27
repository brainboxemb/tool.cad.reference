{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "joint.sweep — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-joint.sweep.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.sweep.md)

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/gap_method/description ` | `` "`mesh`: distances between the parts' tessellations." `` | `` "`brep`: solid gaps. `mesh`: at least one pair used contact triangles." `` |
| ` /properties/gap_tolerance_mm/description ` | ` "How far those can be off: 0 when every face is flat." ` | ` "Largest gap error allowance in millimetres, including the tessellation\ntolerances of each pair measured on contact triangles." ` |

Native metadata comparison only; runtime compatibility is not verified.
