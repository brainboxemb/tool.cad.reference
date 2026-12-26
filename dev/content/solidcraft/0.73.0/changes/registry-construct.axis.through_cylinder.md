{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "construct.axis.through_cylinder — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-construct.axis.through_cylinder.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.axis.through_cylinder.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "face: ref (a cylinder, cone or torus face, or a circular edge); name?" ` | ` "face: ref (a cylinder, cone or torus face, or a circular edge); reverse?: bool (Reverse direction: the axis points the other way; default false); name?" ` |
| ` ribbon ` | **Not present** | ` [{"group": "Construct", "in_menu": true, "label": "Axis Through Cylinder/Cone/Torus", "tab": "Model"}] ` |

Native metadata comparison only; runtime compatibility is not verified.
