{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "drawing.auto_center_mark.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-drawing.auto_center_mark.inspect.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.auto_center_mark.inspect.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.auto_center_mark.inspect",
  "label": "Inspect Automatic Center Marks",
  "panel": "",
  "params": "view: id → {view, enabled, exclusions: [{reference, status, why?, exact, candidates?}], changed, reason?}: the saved exclusions and their reference statuses, and, when automatic marks are on, why the current model cannot be scanned for them. Both are read from the model and the view's settings as they are now. A deferred drawing's sheet keeps showing the marks and failures it last drew until drawing.update, and drawing.scene lists that view in out_of_date meanwhile.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
