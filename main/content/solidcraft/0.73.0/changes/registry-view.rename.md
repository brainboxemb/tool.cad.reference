{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.rename — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-view.rename.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.rename.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "view: name, name" ` | ` "view: name, name (a new name view.apply reads as a standard view is warned about, as view.save)" ` |
| ` ribbon ` | **Not present** | ` [{"group": "Views", "in_menu": true, "label": "Rename Named View", "tab": "View"}] ` |

Native metadata comparison only; runtime compatibility is not verified.
