{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "construct.point.edge_plane — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-construct.point.edge_plane.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.point.edge_plane.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "edge: edge or line ref; plane: plane or planar face ref; name?" ` | ` "edge: edge or line ref; plane: plane or planar face ref; other_side?: bool (the other of two crossings, as of a round edge); name?" ` |
| ` ribbon ` | **Not present** | ` [{"group": "Construct", "in_menu": true, "label": "Point At Edge And Plane", "tab": "Model"}] ` |

Native metadata comparison only; runtime compatibility is not verified.
