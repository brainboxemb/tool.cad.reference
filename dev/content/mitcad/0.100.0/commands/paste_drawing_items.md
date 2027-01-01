{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "paste_drawing_items",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/paste_drawing_items.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/paste_drawing_items.json)

Copying and pasting drawing items

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/paste_drawing_items.json)

## Native command JSON Schema

Pastes the items a copy\_drawing\_items query gave onto a sheet of a drawing, each with a fresh id: moved by offset, or with their anchor at at; in place when neither is given. A view needs its parent view and an annotation its view, copied with it or (in the drawing copied from) on that sheet. From another design only text notes and lines not attached to the model. Not on a cut sheet. One undo step. Result: drawing, sheet, views and annotations (the new ids). Its reference: model\_reference \{"command": "paste\_drawing\_items"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "paste_drawing_items" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` items ` | ` object ` | Yes | The items as copy\_drawing\_items gave them: views, linked, view\_items, notes, sketch and anchor |  |
| ` sheet ` | ` integer ` | Yes | The sheet pasted onto, from 0 | minimum: ` 0 ` |
| ` at ` | ` array ` of (` number `) | No | Where the group's anchor goes: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` from ` | ` string ` | No | The drawing copied from, as the copy's drawing; default this drawing |  |
| ` offset ` | ` array ` of (` number `) | No | Instead of at: how far the group moves from where it was: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` other_design ` | ` boolean ` | No | The items were copied from another design | default: ` false ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` offset `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      200,
      150
    ],
    "cmd": "paste_drawing_items",
    "drawing": "D1",
    "items": {
      "anchor": [
        60,
        60
      ],
      "notes": [
        {
          "at": [
            60,
            60
          ],
          "id": 7,
          "text": "NOTE"
        }
      ]
    },
    "sheet": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Pastes the items a copy_drawing_items query gave onto a sheet of a drawing, each with a fresh id: moved by offset, or with their anchor at at; in place when neither is given. A view needs its parent view and an annotation its view, copied with it or (in the drawing copied from) on that sheet. From another design only text notes and lines not attached to the model. Not on a cut sheet. One undo step. Result: drawing, sheet, views and annotations (the new ids). Its reference: model_reference {\"command\": \"paste_drawing_items\"}.",
  "examples": [
    {
      "at": [
        200,
        150
      ],
      "cmd": "paste_drawing_items",
      "drawing": "D1",
      "items": {
        "anchor": [
          60,
          60
        ],
        "notes": [
          {
            "at": [
              60,
              60
            ],
            "id": 7,
            "text": "NOTE"
          }
        ]
      },
      "sheet": 1
    }
  ],
  "properties": {
    "at": {
      "description": "Where the group's anchor goes: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "paste_drawing_items"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "from": {
      "description": "The drawing copied from, as the copy's drawing; default this drawing",
      "type": "string"
    },
    "items": {
      "description": "The items as copy_drawing_items gave them: views, linked, view_items, notes, sketch and anchor",
      "type": "object"
    },
    "offset": {
      "description": "Instead of at: how far the group moves from where it was: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "other_design": {
      "default": false,
      "description": "The items were copied from another design",
      "type": "boolean"
    },
    "sheet": {
      "description": "The sheet pasted onto, from 0",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "sheet",
    "items"
  ],
  "title": "paste_drawing_items",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Copying and pasting drawing items

| Command | Fields | Result |
| --- | --- | --- |
| `paste_drawing_items` | `drawing`, `sheet`, `items` (as `copy_drawing_items` gave them), `at` or `offset` (sheet mm; neither: in place), `from` (the drawing copied from, the copy's `drawing`; left out: this drawing), `other_design` (true: copied from another design; default false) | `drawing`, `sheet`, `views` (the new ids, the linked views' among them), `annotations` (the new ids); undo step `Paste 3 items into Drawing1` |

## Copying and pasting drawing items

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

**Pasting.** `paste_drawing_items` adds the copies with fresh ids, moved
by `offset` or by `at` less `anchor`; annotations on a view and what is
drawn in it keep their place on their view, tables and what is on the
sheet move. What refers to an item copied with it follows the copy: a
projected, section or detail view's parent, a pick's center pattern or
centerline, a local section's lines. Model references stay, so the copies
follow the design as the originals do. A copied section's or detail's
letter becomes the drawing's next free one, and a copied datum label's
letter the design's next free datum letter, the frames copied with it
referring to the new one. A linked view pastes as a view does: a fresh id
of the drawing's views, moved with the group, the same source design,
drawing, view and scale. Within one drawing, a view whose parent view, or
an annotation whose view, is neither copied with it nor on the sheet
pasted on is refused in words, the drawing unchanged. A cut sheet is
neither copied from nor pasted onto.

## Views moved to another sheet

A label typed by hand stays as typed, but for that zone after it. While the
sheets differ, `aligned` and `inherit_breaks` are kept but do nothing; they
hold again when the view is back on its parent's sheet. `delete_drawing_view` deletes the views made
from the view on every sheet, and `delete_drawing_sheet` those made from its
views. `duplicate_drawing_sheet` copies a view whose parent is on another
sheet with the same parent, and `paste_drawing_items` pastes one without its
parent; a view beside its parent is still pasted with it only.
