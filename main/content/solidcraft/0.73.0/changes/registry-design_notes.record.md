{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "design_notes.record — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-design_notes.record.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/design_notes.record.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "drawing_note",
  "id": "design_notes.record",
  "label": "Save Notes",
  "panel": "",
  "params": "on?: bool (true: each Assistant turn that changes the design adds an entry to the design's notes: the time, the request, the features and parameters it changed; false: stop; neither: reads it) → on, entries: how many the design keeps. Saved with the design; off by default",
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
