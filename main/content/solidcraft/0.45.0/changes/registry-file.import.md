{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.import — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-file.import.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/file.import.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "file.import",
  "label": "Import with Plugin",
  "panel": "",
  "params": "path, format?: installed importer plugin_id.entry (default: the one claiming the file's extension; see plugin.list importers), options?: the importer's declared options, named?: bool (refusals name the missing grant and how to approve it); opens the file as a new, unsaved design made by the importer plugin and returns its loss_report; never opens a dialog",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
