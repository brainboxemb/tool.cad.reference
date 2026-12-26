{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "construct.plane.axis_point — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-construct.plane.axis_point.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.plane.axis_point.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "axis: origin axis, construction axis, straight edge or sketch line ref; point: off-axis point ref; name?" ` | ` "axis: origin axis, construction axis, straight edge or sketch line ref; point: off-axis point ref; reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name?" ` |
| ` ribbon ` | **Not present** | ` [{"group": "Construct", "in_menu": true, "label": "Plane Through Axis And Point", "tab": "Model"}] ` |

Native metadata comparison only; runtime compatibility is not verified.
