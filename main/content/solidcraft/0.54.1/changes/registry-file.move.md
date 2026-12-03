{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.move — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-file.move.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/file.move.md)

[Current command](../commands/file.move.md)

## Registry fields

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` params ` | ` "path, destination; also renames; refuses the current design or its linked files; never replaces an existing file" ` | ` "path, destination; also renames; refuses the current design or its linked files; never replaces an existing file → {path, destination, warnings?}: warnings reports an incomplete link check" ` |

Native metadata comparison only; runtime compatibility is not verified.
