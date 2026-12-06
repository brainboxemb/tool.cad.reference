{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.frame.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.gdt.frame.add.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.frame.add.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.gdt.frame.add",
  "label": "Add Feature Control Frame",
  "panel": "",
  "params": "view: id; controls; at: [x, y] the frame's lower-left corner, paper mm from the view's centre; characteristic: straightness|flatness|roundness|cylindricity|line_profile|surface_profile|parallelism|perpendicularity|angularity|position|concentricity|symmetry|circular_runout|total_runout; tolerance_mm; diameter?: bool; material?: none|maximum|least; projected_height_mm?; datums?: [{letters, material?}] primary to tertiary, letters of the drawing's datum features; dry_run? → the frame, its text and status. The drawing's standard (drawing.gdt.standard) and the pick decide what is allowed (drawing.gdt.choices): an edge or a face is a surface, a size dimension a feature of size. One undo step.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
