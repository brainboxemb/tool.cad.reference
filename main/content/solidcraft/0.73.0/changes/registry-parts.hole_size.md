{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parts.hole_size — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-parts.hole_size.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/parts.hole_size.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "fastener",
  "id": "parts.hole_size",
  "label": "Size for a Hole",
  "panel": "",
  "params": "family: as parts.library lists it; picks: [{type: face|edge, body, index, point}] on a hole's bore wall or rim (the first is answered) → diameter (mm), size? (the size parts.insert makes for that hole: the screw the hole is tapped for, else the largest that fits it), thread? (the thread the hole's own feature taps it with)",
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
