{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "construct.axis.normal_to_face — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-construct.axis.normal_to_face.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.axis.normal_to_face.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "face: ref (a face, or a construction or origin plane, #23006); point: ref (the axis goes through it, square to the face or plane); name?" ` | ` "face: ref (a face, or a construction or origin plane, #23006); point: ref (the axis goes through it, square to the face or plane); reverse?: bool (Reverse direction: the axis points the other way; default false); name?" ` |
| ` ribbon ` | **Not present** | ` [{"group": "Construct", "in_menu": true, "label": "Axis Perpendicular To Face or Plane", "tab": "Model"}] ` |

Native metadata comparison only; runtime compatibility is not verified.
