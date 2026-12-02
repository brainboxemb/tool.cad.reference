{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "file.locks — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-file.locks.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/file.locks.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "file.locks",
  "label": "Design File Locks",
  "panel": "",
  "params": "folder: path (the lock files directly in it, not in subfolders); prune_stale?: bool (default false; true deletes the stale locks only, never a live one or one that can't be judged) → locks: [{path, design, status: live|stale|unknown, reason? (expired|dead_process|recycled_pid), note?, owner?: {host, user, app, pid, exe?, started?, opened, refreshed}, pruned?, prune_error?}], truncated?, pruned? (a count, with prune_stale)",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
