{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "storage.get — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-storage.get.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/storage.get.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "storage.get",
  "label": "Read Plugin Data",
  "panel": "",
  "params": "plugin?: plugin id (required outside a plugin's run; a plugin reads only its own), offset?: bytes, len?: 1..524288 → supplying offset or len reads the serialized main document in bounded parts: {plugin, data: base64 JSON bytes, offset (default 0), bytes: whole document size}, default len 524288; concatenate decoded parts before parsing JSON. Use parts for documents up to 16 MiB to stay within a plugin's 1 MiB result limit. Without offset or len: name, plugin_version, format (null: none), plugin_format, read_only, document (main JSON or null), blobs: [{name, cache, bytes}]",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
