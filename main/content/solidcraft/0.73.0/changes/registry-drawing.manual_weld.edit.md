{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.manual_weld.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.manual_weld.edit.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.manual_weld.edit.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.manual_weld.edit",
  "label": "Edit Manual Weld Symbol",
  "panel": "",
  "params": "weld: id; set: {controls?, at?, weld?, system_b?}; dry_run? → what changed. Editing weld, system_b or at succeeds even if the model reference is lost; changing controls requires a live reference. One undo step if changed.",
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
