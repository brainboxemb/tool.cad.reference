{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "frame.end_plate.split — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-frame.end_plate.split.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.end_plate.split.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "end_plate",
  "id": "frame.end_plate.split",
  "label": "Split Endplate Connector",
  "panel": "",
  "params": "feature: id|name of an Endplate Connector, ends: [number] (1–256; some of its ends, not all) → feature, mark, would_fail: [feature names] (those the moved plates' old names broke): a new Endplate Connector with the next free mark, a copy of the type and those ends, which leave the original; their plates take the new mark",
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
