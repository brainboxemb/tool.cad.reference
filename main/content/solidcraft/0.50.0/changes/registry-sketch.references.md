{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.references — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-sketch.references.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.references.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "sketch.references",
  "label": "Sketch References",
  "panel": "",
  "params": "sketch?: id|name (default: the active sketch, else every sketch with links). Each link: its source, the occurrence placement it reads (path and name) and the placement of the sketch's component it was made in, its curves and points, hidden, frozen and status: current; stale (shown where the source is now, but stored where it was: editing the sketch or Update References stores it); pending (a placement it reads has an uncaptured move, which it follows once captured); frozen; lost (with the reason; it keeps its last geometry)",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
