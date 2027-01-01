{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_drawing_view",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_drawing_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_drawing_view.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_drawing_view.json)

## Native command JSON Schema

Deletes a view with the views that come from it (on a cut sheet: a part; a view of a linked design's drawing alone, its design untouched). Result: drawing, deleted (the views' ids). Its reference: model\_reference \{"command": "delete\_drawing\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_drawing_view" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_drawing_view",
    "drawing": "D1",
    "view": 3
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a view with the views that come from it (on a cut sheet: a part; a view of a linked design's drawing alone, its design untouched). Result: drawing, deleted (the views' ids). Its reference: model_reference {\"command\": \"delete_drawing_view\"}.",
  "examples": [
    {
      "cmd": "delete_drawing_view",
      "drawing": "D1",
      "view": 3
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_drawing_view"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "view": {
      "description": "The view by its id in the drawing (the drawing query lists them)",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "view"
  ],
  "title": "delete_drawing_view",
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

Drawings in the design

| Command | Fields | Result |
|---|---|---|
| `delete_drawing_view` | `drawing`, `view`; on a cut sheet a part; a linked drawing view alone, its design untouched | `drawing`, `deleted`: the view and the views that come from it; undo step `Delete view 3 of Drawing1` |

## Drawings in the design

On a cut sheet ([Cut sheets](manufacturing.md#cut-sheets)) the generic
commands work on its parts as on views: `edit_drawing_view` with `place`,
`move` or `rotation` (any other field is refused), `delete_drawing_view`,
`edit_drawing` (its name) and `delete_drawing`; `add_drawing_view` is
refused. `export_drawing` with the cut sheet as `drawing` writes it as
`export_cut_sheet` does, without labels.

## Views

`delete_drawing_view` deletes the view and the views that come from it, on
whichever sheets they are (`deleted`: their ids; undo step `Delete view 3 of Drawing1`).

### Views > Linked drawing views

`edit_drawing_view` of a linked view takes `place`, `move`, `scale`
(`"parent"`: its own drawing's) and `hidden`; any other field is refused
("view N is a view of a linked design's drawing: it is moved, scaled,
hidden or deleted here, and edited in its own drawing").
`delete_drawing_view` deletes it alone. Neither touches the linked
design.

## Views moved to another sheet

A label typed by hand stays as typed, but for that zone after it. While the
sheets differ, `aligned` and `inherit_breaks` are kept but do nothing; they
hold again when the view is back on its parent's sheet. `delete_drawing_view` deletes the views made
from the view on every sheet, and `delete_drawing_sheet` those made from its
views. `duplicate_drawing_sheet` copies a view whose parent is on another
sheet with the same parent, and `paste_drawing_items` pastes one without its
parent; a view beside its parent is still pasted with it only.

### Cut sheets > Cut sheet parts

The generic drawing commands work on a cut sheet's parts as on views:
`edit_drawing_view` with `place`, `move` or `rotation` (any other field
is refused), `delete_drawing_view`, `edit_drawing` (its name),
`delete_drawing`; `add_drawing_view` is refused. `export_drawing` with
the cut sheet as `drawing` writes it as `export_cut_sheet` does, without
labels.
