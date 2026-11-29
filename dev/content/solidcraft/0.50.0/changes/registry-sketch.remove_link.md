{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.remove_link — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-sketch.remove_link.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.remove_link.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "sketch.remove_link",
  "label": "Remove Projection",
  "panel": "",
  "params": "link?: id | links?: [ids] | entities?: [curve or point ids]; sketch?: id|name (default: the active sketch). Removes whole links: their curves, points and 3D curves, and the constraints and dimensions on them (Break Link keeps the geometry instead)",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
