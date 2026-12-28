{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "document.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-document.inspect.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/document.inspect.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"measure?: bool (include body measurements); sketch_counts?: bool (each sketch also gives its plane and its number of points and constraints); history?: bool (also undo_history and redo_history: the labels of the steps edit.undo and edit.redo would take, next first, with how many commands each takes back; nothing is undone); timeline?: true (default) | \"summary\" (each feature as id, name, type, with error, warning, suppressed and rolled_back only when set) | false (left out); bodies?: true (default) | \"names\" (only the body names, nothing measured) | false (left out); limit?: integer (>=1, at most this many entries in bodies and in timeline; adds bodies_total, bodies_truncated, timeline_total, timeline_truncated, offset and truncated); offset?: integer (>=0, skip this many entries first in bodies and in timeline)"
```

**0.75.0**

```json
"measure?: bool (include body measurements); sketch_counts?: bool (each sketch also gives its plane and its number of points and constraints); history?: bool (also undo_history and redo_history: the labels of the steps edit.undo and edit.redo would take, next first, with how many commands each takes back; nothing is undone); timeline?: true (default) | \"summary\" (each feature as id, name, type, with error, warning, suppressed and rolled_back only when set) | false (left out); bodies?: true (default; each body with visible, false when it is hidden itself, by a placement above it, by its Browser folder or by an Isolate) | \"names\" (only the body names, nothing measured) | false (left out); limit?: integer (>=1, at most this many entries in bodies and in timeline; adds bodies_total, bodies_truncated, timeline_total, timeline_truncated, offset and truncated); offset?: integer (>=0, skip this many entries first in bodies and in timeline)"
```

Native metadata comparison only; runtime compatibility is not verified.
