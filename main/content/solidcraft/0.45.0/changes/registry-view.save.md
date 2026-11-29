{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "view.save — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-view.save.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/view.save.md)

[Current command](../commands/view.save.md)

## Registry fields

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` params ` | ` "name?; camera: {target: [x,y,z], yaw, pitch, distance, fov?} (replaces a view of the same name)" ` | ` "name?; camera: {target: [x,y,z], yaw, pitch, distance, fov?, roll?, up?: z\|y} (replaces a view of the same name)" ` |

Native metadata comparison only; runtime compatibility is not verified.
