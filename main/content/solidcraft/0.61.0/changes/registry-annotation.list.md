{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-annotation.list.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.list.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "annotation.list",
  "label": "List Annotations",
  "panel": "",
  "params": "component?: id; plane?: id; kind?: frame|datum|dimension → items: [{kind, id, plane, component, record, text, references: [{kind: face|edge, body, name, path}], status, attention, frames}]: every frame, datum and plane dimension, with the faces and edges it references by persistent name. Read-only.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
