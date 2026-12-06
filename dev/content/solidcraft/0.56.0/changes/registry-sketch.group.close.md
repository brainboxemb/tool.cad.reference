{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.group.close — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-sketch.group.close.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.group.close.md)

## Native metadata

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_group",
  "id": "sketch.group.close",
  "label": "Close Group",
  "panel": "",
  "params": "group?: id (default the sketch's open group). Captures the open group's new shape into the same group, relative to its axis, which did not move: the curves drawn while it was open join it (`added`; text, projected curves, offset outputs and pattern geometry stay outside: `left_out`), and the constraints wholly inside it are held again. Constraints from outside onto its axis or its points stay as they are. A group left with no curve goes with its axis (`removed`). Returns group, held, added, left_out?, removed?, dof",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
