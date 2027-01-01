{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.datum_system.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-annotation.datum_system.list.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.datum_system.list.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "annotation.datum_system.list",
  "label": "List Model Datum Systems",
  "panel": "",
  "params": "component?: id (default all) → systems: [{component, datums, frames}] in use on the model. Each datum reference gives letters, material (none|maximum|least), status and the datum id when resolved, in the frame's order. unresolved lists each frame with missing or ambiguous letters separately. Read-only.",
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
