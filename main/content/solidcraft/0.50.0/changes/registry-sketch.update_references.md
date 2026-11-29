{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.update_references — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-sketch.update_references.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.update_references.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "update",
  "id": "sketch.update_references",
  "label": "Update References",
  "panel": "",
  "params": "sketch?: id|name (default: every sketch with links); capture?: bool (first capture the uncaptured moves of the placements the links read); files?: bool (first update linked designs, one component at a time: a component whose file cannot be read keeps its bodies and is reported unavailable). Reads each link where its source is now, solves and stores the sketch, rebuilds what follows. Reports each link changed, unchanged, frozen or lost, and the features that failed (ok: false)",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
