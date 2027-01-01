{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "browser.see_through — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-browser.see_through.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/browser.see_through.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "style_translucent",
  "id": "browser.see_through",
  "label": "Toggle See-Through",
  "panel": "",
  "params": "bodies?: [body names] and/or paths?: [[occurrence ids]]; without either, the selection: the selected components' placements and the selected bodies, also those of the selected faces, edges and vertices (nothing selected is an error). Draws what is opaque of them at 40%, as browser.opacity does; when all of them are see-through already, puts them back to 100%, with the placements above that made them so. → percent: what was set, 40 or 100; changed: how many bodies and placements it was set for",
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
