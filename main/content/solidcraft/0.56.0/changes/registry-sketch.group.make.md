{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.group.make — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-sketch.group.make.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.group.make.md)

## Native metadata

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_group",
  "id": "sketch.group.make",
  "label": "Make Group",
  "panel": "MODIFY",
  "params": "curves: [ids] (from the selection: its curves, and a selected point as the origin); scale?: fixed|free (default fixed: the group keeps its size, 3 degrees of freedom; free: its proportions, one length dimension sets its size, 4); origin?: point id the group origin goes on (default the curves' bounding-box centre); name? (at most 200 characters); show_constraints?: bool (default false: while the group is closed, the constraints and dimensions it holds are hidden). The curves keep their shape relative to each other and move as one; a construction line is added as the group's axis, from its origin along sketch +X: place the group with a coincident on the origin and turn it with parallel or an angle on the axis. Nothing moves. The constraints wholly inside the curves are held (kept, not solved) until Ungroup. Refused: curves in another group, projected curves, text, offset outputs, pattern geometry. Returns group, axis, origin, held, dof",
  "shortcut": null,
  "tab": "SKETCH"
}
```

Native metadata comparison only; runtime compatibility is not verified.
