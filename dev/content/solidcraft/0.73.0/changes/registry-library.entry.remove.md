{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.entry.remove — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-library.entry.remove.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.entry.remove.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "library.entry.remove",
  "label": "Remove Library Entry",
  "panel": "",
  "params": "entry: id, revision: the one read; its file moves to the library's .removed folder, never deleted; refused when the file changed since",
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
