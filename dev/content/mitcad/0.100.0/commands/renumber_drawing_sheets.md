{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "renumber_drawing_sheets",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/renumber_drawing_sheets.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/renumber_drawing_sheets.json)

Sheets

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/renumber_drawing_sheets.json)

## Native command JSON Schema

Renames each sheet named Sheet and digits to Sheet and its place in the drawing, from 1; other names stay and their places count. One undo step; none when every default name already matches. Result: drawing, renamed (how many names changed). Its reference: model\_reference \{"command": "renumber\_drawing\_sheets"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "renumber_drawing_sheets" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "renumber_drawing_sheets",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames each sheet named Sheet and digits to Sheet and its place in the drawing, from 1; other names stay and their places count. One undo step; none when every default name already matches. Result: drawing, renamed (how many names changed). Its reference: model_reference {\"command\": \"renumber_drawing_sheets\"}.",
  "examples": [
    {
      "cmd": "renumber_drawing_sheets",
      "drawing": "D1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "renumber_drawing_sheets"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "renumber_drawing_sheets",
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
| `renumber_drawing_sheets` | `drawing` | `drawing`, `renamed` (how many names changed); undo step `Renumber Sheets of Drawing1` |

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

### Sheets > Renumbering sheets

A default sheet name is `Sheet` followed by digits only (`Sheet3`,
`Sheet12`); after sheets are moved such names may not follow the order
(`Sheet3`, `Sheet1`, `Sheet2`). `renumber_drawing_sheets` renames each
sheet with a default name `Sheet<n>`, `n` its place in the drawing from
1; a sheet with any other name keeps it, and its place still counts
(`Sheet4`, `Assembly`, `Sheet1` become `Sheet1`, `Assembly`, `Sheet3`).
Only names change: the order, the views, annotations, notes, templates
and title blocks stay, and the title blocks' sheet numbers, which follow
the places, are the same. One undo step; when every default name already
matches, `renamed` is 0 and there is no change and no undo step. A
drawing that is not there is refused. In the drawing editor:
app/COMMANDS.md, "Renumber Sheets".
