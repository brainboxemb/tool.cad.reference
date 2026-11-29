{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "body.remove_history — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/registry-body.remove_history.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/body.remove_history.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "body",
  "id": "body.remove_history",
  "label": "Remove History",
  "panel": "",
  "params": "body: its name → feature, name: the base feature that now holds the body's B-rep; removed: [the features that went: those that built only this body, and the sketches only they used]; kept: [features that built this body and also build or change other bodies, so they stay]; remove?: the Remove feature added before the base when kept features still build the body; faces, edges, vertices, volume_before, volume_after: the body before and after; broken: [{feature, error}] (features that worked and now fail); notes?: [references to the body's faces that could not move to the base feature's]. One undo step; refused, with why, when nothing can be removed",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
