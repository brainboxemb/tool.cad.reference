{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_drawing",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_drawing.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_drawing.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_drawing.json)

## Native command JSON Schema

Adds a drawing to a component's Drawings folder with one sheet, or the sheets an export lays out (layout). Result: drawing, name, warnings. Its reference: model\_reference \{"command": "add\_drawing"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_drawing" ` | Yes |  |  |
| ` annotations ` | ` object ` | No | What the sheet works out by itself |  |
| ` component ` | ` string ` | No | The component (uid or name); the root's when left out |  |
| ` decimals ` | ` integer ` | No | The decimals of its dimensions and annotations without their own | minimum: ` 0 ` |
| ` dimension_color ` | ` string \| null ` | No | New Dimension Color: the color of dimensions added without their own; the template's when left out, null for none | enum: ` ["red", "yellow", "green", "cyan", "blue", "magenta", "gray", null] ` |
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
- ` properties ` — ` object `: The sheet's values of its template's own properties (mitcad#4505), by name; "" clears one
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
    "dimension_color": {
      "description": "New Dimension Color: the color of dimensions added without their own; the template's when left out, null for none",
      "enum": [
        "red",
        "yellow",
        "green",
        "cyan",
        "blue",
        "magenta",
        "gray",
        null
      ],
      "type": [
        "string",
        "null"
      ]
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
    "cmd"
  ],
  "title": "add_drawing",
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
| `add_drawing` | `component` (uid or name; the root when left out), `name` (the next free `Drawing<n>`); the first sheet's `size`, `orientation`, `projection`, `title_block`, `units`, `annotations` ([A sheet's setup](#a-sheets-setup)) and `template` (its `size`, `projection`, `standard` and `dimension_color` when they are not given, [Drawing templates and revisions](#drawing-templates-and-revisions)); the drawing's `decimals`, `text_height`, `standard` and `dimension_color` ([Drawing settings](#drawing-settings)); `layout` (instead of an empty sheet: `export_drawing`'s fields without `path` and `format`, laid out as the export lays them out, its views placed by the layout's own projection; the root's drawings only; [Exporting drawings](#exporting-drawings)) | `drawing`, `name`, `component`, `sheets` (how many), `warnings`; undo step `Add Drawing1` |

## Drawings in the design

`exported` numbers the drawings `add_drawing` laid out from a `layout`,
in the order they were made (1, 2, …; 0 for the others): File › Export
Drawing offers the highest one first and writes it as it is. A drawing is
never laid out again: what was made on it by hand stays.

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

## Drawing settings

`edit_drawing` sets the drawing's settings (Drawing settings in the
application; `add_drawing` takes `decimals`, `text_height`, `standard` and
`dimension_color`). They are kept in the drawing's `defaults` in the file, each
left out while unset, so that a drawing without them draws as their
defaults say; the `drawing` query gives each under its name (null while
unset, where a default is named). Every change is one undo step
(`Edit Drawing1`).

### Drawing settings > The dimensioning standard

A drawing's dimensions are written to ISO 129-1 (`iso`, the default) or
ASME Y14.5 (`asme`); the model's 3D annotations keep ISO 129-1.
`add_drawing` takes `standard`; left out, the template's (the built-in
ANSI template's is `asme`, ISO's `iso`; [Drawing templates and revisions](#drawing-templates-and-revisions)),
else `iso`. `edit_drawing` takes `standard`: every dimension of the
drawing follows. The `drawing` query gives `standard`; the file the
drawing's `defaults.standard`, left out for `iso`, so a file without it
opens as ISO. A template's optional `standard` is what a drawing made
with it starts with, as its `projection`; `save_drawing_template` keeps
the drawing's.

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

### Drawing templates and revisions > The title block edited on the sheet

The application's title block editor (app/COMMANDS.md, *The title block
editor*) edits a sheet's block in place with `edit_drawing_title_block`
([its entry](drawing-annotations.md#edit_drawing_title_block)):

```json
{"cmd": "add_drawing", "size": {"width": 500, "height": 300}, "template": "iso"}
{"cmd": "edit_drawing_title_block", "drawing": "D1", "title_block": {"width": 180, "height": 36,
  "lines": [[0, 18, 180, 18], [0, 30, 50, 30]],
  "fields": [{"label": "STOCK", "text": "{material}", "at": [0, 30], "size": [50, 6], "height": 2.5}],
  "images": [{"at": [2, 2], "size": [30, 12], "data": "iVBORw0KGgo…"}]}}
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

## Shop drawings

| Command | Fields | Result |
| --- | --- | --- |
| `add_shop_drawings` | `bodies` (body uids; left out: every BUILD panel's bodies, every body a `wood_joint` joins and every body whose material is a wood or a wood-based panel (a Casework's panels too), in that order, each once), `name` (the drawing's; `add_drawing`'s next free `Drawing<n>`) | `drawing`, `name`, `sheets` `[{sheet, body, name, views, notes}]`; undo step `Shop Drawings <name>` |

### Views > Out-of-date views

- `add_drawing_view` with the whole design (`subject` left out or
  `design`) records the component's scope; with a list of bodies,
  `chosen`. `add_drawing` with a `layout` of the bodies shown records the
  whole design's; with `bodies` or `per_body`, `chosen`. Views of a
  design file without `subject` are pinned when it opens with the whole
  component's scope.

### Lines of a view > Hidden edges in isometric views

An isometric view's Hidden Edges is its own, never its parent's, and it
starts off:

- A drawing laid out by `add_drawing` with a `layout` (and
  `export_drawing` without a kept drawing) gives its isometric view no
  hidden edges, whatever the layout's `hidden_lines`.

## Exporting drawings

Without `drawing` the export lays out a temporary drawing from the fields
above (`api/drawing.rs`, `auto_drawing`: each view a base view in the grid
below, the section a section view without a parent) and draws it as a
kept one is drawn, so the two give the same file; `add_drawing` with
`layout` keeps such a drawing in the design (File › Export Drawing).

## The scale that fits the sheet

**A layout** (`add_drawing`'s `layout`, `export_drawing`): the largest at
which the views fit beside the room of their dimensions, hole callouts and
hole table.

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

## Text styles and custom tables on drawings

**Styles.** A text's `style` is an object of
`bold`, `italic` and `underline`, each `true` or left out; all left out
(`{}`) is Normal, and a Normal style is left out of the file, so every
design and template before reads, draws and writes as it did. It
applies to the whole text, label, value or cell. It is kept on:

- a **title block field** of a template (`title_block.fields[]` of
  `edit_drawing_title_block`, `add_drawing`'s `template`,
  `save_drawing_template`): `style` for its value, `label_style` for its
  label;

## Table formats kept in the sheet template

- **The template.** `save_drawing_template` writes the formats with the
  rest of the sheet's template; `drawing_templates` lists them; a
  template chosen in `add_drawing`, `add_drawing_sheet` or
  `edit_drawing_sheet` brings them. The `drawing` query's sheet
  `template` gives `table_formats` (`{}` for none).
  `edit_drawing_title_block` takes `table_formats`, replacing them (`{}`
  for none), as they are when left out.

#### 2D drafting > Plotting > `drafting_page_setup`

- In order: `reset` puts the defaults back (no table, line weights
  plotted, the sheet's size at 1:1); `from` takes a page setup of the
  drawing's file by name (case aside); then the fields given:
  `style_table` (empty for none; refused for a table the drawing lacks:
  load it first), `plot_styles`, `lineweights`, `scale_lineweights`,
  `paper` (a named size or `{"width", "height"}` in millimeters, as
  `add_drawing`'s `size`; `orientation`, landscape by default, for a
  named one), `fit`, `quarter_turns`. One undo step.
