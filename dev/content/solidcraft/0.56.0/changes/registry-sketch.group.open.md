{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.group.open — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-sketch.group.open.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.group.open.md)

## Native metadata

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_group",
  "id": "sketch.group.open",
  "label": "Edit Group Contents",
  "panel": "",
  "params": "group: id. Opens the group to edit its curves in place, without ungrouping it: the group stays where it is (its axis, and everything outside the group, is held where it is while it is open), the constraints it held drive again (those that no longer hold where the geometry is, as after a turn or a resize, are removed: `dropped`), and its curves can be trimmed, filleted, dimensioned, dragged one by one, deleted, and drawn to. One group is open at a time: another open group is closed first (`closed`). Finishing the sketch closes it. Returns group, restored, dropped, closed?",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
