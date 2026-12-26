{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.revision — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.revision.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.revision.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` disabled_reason ` | ` "not supported yet (issue #4894)" ` | ` "open a drawing first (drawing.open, or drawing.create)" ` |
| ` params ` | ` "" ` | ` "as drawing.revision.add: set?: {revision?, description?, designer?, checker?, date?, hidden?} → {row, rows, next}. The ribbon's button opens a window for the row's texts (the date today, Drawn the name last given there). One undo step." ` |
| ` planned ` | ` "4894" ` | **Not present** |
| ` ribbon ` | **Not present** | ` [{"group": "Revision", "in_menu": false, "label": "Add Revision", "tab": "Review"}] ` |

Native metadata comparison only; runtime compatibility is not verified.
