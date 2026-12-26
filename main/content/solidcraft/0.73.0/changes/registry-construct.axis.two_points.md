{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "construct.axis.two_points — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-construct.axis.two_points.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.axis.two_points.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "a, b: point refs (vertices, sketch points, points); name?" ` | ` "a, b: point refs (vertices, sketch points, points); reverse?: bool (Reverse direction: the axis points the other way; default false); name?" ` |
| ` ribbon ` | **Not present** | ` [{"group": "Construct", "in_menu": true, "label": "Axis Through Two Points", "tab": "Model"}] ` |

Native metadata comparison only; runtime compatibility is not verified.
