{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.auto_center_mark.defaults — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.auto_center_mark.defaults.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.auto_center_mark.defaults.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.auto_center_mark.defaults",
  "label": "Set Automatic Center Mark Defaults",
  "panel": "",
  "params": "new_views?: bool, whether new views start with automatic centre marks (a base view on, a view made from another as its parent has them); kinds?: as drawing.auto_center_mark.set's, the kinds a view follows when neither it nor a parent sets its own. Those left out keep their values → {new_views, kinds, own, changed}. One undo step; back at the default the drawing saves no rule.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
