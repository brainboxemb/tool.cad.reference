{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "move_drawing_sheet",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/move_drawing_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/move_drawing_sheet.json)

Sheets

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/move_drawing_sheet.json)

## Native command JSON Schema

Moves a sheet with its views and annotations to another place in its drawing (mitcad#3187); the other sheets keep their order around it. One undo step; the same place changes nothing. Result: drawing, sheet (its new place). Its reference: model\_reference \{"command": "move\_drawing\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "move_drawing_sheet" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` sheet ` | ` integer ` | Yes | The sheet moved, from 0 | minimum: ` 0 ` |
| ` to ` | ` integer ` | Yes | Its new place, from 0: the place it has after the move | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "move_drawing_sheet",
    "drawing": "D1",
    "sheet": 2,
    "to": 0
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves a sheet with its views and annotations to another place in its drawing (mitcad#3187); the other sheets keep their order around it. One undo step; the same place changes nothing. Result: drawing, sheet (its new place). Its reference: model_reference {\"command\": \"move_drawing_sheet\"}.",
  "examples": [
    {
      "cmd": "move_drawing_sheet",
      "drawing": "D1",
      "sheet": 2,
      "to": 0
    }
  ],
  "properties": {
    "cmd": {
      "const": "move_drawing_sheet"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "sheet": {
      "description": "The sheet moved, from 0",
      "minimum": 0,
      "type": "integer"
    },
    "to": {
      "description": "Its new place, from 0: the place it has after the move",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "sheet",
    "to"
  ],
  "title": "move_drawing_sheet",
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

Sheets

| Command | Fields | Result |
| --- | --- | --- |
| `move_drawing_sheet` | `drawing`, `sheet` (the sheet moved, from 0), `to` (its place after the move, from 0) | `drawing`, `sheet` (its new place); undo step `Move Sheet3 of Drawing1` |

## Sheets

A drawing's sheets are in an order of the user's, numbered from 0. The
order is the one the sheet tabs, the Drawings card's sheet rows, the
`drawing` and `drawings` queries, the title blocks' sheet numbers (`1/3`)
and `export_drawing` of all the sheets (the PDF's pages, the numbered SVG
and DXF files) follow. A sheet is added with `add_drawing_sheet`, changed
with `edit_drawing_sheet` and deleted with `delete_drawing_sheet`
([Drawings in the design](#drawings-in-the-design)); these commands move,
rename and copy whole sheets:

```json
{"cmd": "move_drawing_sheet", "drawing": "D1", "sheet": 2, "to": 0}
{"cmd": "renumber_drawing_sheets", "drawing": "D1"}
{"cmd": "duplicate_drawing_sheet", "drawing": "D1", "sheet": 0}
```

A cut sheet is neither duplicated, copied from nor pasted onto
([Copying and pasting drawing items](#copying-and-pasting-drawing-items)).

### Sheets > Moving a sheet

`move_drawing_sheet` moves the whole sheet: its views, annotations and
text notes, its size, template and title block; the other sheets keep
their order around it (moved from 2 to 0, the sheets 0 and 1 become 1
and 2). View and annotation ids are the drawing's, so nothing that refers
to them changes. The same place is no change and no undo step; a sheet
the drawing does not have (either field) is refused. Undo puts the sheet
back in one step, and the order is saved with the design. In the drawing
editor a sheet's tab is dragged along the bar to move it
(app/COMMANDS.md, "Moving a drawing sheet by its tab").
