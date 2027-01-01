{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_drawing_sheet",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_drawing_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_drawing_sheet.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_drawing_sheet.json)

## Native command JSON Schema

Adds a sheet with the last sheet's setup, without its views and notes. Result: drawing, sheet (its index). Its reference: model\_reference \{"command": "add\_drawing\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_drawing_sheet" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` annotations ` | ` object ` | No | What the sheet works out by itself |  |
| ` name ` | ` string ` | No | Its name; default the next Sheet\<n\> |  |
| ` orientation ` | ` string ` | No | The sheet's orientation | enum: ` ["landscape", "portrait"] ` |
| ` projection ` | ` string ` | No | The projection method (ISO 5456-2) | enum: ` ["third_angle", "first_angle"] ` |
| ` scale ` | ` string \| number ` | No | The sheet's scale: "1:2", "2:1", an architectural scale ("3/4\\" = 1'") or a positive number. An empty sheet keeps it and its first base view takes it; on a sheet with views the first base view gets it, with the views at the sheet's scale, while views at a scale of their own keep theirs. "fit" for none, on a sheet without views: its first base view then fits the sheet |  |
| ` sheet ` | ` integer ` | No | Where it goes, from 0; the end when left out | minimum: ` 0 ` |
| ` size ` | ` string ` \| ` object ` | No | The sheet size: a named one, or \{"width", "height"\} in mm of the user's own (10 to 10 000 each way) |  |
| ` template ` | ` string \| object \| null ` | No | The sheet's template: a built-in one's id (iso, ansi, blank: no frame and no title block), a template's data as the drawing\_templates query lists it, or "" or null for the simple title block |  |
| ` title_block ` | ` object ` | No | The title block's fields: left out, a field stays; "" clears it |  |
| ` units ` | ` string ` | No | The sheet's length unit by its symbol (mm, in); "" for the design's |  |


### Structure: ` annotations `

- ` dimensions ` — ` boolean `: Overall sizes and hole diameters; default: ` false `
- ` hole_table ` — ` boolean `: default: ` false `
- ` sketch_dimensions ` — ` boolean `: Sketch dimensions seen square on; default: ` false `

### Structure: ` size `

- ` oneOf 1 ` — ` string `: enum: ` ["A4", "A3", "A2", "A1", "A0", "ANSI_A", "ANSI_B", "ANSI_C", "ANSI_D", "ANSI_E"] `
- ` oneOf 2 ` — ` object `
    - ` height ` — ` number ` (required in this object)
    - ` width ` — ` number ` (required in this object)

### Structure: ` title_block `

- ` author ` — ` string `
- ` date ` — ` string `
- ` number ` — ` string `
- ` properties ` — ` object `: The sheet's values of its template's own properties (mitcad#4505), by name; "" clears one
- ` title ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_drawing_sheet",
    "drawing": "D1",
    "scale": "1:2",
    "size": "A2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a sheet with the last sheet's setup, without its views and notes. Result: drawing, sheet (its index). Its reference: model_reference {\"command\": \"add_drawing_sheet\"}.",
  "examples": [
    {
      "cmd": "add_drawing_sheet",
      "drawing": "D1",
      "scale": "1:2",
      "size": "A2"
    }
  ],
  "properties": {
    "annotations": {
      "additionalProperties": false,
      "description": "What the sheet works out by itself",
      "properties": {
        "dimensions": {
          "default": false,
          "description": "Overall sizes and hole diameters",
          "type": "boolean"
        },
        "hole_table": {
          "default": false,
          "type": "boolean"
        },
        "sketch_dimensions": {
          "default": false,
          "description": "Sketch dimensions seen square on",
          "type": "boolean"
        }
      },
      "type": "object"
    },
    "cmd": {
      "const": "add_drawing_sheet"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "name": {
      "description": "Its name; default the next Sheet<n>",
      "type": "string"
    },
    "orientation": {
      "description": "The sheet's orientation",
      "enum": [
        "landscape",
        "portrait"
      ],
      "type": "string"
    },
    "projection": {
      "description": "The projection method (ISO 5456-2)",
      "enum": [
        "third_angle",
        "first_angle"
      ],
      "type": "string"
    },
    "scale": {
      "description": "The sheet's scale: \"1:2\", \"2:1\", an architectural scale (\"3/4\\\" = 1'\") or a positive number. An empty sheet keeps it and its first base view takes it; on a sheet with views the first base view gets it, with the views at the sheet's scale, while views at a scale of their own keep theirs. \"fit\" for none, on a sheet without views: its first base view then fits the sheet",
      "type": [
        "string",
        "number"
      ]
    },
    "sheet": {
      "description": "Where it goes, from 0; the end when left out",
      "minimum": 0,
      "type": "integer"
    },
    "size": {
      "description": "The sheet size: a named one, or {\"width\", \"height\"} in mm of the user's own (10 to 10 000 each way)",
      "oneOf": [
        {
          "enum": [
            "A4",
            "A3",
            "A2",
            "A1",
            "A0",
            "ANSI_A",
            "ANSI_B",
            "ANSI_C",
            "ANSI_D",
            "ANSI_E"
          ],
          "type": "string"
        },
        {
          "properties": {
            "height": {
              "type": "number"
            },
            "width": {
              "type": "number"
            }
          },
          "required": [
            "width",
            "height"
          ],
          "type": "object"
        }
      ]
    },
    "template": {
      "description": "The sheet's template: a built-in one's id (iso, ansi, blank: no frame and no title block), a template's data as the drawing_templates query lists it, or \"\" or null for the simple title block",
      "type": [
        "string",
        "object",
        "null"
      ]
    },
    "title_block": {
      "additionalProperties": false,
      "description": "The title block's fields: left out, a field stays; \"\" clears it",
      "properties": {
        "author": {
          "type": "string"
        },
        "date": {
          "type": "string"
        },
        "number": {
          "type": "string"
        },
        "properties": {
          "additionalProperties": {
            "type": "string"
          },
          "description": "The sheet's values of its template's own properties (mitcad#4505), by name; \"\" clears one",
          "type": "object"
        },
        "title": {
          "type": "string"
        }
      },
      "type": "object"
    },
    "units": {
      "description": "The sheet's length unit by its symbol (mm, in); \"\" for the design's",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "add_drawing_sheet",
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
| `add_drawing_sheet` | `drawing`, `sheet` (where it goes, from 0; the end when left out), `name` (the next free `Sheet<n>`), and the sheet's `size`, `orientation`, `scale` ([The sheet's own scale](#the-sheets-own-scale)), `projection`, `title_block`, `units`, `annotations` and `template`; what is left out is the last sheet's (its template and its title block's values too; not its views, linked views, text notes and what is drawn on it) | `drawing`, `sheet`; undo step `Add Sheet2 to Drawing1` |

### Drawings in the design > A sheet's setup

`add_drawing`, `add_drawing_sheet` and `edit_drawing_sheet`
([its entry](drawing-annotations.md)) take a sheet's setup:

- `size`: `A4` (the default) … `A0`, `ANSI_A` … `ANSI_E`, or
  `{"width", "height"}` in mm of the user's own (10 to 10 000 each way);

- `orientation`: `landscape` (the default) or `portrait`;

- `projection`: `third_angle` (the default) or `first_angle` (ISO 5456-2);

- `title_block`: `title` (the component's name, or the design's: the
  `drawing` query's `title`, else the root's name unless it is `Root`),
  `number` (the drawing number; without one the simple block names the
  bodies drawn), `author` (`DRAWN BY`; without one `MADE WITH Mitcad`),
  `date` (today's when drawn) and `properties` (the sheet's values of its
  template's own properties, *Title block fields* in [drawing-annotations.md](drawing-annotations.md));
  a field left out stays, `""` clears it;

- `units`: a length unit symbol; the design's when left out or `""`;

- `annotations`: `{"dimensions", "hole_table", "sketch_dimensions"}`,
  File › Export Drawing's automatic annotations, all off for a new
  drawing (those of its options for one laid out from a `layout`);

- `template`: [Drawing templates and revisions](#drawing-templates-and-revisions).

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

### Sheets > Sheet sizes

Wherever a sheet size is given (a sheet's `size` in `add_drawing`,
`add_drawing_sheet`, `edit_drawing_sheet`, a template's `size`,
`export_drawing`'s `sheet`, the design file) it is a name (`A4` … `A0`,
`ANSI_A` … `ANSI_E`) or a size of its own, `{"width": 500, "height": 300}`
in mm, each side 10 to 10 000 mm. A sheet of its own size lies as given:
its `orientation` turns nothing. A template of such a size brings it to a
new drawing as a named one does, and `save_drawing_template` keeps it. The
`drawing` query's sheet `size` is the name, or `custom` with the sheet's
`width` and `height`; the `drawings` query, the title block's `{size}` and
the simple block's SHEET cell name it `500 x 300 mm`. Exports are written
at that size (the PDF's page, the SVG's `width` and `height`, the DWG's
paper). Refused: a side out of range (`a sheet of its own size is 10 to
10000 mm each way`), an object with other fields than `width` and
`height`, an unknown name.

#### Drawing templates and revisions > The component a sheet shows

**Choosing a template.** `add_drawing`, `add_drawing_sheet` and
`edit_drawing_sheet` take `template`: a built-in one's id (`iso`, `ansi`,
`blank`), a template's data as `drawing_templates` lists it (a user's or a
project's, or one `import_drawing_template` answers, without its
`choice`), or `""`/null for the simple title block. `add_drawing` takes
the template's `size`, `projection`, `standard` and `dimension_color`
unless they are given (not the projection with a `layout`, whose views are
placed by the layout's projection); a new sheet takes the last sheet's
template, and a template given to a sheet of a drawing there changes none
of the drawing's settings.

### Views at the sheet's scale > The sheet's own scale

A sheet can have a scale before it has a view: `scale` of
`add_drawing_sheet` and `edit_drawing_sheet`, a ratio, a number or an
architectural scale as a view's.

```json
{"cmd": "add_drawing_sheet", "drawing": "D1", "size": "A3", "orientation": "portrait", "scale": "1:2"}
{"cmd": "edit_drawing_sheet", "drawing": "D1", "sheet": 1, "size": "A4", "orientation": "landscape", "scale": "1:5"}
```

### Sheets and title blocks > `edit_drawing_sheet`

The fields are the sheet's as `add_drawing` and `add_drawing_sheet` take
them ([Drawings in the design](drawing-views.md#drawings-in-the-design)):
`size` (`A4` … `A0`, `ANSI_A` … `ANSI_E`, or `{"width", "height"}` in mm,
each side 10 to 10 000 mm: [Drawing templates of one's
own](drawing-views.md#drawing-templates-and-revisions)),
`orientation` (`landscape`, `portrait`), `projection` (`third_angle`,
`first_angle`: a change turns the sheet's views, which are worked out
inside the command), `units` (a length unit symbol; `""` the design's),
`annotations` (`{"dimensions", "hole_table", "sketch_dimensions"}`, File ›
Export Drawing's automatic annotations), `template` (a built-in one's id,
`iso`, `ansi`, `blank`, a template's data as `drawing_templates` or
Import Template… gives it, or `""`/null for the simple title block:
[Drawing templates and
revisions](drawing-views.md#drawing-templates-and-revisions)). The
`title_block`'s `title`, `number` (the drawing number), `author` (`DRAWN
BY`) and `date`; `""` clears a field. Its `properties` are the values of
the template's own properties: an object of names and values, each name
given set, an empty value clearing it, the names not given kept; a name
refused by the template's check (below) is refused. `add_drawing_sheet`
takes the same, a new sheet starting with the last sheet's values.

## Table formats kept in the sheet template

- **The template.** `save_drawing_template` writes the formats with the
  rest of the sheet's template; `drawing_templates` lists them; a
  template chosen in `add_drawing`, `add_drawing_sheet` or
  `edit_drawing_sheet` brings them. The `drawing` query's sheet
  `template` gives `table_formats` (`{}` for none).
  `edit_drawing_title_block` takes `table_formats`, replacing them (`{}`
  for none), as they are when left out.

## 2D drafting: the model space on a sheet

A new sheet for it is `add_drawing_sheet` (`{"cmd": "add_drawing_sheet",
"drawing": "D1", "size": "A3"}`, answering its `sheet`).
