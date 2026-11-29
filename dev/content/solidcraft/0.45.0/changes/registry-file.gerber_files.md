{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.gerber_files — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-file.gerber_files.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/file.gerber_files.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "file.gerber_files",
  "label": "PCB Files",
  "panel": "",
  "params": "path: a board's files as one: a zip, a folder, or any file in the board's folder → {source, files: [{name, role: outline | drill | top_copper | bottom_copper | top_mask | bottom_mask | top_silk | bottom_silk | other}], thickness?: mm, finish?: hasl | enig, name, warnings}: what file.insert_gerber with this `set` would use; nothing changes",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
