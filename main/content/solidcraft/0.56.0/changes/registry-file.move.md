{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "file.move — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-file.move.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/file.move.md)

[Current command](../commands/file.move.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"path, destination; also renames; refuses the current design or its linked files; never replaces an existing file → {path, destination, warnings?}: warnings reports an incomplete link check"
```

**0.56.0**

```json
"path, destination; also renames; refuses the current design or its linked files; never replaces an existing file → {path, destination, warnings?}: warnings names each design in the file's old folder, or the folder above it, whose link to the file is now missing, and reports an incomplete link check"
```

Native metadata comparison only; runtime compatibility is not verified.
