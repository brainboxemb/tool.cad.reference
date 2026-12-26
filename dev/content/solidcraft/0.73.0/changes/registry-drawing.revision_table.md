{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.revision_table — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.revision_table.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.revision_table.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` disabled_reason ` | ` "not supported yet (issue #4894)" ` | ` "open a drawing first (drawing.open, or drawing.create)" ` |
| ` params ` | See value pair 2 | See value pair 2 |
| ` planned ` | ` "4894" ` | **Not present** |
| ` ribbon ` | **Not present** | ` [{"group": "Tables", "in_menu": false, "label": "Revision Tbl.", "tab": "Parts & Tables"}] ` |

#### Value pair 2: ` params `

**0.61.0**

```json
""
```

**0.73.0**

```json
"sheet: id or name; first?: {revision?, description?, designer?, checker?, date?, hidden?}: when the drawing has no revision yet, its first row, added with the table (the revision, when not given, the drawing's first number) → as drawing.table.add with kind revision: the drawing's revision rows, at the sheet's bottom left. The ribbon's button gives the first row First Issue, today's date and Drawn the name last given. One undo step; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
