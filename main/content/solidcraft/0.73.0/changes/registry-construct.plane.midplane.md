{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "construct.plane.midplane — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-construct.plane.midplane.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.plane.midplane.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "a, b: plane or planar face refs (halfway between; bisecting when they meet at an angle); name?" ` | ` "a, b: plane or planar face refs (halfway between; bisecting when they meet at an angle); reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name?" ` |
| ` ribbon ` | **Not present** | ` [{"group": "Construct", "in_menu": true, "label": "Midplane", "tab": "Model"}] ` |

Native metadata comparison only; runtime compatibility is not verified.
