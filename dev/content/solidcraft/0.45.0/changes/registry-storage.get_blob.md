{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "storage.get_blob — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-storage.get_blob.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/storage.get_blob.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "storage.get_blob",
  "label": "Read Plugin File",
  "panel": "",
  "params": "plugin?: plugin id (required outside a plugin's run), name, offset?: bytes (default 0), len?: 1..524288 (default 524288) → data: base64 bytes from offset, bytes: the file's size",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
