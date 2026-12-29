{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "note.update — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/registry-note.update.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/note.update.md)

## Registry fields

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` params ` | ` "note: id; text?: the new text; anchor?: [x,y,z] (move the anchor); hidden?: bool (show or hide) → note: id" ` | ` "note: id; text?: the new text; anchor?: [x,y,z] (move the anchor); hidden?: bool (show or hide); color?: red, orange, yellow, green, blue, purple, or default (no color) → note: id" ` |

Native metadata comparison only; runtime compatibility is not verified.
