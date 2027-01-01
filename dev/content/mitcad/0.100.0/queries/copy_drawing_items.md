{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "copy_drawing_items",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/copy_drawing_items.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/copy_drawing_items.json)

Copying and pasting drawing items

## Native reference text

Copying and pasting drawing items

| Query | Fields | Result |
| --- | --- | --- |
| `copy_drawing_items` | `drawing`, `sheet`, `views` (ids; may name linked views), `annotations` (ids); either may be left out | `drawing`, `sheet`, `items` (`views`, `linked`, `view_items`, `notes`, `sketch`, `anchor`) |

## Copying and pasting drawing items

| Command | Fields | Result |
| --- | --- | --- |
| `paste_drawing_items` | `drawing`, `sheet`, `items` (as `copy_drawing_items` gave them), `at` or `offset` (sheet mm; neither: in place), `from` (the drawing copied from, the copy's `drawing`; left out: this drawing), `other_design` (true: copied from another design; default false) | `drawing`, `sheet`, `views` (the new ids, the linked views' among them), `annotations` (the new ids); undo step `Paste 3 items into Drawing1` |

```json
{"query": "copy_drawing_items", "drawing": "D1", "sheet": 0, "views": [1, 2], "annotations": [7]}
{"cmd": "paste_drawing_items", "drawing": "D1", "sheet": 1, "items": {"notes": [{"id": 7, "text": "NOTE", "at": [60, 60]}], "anchor": [60, 60]}, "at": [200, 150]}
{"cmd": "paste_drawing_items", "drawing": "D2", "sheet": 0, "from": "D1", "items": {"notes": [{"id": 7, "text": "NOTE", "at": [60, 60]}], "anchor": [60, 60]}, "at": [200, 150]}
{"cmd": "paste_drawing_items", "drawing": "D1", "sheet": 0, "from": "D1", "other_design": true, "items": {"notes": [{"id": 7, "text": "NOTE", "at": [60, 60]}], "anchor": [60, 60]}}
```

**What is copied.** `copy_drawing_items` gives the selected items as the
design file keeps them: whole views (with their annotations, the lines,
arcs, texts and hatches drawn in them and their local sections), linked
views ([Linked drawing views](#linked-drawing-views)) under `linked`,
annotations and drawn items of views not copied (`view_items`, each with
its view's id), text notes (`notes`) and what is drawn on the sheet
(`sketch`), with `anchor`, the middle of their places (views' places,
tables' corners, notes' and drawn items' points). An id the sheet does not
have, or nothing at all, is refused.
