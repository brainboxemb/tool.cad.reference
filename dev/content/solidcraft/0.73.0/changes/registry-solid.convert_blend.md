{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.convert_blend — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-solid.convert_blend.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.convert_blend.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "fillet",
  "id": "solid.convert_blend",
  "label": "Convert Fillet / Chamfer",
  "panel": "",
  "params": "feature: id|name, target?: fillet|chamfer (default: the opposite blend type) → feature, name, from, to, recomputed, restored, failing?: converts a Fillet to a Chamfer or a Chamfer to a Fillet in place on the timeline, keeping its position, id, name, edges, body, tangent_chain and size expression(s); refuses features that do not map one-to-one",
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
