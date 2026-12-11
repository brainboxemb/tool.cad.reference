{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.dimension_tolerance — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-sketch.dimension_tolerance.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.dimension_tolerance.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "sketch.dimension_tolerance",
  "label": "Dimension Tolerance",
  "panel": "",
  "params": "sketch?: id|name (default active); dimension: constraint id or parameter name; tolerance?: {plus, minus} | {upper, lower} (design units, degrees for an angle) | {fit: \"H7\"} | null (none); role?: normal|auxiliary|exact; count?: 2..10000 | null → the tolerance as saved (mm or radians), role, count, changed. Sets a dimension's tolerance without typing its value again (RFC 0025). One undo step",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
