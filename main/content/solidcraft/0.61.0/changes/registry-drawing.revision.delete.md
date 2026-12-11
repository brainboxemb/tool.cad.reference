{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.revision.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-drawing.revision.delete.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.revision.delete.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | ` "row: a row's id → {row, rows, next, tags_lost?: the revision tags bound to it, which keep the revision they showed}. Its revision is not given out again. One undo step." ` | ` "row: a row's id → {row, rows, next, tags_lost?: the revision tags bound to it, which keep the revision they showed}. A revision that was issued is not given out again; one that never was can be. One undo step." ` |

Native metadata comparison only; runtime compatibility is not verified.
