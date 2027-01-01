{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_drawing_sheet",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_drawing_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_drawing_sheet.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_drawing_sheet.json)

## Native command JSON Schema

Deletes a sheet with its views; a drawing keeps one sheet at least. Result: drawing. Its reference: model\_reference \{"command": "delete\_drawing\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_drawing_sheet" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` sheet ` | ` integer ` | Yes | The sheet, from 0 | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_drawing_sheet",
    "drawing": "D1",
    "sheet": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a sheet with its views; a drawing keeps one sheet at least. Result: drawing. Its reference: model_reference {\"command\": \"delete_drawing_sheet\"}.",
  "examples": [
    {
      "cmd": "delete_drawing_sheet",
      "drawing": "D1",
      "sheet": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_drawing_sheet"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "sheet": {
      "description": "The sheet, from 0",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "sheet"
  ],
  "title": "delete_drawing_sheet",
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
| `delete_drawing_sheet` | `drawing`, `sheet`; refused for a drawing's last sheet | `drawing`, and `deleted`: the views on other sheets that came from the sheet's views and go with them, left out when there are none; undo step `Delete Sheet2 of Drawing1` |

## Sheets

A drawing's sheets are in an order of the user's, numbered from 0. The
order is the one the sheet tabs, the Drawings card's sheet rows, the
`drawing` and `drawings` queries, the title blocks' sheet numbers (`1/3`)
and `export_drawing` of all the sheets (the PDF's pages, the numbered SVG
and DXF files) follow. A sheet is added with `add_drawing_sheet`, changed
with `edit_drawing_sheet` and deleted with `delete_drawing_sheet`
([Drawings in the design](#drawings-in-the-design)); these commands move,
rename and copy whole sheets:

| Command | Fields | Result |
| --- | --- | --- |
| `move_drawing_sheet` | `drawing`, `sheet` (the sheet moved, from 0), `to` (its place after the move, from 0) | `drawing`, `sheet` (its new place); undo step `Move Sheet3 of Drawing1` |
| `renumber_drawing_sheets` | `drawing` | `drawing`, `renamed` (how many names changed); undo step `Renumber Sheets of Drawing1` |
| `duplicate_drawing_sheet` | `drawing`, `sheet` | `drawing`, `sheet` (the copy's place), `name`; undo step `Duplicate Sheet1 of Drawing1` |

```json
{"cmd": "move_drawing_sheet", "drawing": "D1", "sheet": 2, "to": 0}
{"cmd": "renumber_drawing_sheets", "drawing": "D1"}
{"cmd": "duplicate_drawing_sheet", "drawing": "D1", "sheet": 0}
```

## Views moved to another sheet

A label typed by hand stays as typed, but for that zone after it. While the
sheets differ, `aligned` and `inherit_breaks` are kept but do nothing; they
hold again when the view is back on its parent's sheet. `delete_drawing_view` deletes the views made
from the view on every sheet, and `delete_drawing_sheet` those made from its
views. `duplicate_drawing_sheet` copies a view whose parent is on another
sheet with the same parent, and `paste_drawing_items` pastes one without its
parent; a view beside its parent is still pasted with it only.
