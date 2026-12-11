{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "edit_drawing_sheet",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/edit_drawing_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/edit_drawing_sheet.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/edit_drawing_sheet.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Drawings in the design

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_sheet` | `drawing`, `sheet` (0), and the fields to change | undo step `Edit Sheet1 of Drawing1` |

Drawing templates and revisions

| Command | Fields | Result |
|---|---|---|
| `add_drawing`, `add_drawing_sheet`, `edit_drawing_sheet` | `template`: a built-in one's id (`iso`, `ansi`, `blank`), a template's data as `drawing_templates` lists it (a user's or a project's), or `""`/null for the simple title block; `add_drawing` takes the template's `size` and `projection` unless they are given (not a `layout`'s projection: its views are placed by it; mitcad#725); a new sheet takes the last sheet's template | as before |

## Import Template…: a drawing template read from a file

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

Class: file IO (`classes.rs`). Tests: `template_import::tests` in
`core/model-drawing` (a company's A3 drawing: the sheet, margins, block,
lines, fixed and linked fields with their labels, cells and letters, the
revision table's three rows and the notes; an ANSI B frame drawn in inches
without its sheet's edge, third angle and ASME; a sheet of its own; the
drawing inside a zip archive; files refused; a frame without a block),
`core/model-tests/drawing/src/template_import_3855_tests.rs` (checked
without writing, saved to a project's library, chosen in `add_drawing`
and in `edit_drawing_sheet` with its frame, title block and mapped fields
drawn, a second import beside the first, the archive read; refused files
leave the library as it was).

## Drawings in the design

**Projected once, inside the command** (mitcad#1997). A view added or
edited is projected at the scale it keeps inside its command:
`add_drawing_view`, `edit_drawing_view` (all but a move or a label's
move) and `edit_drawing_sheet` (when its projection method turns views)
work their sheet out before they keep it, so the `drawing` query after
them takes every view from the cache, and the work is the command's job
in the application (its progress after 400 ms, its Cancel). A base view's
scale that fits the sheet (`"fit"`, left out, or `"parent"` on a base
view) comes from the boxes of its bodies seen along it, not from a
projection: the view is projected once, at that scale (only a kernel
without bodies' boxes projects it first to measure it). In a job the
kernel's projection is given up on a Cancel (OCCT's hidden-line removal
looks at no progress, `core/ffi/src/kernel/abandon.rs`) and the command
is refused (`the computation was canceled`), the drawing as it was; the
kernel's time limit (300 s, `MITCAD_KERNEL_TIME_LIMIT`) gives a
projection up too, and the view is then not drawn (its `error`). For
tests the job's delay (`RecomputeMonitor::set_test_delay`; the
application's `MITCAD_TEST_RECOMPUTE_DELAY_MS=add_drawing_view=3000`)
holds each projection that long, ending early on a cancel.

## Drawing templates of one's own: sizes, images and the title block

**Custom sheet sizes.** Wherever a sheet size is given (a sheet's `size`
in `add_drawing`, `add_drawing_sheet`, `edit_drawing_sheet`, a template's
`size`, `export_drawing`'s `sheet`, the design file) it is a name (`A4`
… `A0`, `ANSI_A` … `ANSI_E`) or `{"width": 500, "height": 300}` in mm,
each side 10 to 10 000 mm. Such a sheet lies as given: its `orientation`
turns nothing. A template of such a size brings it to a new drawing as a
named one does, and `save_drawing_template` keeps it. The `drawing`
query's sheet `size` is the name, or `custom` with the sheet's `width`
and `height`; the `drawings` query, the title block's `{size}` and the
simple block's SHEET cell name it `500 x 300 mm`. Exports are written at
that size (the PDF's page, the SVG's `width` and `height`, the DWG's
paper). Refused: a side out of range (`a sheet of its own size is 10 to
10000 mm each way`), an object with other fields than `width` and
`height`, an unknown name.

```json
{"cmd": "add_drawing", "size": "A3", "template": "blank"}
{"cmd": "edit_drawing_sheet", "drawing": "D1", "template": "blank"}
{"cmd": "edit_drawing_title_block", "drawing": "D1", "title_block": {"width": 180, "height": 36},
 "show_frame": true, "show_title_block": true}
```

Tests: `core/model-tests/drawing/src/blank_template_tests.rs` (a Blank
sheet and a template without its frame drawn and exported to PDF, SVG
and DXF without the groups left out, their views' area, the values kept;
the options set and refused through `edit_drawing_title_block`; an old
template read as before), the tests in `core/model-drawing/src/template.rs`
(the groups drawn, the checks skipped, the JSON),
`tools/ui-drawing-blank-sheet-test.sh` and
`app.ui-windows-drawing-blank-sheet`.
