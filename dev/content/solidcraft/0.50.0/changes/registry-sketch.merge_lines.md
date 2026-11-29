{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.merge_lines — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-sketch.merge_lines.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.merge_lines.md)

## Native metadata

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "merge_lines",
  "id": "sketch.merge_lines",
  "label": "Merge Lines",
  "panel": "MODIFY",
  "params": "curves: [line ids] (at least two, joined end to end on one straight line). The first keeps its id and runs from one outer end of the run to the other; the others go. Direction relations of the pieces move onto it, their lengths go, and a point between pieces that another curve or a constraint uses stays on it. Frame Members built on the sketch name it in place of the lines that went, and Rotate steps on those lines turn it. Returns line: the merged line's id, removed: [ids], frames: [Frame Members and Rotate steps changed]. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "shortcut": null,
  "tab": "SKETCH"
}
```

Native metadata comparison only; runtime compatibility is not verified.
