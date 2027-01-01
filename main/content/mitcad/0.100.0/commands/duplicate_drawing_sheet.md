{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "duplicate_drawing_sheet",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/duplicate_drawing_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/duplicate_drawing_sheet.json)

Sheets

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/duplicate_drawing_sheet.json)

## Native command JSON Schema

Adds a copy of a sheet right after it: its setup and copies of its views, annotations, text notes and lines at the same places, each with a fresh id; a copied section's, detail's or datum label's letter is the next free one. Named the next free Sheet\<n\>, or \<name\> Copy for a sheet with a name of its own. Not on a cut sheet. One undo step. Result: drawing, sheet (the copy's place), name. Its reference: model\_reference \{"command": "duplicate\_drawing\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "duplicate_drawing_sheet" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` sheet ` | ` integer ` | Yes | The sheet duplicated, from 0 | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "duplicate_drawing_sheet",
    "drawing": "D1",
    "sheet": 0
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a copy of a sheet right after it: its setup and copies of its views, annotations, text notes and lines at the same places, each with a fresh id; a copied section's, detail's or datum label's letter is the next free one. Named the next free Sheet<n>, or <name> Copy for a sheet with a name of its own. Not on a cut sheet. One undo step. Result: drawing, sheet (the copy's place), name. Its reference: model_reference {\"command\": \"duplicate_drawing_sheet\"}.",
  "examples": [
    {
      "cmd": "duplicate_drawing_sheet",
      "drawing": "D1",
      "sheet": 0
    }
  ],
  "properties": {
    "cmd": {
      "const": "duplicate_drawing_sheet"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "sheet": {
      "description": "The sheet duplicated, from 0",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "sheet"
  ],
  "title": "duplicate_drawing_sheet",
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
| `duplicate_drawing_sheet` | `drawing`, `sheet` | `drawing`, `sheet` (the copy's place), `name`; undo step `Duplicate Sheet1 of Drawing1` |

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

### Sheets > Duplicating a sheet

`duplicate_drawing_sheet` inserts the copy right after the sheet, with
its size, orientation, projection, units, template, title block,
automatic annotations and hatching, and copies of its views, annotations,
text notes and lines at the same places, with fresh ids and letters as a
paste gives them ([Copying and pasting drawing
items](#copying-and-pasting-drawing-items)). A sheet named `Sheet` and
digits gives the copy the first free `Sheet<n>`; another name gives
`<name> Copy` (`<name> Copy 2`, … when taken). The copy is edited and
deleted without the source. In the drawing editor: app/COMMANDS.md,
"Duplicate Sheet, box selection, Copy and Paste on drawing sheets".

## Views moved to another sheet

A label typed by hand stays as typed, but for that zone after it. While the
sheets differ, `aligned` and `inherit_breaks` are kept but do nothing; they
hold again when the view is back on its parent's sheet. `delete_drawing_view` deletes the views made
from the view on every sheet, and `delete_drawing_sheet` those made from its
views. `duplicate_drawing_sheet` copies a view whose parent is on another
sheet with the same parent, and `paste_drawing_items` pastes one without its
parent; a view beside its parent is still pasted with it only.

## Assembly instructions

In the `drawing` query the drawing has `instructions` (`explode`, `size`,
`orientation`, `steps_per_page`, `parts_page`, `cover`, `unplaced`: how many
bodies no step moves were added later), and each page's sheet `page`
(`kind`, `steps`: the numbers of its steps now, `gone`).
`duplicate_drawing_sheet` of a page makes an ordinary sheet.
