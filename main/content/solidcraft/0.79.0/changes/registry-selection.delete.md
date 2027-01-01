{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "selection.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-selection.delete.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/selection.delete.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"items?: [selection items including {type: joint_origin, name}]; components?, occurrences?, canvases?, point_clouds?, joints?: [ids or names] (an occurrence goes alone while its component has others; a component's last occurrence takes the component with it, with its subcomponents, occurrences and features, as component.delete does);preserve_projection_link?: bool (default false, passed to sketch.delete including dry_run); dry_run?: bool → deleted, emptied_ink_sketches (if any), deleted_occurrences (if any: [{occurrence, name}], those asked for and those their component took), deleted_joints, deleted_joint_origins (if any, by name), would_fail, would_fail_joints (if any: names of joints and mates that solved and now cannot, a lost face or origin), skipped (one undo step). With a drawing open, items are its views, annotations (feature control frames, datum features and weld annotations too), tables, placed symbols and placed images ({type: drawing, drawing, object}); each view takes its annotations and placed symbols with it; a view with views projected or cut from it is refused, naming them, unless they are in items or contents: delete takes them too → views, dimensions, balloons, notes, tables, centre_marks, centre_lines, centre_circles, tags, placed_symbols, sketches, fills, images?, feature_frames?, datum_features?, weld_annotations?: [the ids that went], deleted: the names of the views that went with those asked for"
```

**0.79.0**

```json
"items?: [selection items including {type: joint_origin, name}]; components?, occurrences?, canvases?, point_clouds?, joints?: [ids or names] (an occurrence goes alone while its component has others; a component's last occurrence takes the component with it, with its subcomponents, occurrences and features, as component.delete does);preserve_projection_link?: bool (default false, passed to sketch.delete including dry_run); dry_run?: bool; to_marker?: bool (default false; with the history rolled back, check only the features before the marker) → deleted, emptied_ink_sketches (if any), deleted_occurrences (if any: [{occurrence, name}], those asked for and those their component took), deleted_joints, deleted_joint_origins (if any, by name), would_fail, unchecked (if any: the features after the marker, not checked), would_fail_joints (if any: names of joints and mates that solved and now cannot, a lost face or origin), lost_canvases (if any: names of canvases that take their size and place from a sketch that went), skipped (one undo step). With a drawing open, items are its views, annotations (feature control frames, datum features and weld annotations too), tables, placed symbols and placed images ({type: drawing, drawing, object}); each view takes its annotations and placed symbols with it; a view with views projected or cut from it is refused, naming them, unless they are in items or contents: delete takes them too → views, dimensions, balloons, notes, tables, centre_marks, centre_lines, centre_circles, tags, placed_symbols, sketches, fills, images?, feature_frames?, datum_features?, weld_annotations?: [the ids that went], deleted: the names of the views that went with those asked for"
```

Native metadata comparison only; runtime compatibility is not verified.
