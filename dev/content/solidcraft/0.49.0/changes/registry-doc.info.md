{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "doc.info — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/registry-doc.info.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/doc.info.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "doc.info",
  "label": "Design File Info",
  "panel": "",
  "params": "→ path (the design's file; null until it is first saved), read_only (a save to its own file is refused), unsaved (changes its file does not hold, as document.inspect's dirty), disk ({len, modified_ns}: size in bytes and modification time in nanoseconds since the Unix epoch as a decimal string, when it was opened or last saved; null without a file, in the browser, or when they could not be read), document_id (as document.revision). In a plugin run: the design the run started on, as it was before the run. Read-only",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
