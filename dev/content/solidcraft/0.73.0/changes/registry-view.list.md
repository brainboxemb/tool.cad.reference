{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-view.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.list.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "" ` | ` "no parameters → views: [{name, target, yaw, pitch, distance, fov, roll, up, frame?}] (mm and radians, as view.save takes a camera), the design's named views in the order of their last save: view.save over a name moves that view to the end" ` |
| ` ribbon ` | **Not present** | ` [{"group": "Views", "in_menu": true, "label": "List Named Views", "tab": "View"}] ` |

Native metadata comparison only; runtime compatibility is not verified.
