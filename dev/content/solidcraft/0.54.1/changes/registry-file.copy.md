{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.copy — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-file.copy.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/file.copy.md)

[Current command](../commands/file.copy.md)

## Registry fields

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` params ` | ` "path, destination; copies the saved design without replacing an existing file; rebases linked designs" ` | ` "path, destination; copies the saved design without replacing an existing file; rebases linked designs → {path, destination, warnings?}: warnings reports an incomplete link check" ` |

Native metadata comparison only; runtime compatibility is not verified.
