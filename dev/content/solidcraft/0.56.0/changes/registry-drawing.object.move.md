{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.object.move — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.object.move.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.object.move.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "move",
  "id": "drawing.object.move",
  "label": "Move on Sheet",
  "panel": "",
  "params": "objects: ids of things on the open drawing's sheets: views, dimensions, notes (hole and hardware callouts are notes), balloons, feature control frames, datum features, tables, revision tags, placed symbols, images; labels?: ids of views whose label moves (the view stays); by_mm: [x, y] on paper → {moved: [ids], not_moved?: [{object, why}]}. Each moves its own place by by_mm: a view its centre (a view lined up with its parent moves along the line only, and the views lined up with it follow); what sits on a view asked for goes with it, once, and a thing asked for on a view that only followed still ends by_mm from where it was; a dimension its text, as drawing.dimension.edit's text_to_mm drags it; an anchored table keeps its anchor. What can't move stays and says why in not_moved: a centre mark or line sits on what it marks, a sheet sketch or fill moves by editing its sketch, a chain's or a set's texts sit on its members. One undo step for them all, none when nothing moves; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
