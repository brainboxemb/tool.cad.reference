{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "storage.put_blob — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-storage.put_blob.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/storage.put_blob.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "storage.put_blob",
  "label": "Write Plugin File",
  "panel": "",
  "params": "name: plain relative path, data: base64 bytes, cache?: bool (a file the plugin can make again), append?: bool (add to the end) → writes one of the running plugin's files in the design (256 MiB in all); only from a plugin's own run; one undoable edit",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
