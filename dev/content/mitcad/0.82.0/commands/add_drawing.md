{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "add_drawing",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/add_drawing.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/add_drawing.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/add_drawing.json)

## Native command JSON Schema

Adds a drawing to a component's Drawings folder with one sheet, or the sheets an export lays out (layout). Result: drawing, name, warnings. Its reference: model\_reference \{"command": "add\_drawing"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_drawing" ` | Yes |  |  |
| ` annotations ` | ` object ` | No | What the sheet works out by itself |  |
| ` component ` | ` string ` | No | The component (uid or name); the root's when left out |  |
| ` decimals ` | ` integer ` | No | The decimals of its dimensions and annotations without their own | minimum: ` 0 ` |
| ` layout ` | ` object ` | No | export\_drawing's options and bodies: its sheets laid out as File \> Export Drawing does (the root's drawings only) (model\_reference \{"section": "Drawings in the design"\}) |  |
| ` name ` | ` string ` | No | Its name; default the next Drawing\<n\> |  |
| ` orientation ` | ` string ` | No | The sheet's orientation | enum: ` ["landscape", "portrait"] ` |
| ` projection ` | ` string ` | No | The projection method (ISO 5456-2) | enum: ` ["third_angle", "first_angle"] ` |
| ` size ` | ` string ` \| ` object ` | No | The sheet size: a named one, or \{"width", "height"\} in mm of the user's own (10 to 10 000 each way) |  |
| ` standard ` | ` string ` | No | The dimensioning standard: iso (ISO 129-1, values along their dimension lines) or asme (ASME Y14.5, values horizontal in a break of the line; inch values without a leading zero or the unit); the template's when left out (ANSI's asme), else iso | enum: ` ["iso", "asme"] ` |
| ` template ` | ` string \| object \| null ` | No | The sheet's template: a built-in one's id (iso, ansi, blank: no frame and no title block), a template's data as the drawing\_templates query lists it, or "" or null for the simple title block |  |
| ` text_height ` | ` number ` | No | The letters' height of its annotations without their own, mm |  |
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
    "cmd": "add_drawing",
    "name": "Bracket",
    "projection": "first_angle",
    "size": "A3"
  },
  {
    "cmd": "add_drawing",
    "size": {
      "height": 300,
      "width": 500
    },
    "template": "iso",
    "title_block": {
      "author": "MK",
      "title": "Bracket"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a drawing to a component's Drawings folder with one sheet, or the sheets an export lays out (layout). Result: drawing, name, warnings. Its reference: model_reference {\"command\": \"add_drawing\"}.",
  "examples": [
    {
      "cmd": "add_drawing",
      "name": "Bracket",
      "projection": "first_angle",
      "size": "A3"
    },
    {
      "cmd": "add_drawing",
      "size": {
        "height": 300,
        "width": 500
      },
      "template": "iso",
      "title_block": {
        "author": "MK",
        "title": "Bracket"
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
      "const": "add_drawing"
    },
    "component": {
      "description": "The component (uid or name); the root's when left out",
      "type": "string"
    },
    "decimals": {
      "description": "The decimals of its dimensions and annotations without their own",
      "minimum": 0,
      "type": "integer"
    },
    "layout": {
      "description": "export_drawing's options and bodies: its sheets laid out as File > Export Drawing does (the root's drawings only) (model_reference {\"section\": \"Drawings in the design\"})",
      "type": "object"
    },
    "name": {
      "description": "Its name; default the next Drawing<n>",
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
    "standard": {
      "description": "The dimensioning standard: iso (ISO 129-1, values along their dimension lines) or asme (ASME Y14.5, values horizontal in a break of the line; inch values without a leading zero or the unit); the template's when left out (ANSI's asme), else iso",
      "enum": [
        "iso",
        "asme"
      ],
      "type": "string"
    },
    "template": {
      "description": "The sheet's template: a built-in one's id (iso, ansi, blank: no frame and no title block), a template's data as the drawing_templates query lists it, or \"\" or null for the simple title block",
      "type": [
        "string",
        "object",
        "null"
      ]
    },
    "text_height": {
      "description": "The letters' height of its annotations without their own, mm",
      "type": "number"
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
    "cmd"
  ],
  "title": "add_drawing",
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
| `add_drawing` | `component` (uid or name; the root when left out), `name` (the next free `Drawing<n>`), the first sheet's `size`, `orientation`, `projection`, `title_block`, `units`, `annotations` (below), `layout` (instead of an empty sheet: `export_drawing`'s fields without `path` and `format`, laid out as the export lays them out; the root's only) | `drawing`, `name`, `component`, `sheets`, `warnings`; undo step `Add Drawing1` |

Drawing templates and revisions

| Command | Fields | Result |
|---|---|---|
| `add_drawing`, `add_drawing_sheet`, `edit_drawing_sheet` | `template`: a built-in one's id (`iso`, `ansi`, `blank`), a template's data as `drawing_templates` lists it (a user's or a project's), or `""`/null for the simple title block; `add_drawing` takes the template's `size` and `projection` unless they are given (not a `layout`'s projection: its views are placed by it; mitcad#725); a new sheet takes the last sheet's template | as before |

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
{"cmd": "add_drawing", "size": {"width": 500, "height": 300}, "template": "iso"}
{"cmd": "edit_drawing_title_block", "drawing": "D1", "title_block": {"width": 180, "height": 36,
  "lines": [[0, 18, 180, 18], [0, 30, 50, 30]],
  "fields": [{"label": "STOCK", "text": "{material}", "at": [0, 30], "size": [50, 6], "height": 2.5}],
  "images": [{"at": [2, 2], "size": [30, 12], "data": "iVBORw0KGgo…"}]}}
```

Classes: `edit_drawing_title_block` is the model's. Tests:
`core/model-tests/drawing/src/title_block_tests.rs` (a custom size kept,
saved and exported at that size, and refused out of range; a template of
a custom size with a logo round-tripping through the design file and a
library and exported to PDF, SVG and DXF; an SVG logo fitted and its
paths in the PDF, the DXF and the DWG without a warning, mitcad#1627; a
block edited, undone and refused; the simple block edited into a
template), the tests in `core/model-drawing/src/template.rs` (sizes'
JSON, images' kinds, proportions and boxes),
`core/model-drawing/src/pdf_image.rs` (PNG decoding, filters, Adam7,
JPEG) and `core/model-drawing/src/svg_image.rs` (paths, paints,
transforms, clips, the box, flattening);
`tools/ui-drawing-title-block-test.sh`.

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

## Drawings: the dimensioning standard

- **Commands.** `add_drawing` takes `standard` (`iso`, `asme`); left out,
  the template's (`template`), else `iso`. `edit_drawing` takes `standard`
  (undo step `Edit Drawing1`): every dimension of the drawing follows. The
  `drawing` query gives `standard`. File: the drawing's
  `defaults.standard`, left out for `iso`, so drawings and files of before
  open as ISO and are written as they were.

## Drawings

Without `drawing` the export lays out a temporary drawing from the fields
above (`api/drawing.rs`, `auto_drawing`: each view a base view in the
grid below, the section a section view without a parent) and draws it as
a kept one is drawn, so the two give the same file; `add_drawing` with
`layout` keeps such a drawing in the design (File › Export Drawing).

## Drawings in the design

The `drawings` query lists the drawings: `drawing`, `name`, `component`,
`component_name`, `exported`, `sheets` (`name`, `size`, `views`: their
count). `exported` numbers the drawings `add_drawing` laid out from a
`layout`, in the order they were made (1, 2, …; 0 for the others): File ›
Export Drawing offers the highest one first and writes it as it is
(mitcad#725). A drawing is never laid out again: what was made on it by
hand stays.

## Drawing defaults, sketches, patterns and turned views

**The drawing's decimals and letters.** `add_drawing` and
`edit_drawing` take `decimals` (0 to 6) and `text_height` (paper mm,
more than 0 and at most 100); `edit_drawing` takes `null` for none (undo
step `Edit Drawing1`; `Rename Drawing1` for a name alone). They are what
every dimension and annotation of the drawing takes unless it has its
own: a dimension's value its `format`'s `decimals` (else the drawing's,
else as many as it needs, up to three), and the retrieved sketch
dimensions the drawing's; an annotation's letters (dimensions, leaders,
datum labels, frames, finish symbols, balloons, tables, whose cells and
rows grow with them) its own `height`, else the drawing's, else 3.5 mm;
a text note's and a text's likewise. `add_drawing_annotation` and
`edit_drawing_annotation` take `height` for every annotation now
(`null`: the drawing's again; before, a text note's only). The
`drawing` query gives the drawing's `decimals` and `text_height` (null
when none). File: the drawing's `defaults` (`decimals`, `text_height`),
an annotation's `height`; left out when none.
