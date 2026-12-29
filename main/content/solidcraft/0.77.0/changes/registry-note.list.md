{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "note.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/registry-note.list.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/note.list.md)

## Registry fields

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` params ` | ` "→ notes: [{id, anchor: [x,y,z], text, hidden, component, plane?}] in creation order" ` | ` "→ notes: [{id, anchor: [x,y,z], text, hidden, component, plane?, color?}] in creation order" ` |

Native metadata comparison only; runtime compatibility is not verified.
