{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "construct.axis.normal_to_face — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-construct.axis.normal_to_face.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/construct.axis.normal_to_face.md)

[Current command](../commands/construct.axis.normal_to_face.md)

## Registry fields

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` label ` | ` "Axis Perpendicular To Face" ` | ` "Axis Perpendicular To Face or Plane" ` |
| ` params ` | ` "face: ref; point: ref (the axis goes through it, square to the face); name?" ` | ` "face: ref (a face, or a construction or origin plane, #23006); point: ref (the axis goes through it, square to the face or plane); name?" ` |

Native metadata comparison only; runtime compatibility is not verified.
