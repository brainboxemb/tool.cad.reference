{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "file.save_all — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-file.save_all.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/file.save_all.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "save",
  "id": "file.save_all",
  "label": "Save All",
  "panel": "",
  "params": "no parameters → {saved, skipped, saved_count, skipped_count}: saves every open design tab that has unsaved changes and a writable file path, without prompting for untitled tabs or overwriting read-only or externally changed files; clean tabs are ignored and ineligible dirty tabs are reported in `skipped`",
  "shortcut": "Ctrl+Alt+S",
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
