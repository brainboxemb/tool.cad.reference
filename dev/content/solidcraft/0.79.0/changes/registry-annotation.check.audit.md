{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.check.audit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-annotation.check.audit.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.check.audit.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "annotation.check.audit",
  "label": "Find Missing Annotation Checks",
  "panel": "",
  "params": "catalog: {scope, obligations}, report: {scope, checks}. Both scopes name the same document, plane, edition and catalog_version. Match by rule and dimension, frame or datum ID on that model plane. Returns one row per obligation, counts and unmapped checks. A waiver never counts as a check. Read-only. No standards certification is implied.",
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
