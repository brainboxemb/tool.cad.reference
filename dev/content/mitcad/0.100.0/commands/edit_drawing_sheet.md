{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_drawing_sheet",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_drawing_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_drawing_sheet.json)

Sheets and title blocks \> \`edit\_drawing\_sheet\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_drawing_sheet.json)

## Native command JSON Schema

Changes a sheet's setup; what is given changes. Result: drawing, sheet. Its reference: model\_reference \{"command": "edit\_drawing\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing_sheet" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` annotations ` | ` object ` | No | What the sheet works out by itself |  |
| ` name ` | ` string ` | No | Its new name |  |
| ` orientation ` | ` string ` | No | The sheet's orientation | enum: ` ["landscape", "portrait"] ` |
| ` projection ` | ` string ` | No | The projection method (ISO 5456-2) | enum: ` ["third_angle", "first_angle"] ` |
| ` scale ` | ` string \| number ` | No | The sheet's scale: "1:2", "2:1", an architectural scale ("3/4\\" = 1'") or a positive number. An empty sheet keeps it and its first base view takes it; on a sheet with views the first base view gets it, with the views at the sheet's scale, while views at a scale of their own keep theirs. "fit" for none, on a sheet without views: its first base view then fits the sheet |  |
| ` sheet ` | ` integer ` | No | The sheet, from 0; the first when left out | minimum: ` 0 ` |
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
    "cmd": "edit_drawing_sheet",
    "drawing": "D1",
    "orientation": "portrait",
    "sheet": 0,
    "title_block": {
      "number": "100-01"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a sheet's setup; what is given changes. Result: drawing, sheet. Its reference: model_reference {\"command\": \"edit_drawing_sheet\"}.",
  "examples": [
    {
      "cmd": "edit_drawing_sheet",
      "drawing": "D1",
      "orientation": "portrait",
      "sheet": 0,
      "title_block": {
        "number": "100-01"
      }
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
      "const": "edit_drawing_sheet"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "name": {
      "description": "Its new name",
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
      "description": "The sheet, from 0; the first when left out",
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
  "title": "edit_drawing_sheet",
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

Sheets and title blocks > `edit_drawing_sheet`

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_sheet` | `drawing`, `sheet` (0), and the fields to change: `name`, `size`, `orientation`, `scale` ([The sheet's own scale](drawing-views.md#the-sheets-own-scale)), `projection`, `title_block` (`title`, `number`, `author`, `date`, `properties`), `units`, `annotations`, `template` | `drawing`, `sheet`; undo step `Edit Sheet1 of Drawing1` |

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

### Drawing templates and revisions > Templates without frame or title block

```json
{"cmd": "add_drawing", "size": "A3", "template": "blank"}
{"cmd": "edit_drawing_sheet", "drawing": "D1", "template": "blank"}
{"cmd": "edit_drawing_title_block", "drawing": "D1", "title_block": {"width": 180, "height": 36},
 "show_frame": true, "show_title_block": true}
```

### Drawing templates and revisions > Import Template…: a template read from a file

Result: `{id, template, notes, properties}` and, when saved, `path` and
`choice` (`project:company-a3`). `id` is made from the name as
`save_drawing_template` makes it, with `-2`, `-3`, … when a template file
of that library or a built-in template has it already: an import never
replaces a template. `template` is the template's data as
`drawing_templates` lists it (with `choice` when saved); `add_drawing`
and `edit_drawing_sheet` take it (without `choice`) as their `template`.
`notes` say in words what the drawing has that the template does not keep
and what was assumed; `properties` are the linked names the title block
does not know, which show the component's property of that name. The
command changes no design: no undo step.

### Drawing templates and revisions > Tests of templates and revisions

- `template_import::tests` in `core/model-drawing`: a company's A3
  drawing (the sheet, margins, block, lines, fixed and linked fields with
  their labels, cells and letters, the revision table's three rows and the
  notes); an ANSI B frame drawn in inches without its sheet's edge, third
  angle and ASME; a sheet of its own; the drawing inside a zip archive;
  files refused; a frame without a block.
  `core/model-tests/drawing/src/template_import_3855_tests.rs`: checked
  without writing, saved to a project's library, chosen in `add_drawing`
  and in `edit_drawing_sheet` with its frame, title block and mapped
  fields drawn, a second import beside the first, the archive read;
  refused files leave the library as it was.

### How views are projected > Projected once, inside the command

A view added or edited is projected at the scale it keeps inside its
command: `add_drawing_view`, `edit_drawing_view` (all but a move or a
label's move) and `edit_drawing_sheet` (when its projection method turns
views) work their sheet out before they keep it, so the `drawing` query
after them takes every view from the cache, and the work is the command's
job in the application (its progress after 400 ms, its Cancel). A base
view's scale that fits the sheet (`"fit"`, left out, or `"parent"` on a
base view) comes from the boxes of its bodies seen along it, not from a
projection: the view is projected once, at that scale (only a kernel
without bodies' boxes projects it first to measure it). In a job the
kernel's projection is given up on a Cancel (OCCT's hidden-line removal
looks at no progress, `core/ffi-kernel/src/kernel/abandon.rs`) and the command is
refused (`the computation was canceled`), the drawing as it was; the
kernel's time limit (300 s, `MITCAD_KERNEL_TIME_LIMIT`) gives a projection
up too, and the view is then not drawn (its `error`). For tests the job's
delay (`RecomputeMonitor::set_test_delay`; the application's
`MITCAD_TEST_RECOMPUTE_DELAY_MS=add_drawing_view=3000`) holds each
projection that long, ending early on a cancel.

### Views at the sheet's scale > The sheet's own scale

A sheet can have a scale before it has a view: `scale` of
`add_drawing_sheet` and `edit_drawing_sheet`, a ratio, a number or an
architectural scale as a view's.

```json
{"cmd": "add_drawing_sheet", "drawing": "D1", "size": "A3", "orientation": "portrait", "scale": "1:2"}
{"cmd": "edit_drawing_sheet", "drawing": "D1", "sheet": 1, "size": "A4", "orientation": "landscape", "scale": "1:5"}
```

# Drawing annotations

Each command and query of this topic has one entry, a heading with its
name: [`add_annotation`](#add_annotation), [`edit_annotation`](#edit_annotation),
[`delete_annotation`](#delete_annotation), [`annotations`](#annotations-1),
[`next_datum_letter`](#next_datum_letter),
[`geometric_characteristics`](#geometric_characteristics),
[`set_annotation_text_height`](#set_annotation_text_height),
[`annotation_text_height`](#annotation_text_height) (the model's
annotations); [`add_drawing_annotation`](#add_drawing_annotation),
[`edit_drawing_annotation`](#edit_drawing_annotation),
[`delete_drawing_annotation`](#delete_drawing_annotation),
[`propose_drawing_welds`](#propose_drawing_welds),
[`drawing_pick`](#drawing_pick), [`drawing_snap`](#drawing_snap),
[`drawing`](#drawing) (a drawing's annotations, picks and sheets);
[`edit_drawing_sheet`](#edit_drawing_sheet),
[`edit_drawing_title_block`](#edit_drawing_title_block) (sheets and title
blocks); [`sheet_metal_list`](#sheet_metal_list). The sections before
the entries say what the entries share: the annotations' fields, the
picks on a drawing's views, the annotation types and how they are drawn.

### Sheets and title blocks > `edit_drawing_sheet`

```json
{"cmd": "edit_drawing_sheet", "drawing": "D1", "title_block": {"properties": {"Checked By": "JD"}}}
{"cmd": "edit_drawing_sheet", "drawing": "D1", "template": "blank"}
```

## Table formats kept in the sheet template

- **The template.** `save_drawing_template` writes the formats with the
  rest of the sheet's template; `drawing_templates` lists them; a
  template chosen in `add_drawing`, `add_drawing_sheet` or
  `edit_drawing_sheet` brings them. The `drawing` query's sheet
  `template` gives `table_formats` (`{}` for none).
  `edit_drawing_title_block` takes `table_formats`, replacing them (`{}`
  for none), as they are when left out.
