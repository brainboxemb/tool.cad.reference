{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.break.preview — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-drawing.break.preview.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.break.preview.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "drawing.break.preview",
  "label": "Preview View Breaks",
  "panel": "",
  "params": "angle_rad: cut-line angle; shortening_axis?: [x,y] (default [1,0], normalized independently of the cut); scale: paper:model; breaks: [{start,end,gap_mm}] along the cut normal in original view-plane mm, gaps in paper mm along the shortening axis; lines?: [[[x,y],[x,y]]]; paper_points?: [[x,y]] → clipped straight lines, normal-coordinate paper gaps and inverse picks (null inside gaps); read-only preview, no drawing objects",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
