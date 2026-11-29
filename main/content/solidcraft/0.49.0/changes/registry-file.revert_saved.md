{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "file.revert_saved — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/registry-file.revert_saved.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/file.revert_saved.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "open",
  "id": "file.revert_saved",
  "label": "Revert to Saved",
  "panel": "",
  "params": "→ reads the active design again from the file it was opened or saved as, as File > Revert to Saved does, and answers as doc.open does. It never asks: unsaved changes are lost, and the history with them. A design with no file yet, and a file that is gone or unreadable, are refused and leave the design as it is",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
