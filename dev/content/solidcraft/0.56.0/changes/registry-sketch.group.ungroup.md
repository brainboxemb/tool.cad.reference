{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.group.ungroup — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-sketch.group.ungroup.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.group.ungroup.md)

## Native metadata

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_group",
  "id": "sketch.group.ungroup",
  "label": "Ungroup",
  "panel": "",
  "params": "group: id. Turns the group back into plain geometry, its axis staying as a plain construction line. Its held constraints that hold where the geometry is now drive again (a free group's dimensions that are plain numbers scale with it first); the others (a turned group's horizontals, a resized group's dimensions driven by parameters) are removed. Returns curves (the former members), restored and dropped (constraint ids)",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
