{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.frame.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-annotation.frame.add.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.frame.add.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "drawing_gdt",
  "id": "annotation.frame.add",
  "label": "Add Model Feature Control Frame",
  "panel": "INSPECT",
  "params": "plane: id; controls: {face: a face} | {edge: an edge, along?: 0..1} | {dimension: a size dimension's constraint id on the plane}; at: [x, y] the frame's lower-left corner, mm on the plane; characteristic; tolerance_mm; diameter?; material?: none|maximum|least; projected_height_mm?; datums?: [{letters, material?}] letters of the component's datum features; dry_run? → the frame, its text, references and status. As drawing.gdt.frame.add: the component's standard (annotation.standard) and the pick decide what is allowed (annotation.choices). One undo step.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

Native metadata comparison only; runtime compatibility is not verified.
