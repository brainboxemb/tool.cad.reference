{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "copy_drawing_items",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/copy_drawing_items.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/copy_drawing_items.json)

Duplicating drawing sheets and copying sheet items

## Native reference text

Duplicating drawing sheets and copying sheet items

| Command or query | Fields | Result |
| --- | --- | --- |
| query `copy_drawing_items` | `drawing`, `sheet`, `views`, `annotations` (ids; either may be left out) | `drawing`, `sheet`, `items` |

Pasting drawing items into another drawing or design

| Command or query | New fields | Result |
| --- | --- | --- |
| query `copy_drawing_items` | `views` may name linked views (mitcad#3661) | `items.linked`: the linked views copied |

## Duplicating drawing sheets and copying sheet items

```json
{"cmd": "duplicate_drawing_sheet", "drawing": "D1", "sheet": 0}
{"query": "copy_drawing_items", "drawing": "D1", "sheet": 0, "views": [1, 2], "annotations": [7]}
{"cmd": "paste_drawing_items", "drawing": "D1", "sheet": 1, "items": {"notes": [{"id": 7, "text": "NOTE", "at": [60, 60]}], "anchor": [60, 60]}, "at": [200, 150]}
```

`duplicate_drawing_sheet` inserts the copy right after the sheet, with
its size, orientation, projection, units, template, title block,
automatic annotations and hatching, and copies of its views, annotations,
text notes and lines at the same places. A sheet named `Sheet` and digits
gives the copy the first free `Sheet<n>`; another name gives
`<name> Copy` (`<name> Copy 2`, … when taken).

`copy_drawing_items` gives the selected items as the design file keeps
them: whole views (with their annotations, the lines, arcs, texts and
hatches drawn in them and their local sections), annotations and drawn
items of views not copied (`view_items`, each with its view's id), text
notes (`notes`) and what is drawn on the sheet (`sketch`), with `anchor`,
the middle of their places (views' places, tables' corners, notes' and
drawn items' points). An id the sheet does not have, or nothing at all,
is refused.

## Pasting drawing items into another drawing or design

GitHub mitcad/Mitcad#1251: what `copy_drawing_items` gave (section
"Duplicating drawing sheets and copying sheet items") is pasted onto a
sheet of another drawing too, and views of linked designs' drawings are
copied with the rest.
