{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "selection.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-selection.delete.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/selection.delete.md)

[Current command](../commands/selection.delete.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"items?: [selection items]; components?, occurrences?, canvases?, point_clouds?, joints?: [ids or names]; preserve_projection_link?: bool (default false, passed to sketch.delete including dry_run); dry_run?: bool → deleted, emptied_ink_sketches (if any), deleted_joints, would_fail, skipped (one undo step). With a drawing open, items are its views, annotations and placed images ({type: drawing, drawing, object}); each view takes its annotations with it; a view with views projected or cut from it is refused, naming them, unless they are in items or contents: delete takes them too → views, dimensions, balloons, notes, centre_marks, centre_lines, sketches, fills, images?: [the ids that went], deleted: the names of the views that went with those asked for"
```

**0.56.0**

```json
"items?: [selection items]; components?, occurrences?, canvases?, point_clouds?, joints?: [ids or names]; preserve_projection_link?: bool (default false, passed to sketch.delete including dry_run); dry_run?: bool → deleted, emptied_ink_sketches (if any), deleted_joints, would_fail, skipped (one undo step). With a drawing open, items are its views, annotations (feature control frames and datum features too), placed symbols and placed images ({type: drawing, drawing, object}); each view takes its annotations and placed symbols with it; a view with views projected or cut from it is refused, naming them, unless they are in items or contents: delete takes them too → views, dimensions, balloons, notes, centre_marks, centre_lines, placed_symbols, sketches, fills, images?, feature_frames?, datum_features?: [the ids that went], deleted: the names of the views that went with those asked for"
```

Native metadata comparison only; runtime compatibility is not verified.
