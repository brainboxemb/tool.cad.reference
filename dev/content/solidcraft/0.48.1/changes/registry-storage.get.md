{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "storage.get — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-storage.get.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/storage.get.md)

[Current command](../commands/storage.get.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.45.0**

```json
"plugin?: plugin id (required outside a plugin's run; a plugin reads only its own), offset?: bytes, len?: 1..524288 → supplying offset or len reads the serialized main document in bounded parts: {plugin, data: base64 JSON bytes, offset (default 0), bytes: whole document size}, default len 524288; concatenate decoded parts before parsing JSON. Use parts for documents up to 16 MiB to stay within a plugin's 1 MiB result limit. Without offset or len: name, plugin_version, format (null: none), plugin_format, read_only, document (main JSON or null), blobs: [{name, cache, bytes}]"
```

**0.48.1**

```json
"plugin?: plugin id (required outside a plugin's run; a plugin reads only its own) → name, plugin_version, format (null: none), plugin_format, read_only, document (main JSON or null), blobs: [{name, cache, bytes}]. A plugin reads a document larger than its 1 MiB result, and its files' bytes, through the storage interface (get-document, get-blob), as bytes"
```

Native metadata comparison only; runtime compatibility is not verified.
