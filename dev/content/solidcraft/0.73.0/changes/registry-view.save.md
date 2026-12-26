{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.save — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-view.save.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.save.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Views", "in_menu": false, "label": "Save View", "tab": "View"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"name?; camera: {target: [x,y,z], yaw, pitch, distance, fov?, roll?, up?: z|y} (replaces a view of the same name)"
```

**0.73.0**

```json
"name?; camera: {target: [x,y,z], yaw, pitch, distance, fov?, roll?, up?: z|y} (replaces a view of the same name). A name view.apply reads as a standard view (front, back, top, bottom, left, right, iso, home or isometric, in any letter case) is warned about: the standard view comes first, so give the saved view a name of its own"
```

Native metadata comparison only; runtime compatibility is not verified.
