{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_drawing_title_block",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_drawing_title_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_drawing_title_block.json)

Sheets and title blocks \> \`edit\_drawing\_title\_block\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_drawing_title_block.json)

## Native command JSON Schema

Sets a sheet's title block as the title block editor leaves it: its size, lines, fields and images, kept in the sheet's copy of its template, whether the template draws its frame and its title block, and its revision table. Its reference: model\_reference \{"command": "edit\_drawing\_title\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing_title_block" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` title_block ` | ` object ` | Yes | The title block in the frame's lower right corner, mm from its lower left corner (model\_reference \{"section": "The title block edited on the sheet"\}) |  |
| ` properties ` | ` array ` of (` object `) | No | The template's own properties (mitcad#4505), replacing its list; as they are when left out. Each is filled in per sheet (title\_block.properties of add\_drawing\_sheet and edit\_drawing\_sheet) and shown by a field's \{Name\}; a name is not one a field fills in by itself (title, author, …), has no brace and is not taken twice |  |
| ` revision_table ` | ` object \| null ` | No | The template's revision table (mitcad#5159), drawn once the drawing has a revision; null removes it, as it is when left out. Its rows and its header (5 mm each) must fit in the frame above the block, or in the frame's upper right corner without overlapping what the block draws |  |
| ` sheet ` | ` integer ` | No | The sheet, from 0 (default 0) | minimum: ` 0 ` |
| ` show_frame ` | ` boolean ` | No | Whether the sheet's template draws its frame (mitcad#2325); as it is when left out |  |
| ` show_title_block ` | ` boolean ` | No | Whether the sheet's template draws its title block, its fields and the revision table (mitcad#2325); as it is when left out. A sheet without a title block is refused unless this is true |  |
| ` table_formats ` | ` object ` | No | The template's tables' formats by kind (mitcad#5676), replacing them (\{\} for none); as they are when left out. Each is a table's settings as the drawing query lists them, without place, with height (its letters', mm). A new table of that kind on the sheet starts with it |  |
| ` zones ` | ` boolean ` | No | Whether the sheet's template marks its frame with zones, letters and numbers along the edges that name the fields of the sheet (ISO 5457 on A sizes and custom sizes, ASME Y14.1 on ANSI sizes); none without the frame; as it is when left out |  |


### Structure: ` properties `

- ` Array item ` — ` object `
    - ` default ` — ` string `: Shown while a sheet has no value of its own
    - ` name ` — ` string ` (required in this object)

### Structure: ` revision_table `

- ` columns ` — ` array ` of (` object `): The columns of the revision's letter, description, date and author, in that order; left out: REV 12 mm, DESCRIPTION the rest, DATE 24 mm, BY 28 mm; minItems: ` 4 `; maxItems: ` 4 `
    - ` Array item ` — ` object `
        - ` heading ` — ` string `: Written in the header row
        - ` width ` — ` number `: mm; left out, the default (the description's then takes the rest of the block's width; given, the table is as wide as its columns, its right edge on the block's); maximum: ` 2000 `; exclusiveMinimum: ` 0 `
- ` place ` — ` string `: Above the title block, the latest revision on top (default), or in the frame's upper right corner, its header on top and the latest revision at the bottom (mitcad#6259); enum: ` ["above_block", "frame_top_right"] `
- ` rows ` — ` integer `: How many of the latest revisions it shows (default 4); minimum: ` 1 `; maximum: ` 50 `

### Structure: ` table_formats `

- ` bend_table ` — ` object `
- ` hole_table ` — ` object `
- ` inspection_table ` — ` object `
- ` parameter_table ` — ` object `
- ` parts_list ` — ` object `

### Structure: ` title_block `

- ` fields ` — ` array ` of (` object `): Its fields: a label and the value shown, each with its own style and label\_style (bold, italic, underline; Normal when left out)
    - ` Array item ` — ` object `
- ` height ` — ` number ` (required in this object)
- ` images ` — ` array ` of (` object `): Images such as a logo
    - ` Array item ` — ` object `
- ` lines ` — ` array ` of (` array ` of (` number `)): Thin lines \[x0, y0, x1, y1\]
    - ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` number `
- ` projection_symbol ` — ` array ` of (` number `): Where the projection symbol starts; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` width ` — ` number ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_drawing_title_block",
    "drawing": "D1",
    "title_block": {
      "height": 40,
      "lines": [
        [
          0,
          20,
          180,
          20
        ],
        [
          90,
          0,
          90,
          20
        ]
      ],
      "width": 180
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a sheet's title block as the title block editor leaves it: its size, lines, fields and images, kept in the sheet's copy of its template, whether the template draws its frame and its title block, and its revision table. Its reference: model_reference {\"command\": \"edit_drawing_title_block\"}.",
  "examples": [
    {
      "cmd": "edit_drawing_title_block",
      "drawing": "D1",
      "title_block": {
        "height": 40,
        "lines": [
          [
            0,
            20,
            180,
            20
          ],
          [
            90,
            0,
            90,
            20
          ]
        ],
        "width": 180
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_drawing_title_block"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "properties": {
      "description": "The template's own properties (mitcad#4505), replacing its list; as they are when left out. Each is filled in per sheet (title_block.properties of add_drawing_sheet and edit_drawing_sheet) and shown by a field's {Name}; a name is not one a field fills in by itself (title, author, …), has no brace and is not taken twice",
      "items": {
        "additionalProperties": false,
        "properties": {
          "default": {
            "description": "Shown while a sheet has no value of its own",
            "type": "string"
          },
          "name": {
            "type": "string"
          }
        },
        "required": [
          "name"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "revision_table": {
      "additionalProperties": false,
      "description": "The template's revision table (mitcad#5159), drawn once the drawing has a revision; null removes it, as it is when left out. Its rows and its header (5 mm each) must fit in the frame above the block, or in the frame's upper right corner without overlapping what the block draws",
      "properties": {
        "columns": {
          "description": "The columns of the revision's letter, description, date and author, in that order; left out: REV 12 mm, DESCRIPTION the rest, DATE 24 mm, BY 28 mm",
          "items": {
            "additionalProperties": false,
            "properties": {
              "heading": {
                "description": "Written in the header row",
                "type": "string"
              },
              "width": {
                "description": "mm; left out, the default (the description's then takes the rest of the block's width; given, the table is as wide as its columns, its right edge on the block's)",
                "exclusiveMinimum": 0,
                "maximum": 2000,
                "type": "number"
              }
            },
            "type": "object"
          },
          "maxItems": 4,
          "minItems": 4,
          "type": "array"
        },
        "place": {
          "description": "Above the title block, the latest revision on top (default), or in the frame's upper right corner, its header on top and the latest revision at the bottom (mitcad#6259)",
          "enum": [
            "above_block",
            "frame_top_right"
          ],
          "type": "string"
        },
        "rows": {
          "description": "How many of the latest revisions it shows (default 4)",
          "maximum": 50,
          "minimum": 1,
          "type": "integer"
        }
      },
      "type": [
        "object",
        "null"
      ]
    },
    "sheet": {
      "description": "The sheet, from 0 (default 0)",
      "minimum": 0,
      "type": "integer"
    },
    "show_frame": {
      "description": "Whether the sheet's template draws its frame (mitcad#2325); as it is when left out",
      "type": "boolean"
    },
    "show_title_block": {
      "description": "Whether the sheet's template draws its title block, its fields and the revision table (mitcad#2325); as it is when left out. A sheet without a title block is refused unless this is true",
      "type": "boolean"
    },
    "table_formats": {
      "additionalProperties": false,
      "description": "The template's tables' formats by kind (mitcad#5676), replacing them ({} for none); as they are when left out. Each is a table's settings as the drawing query lists them, without place, with height (its letters', mm). A new table of that kind on the sheet starts with it",
      "properties": {
        "bend_table": {
          "type": "object"
        },
        "hole_table": {
          "type": "object"
        },
        "inspection_table": {
          "type": "object"
        },
        "parameter_table": {
          "type": "object"
        },
        "parts_list": {
          "type": "object"
        }
      },
      "type": "object"
    },
    "title_block": {
      "additionalProperties": false,
      "description": "The title block in the frame's lower right corner, mm from its lower left corner (model_reference {\"section\": \"The title block edited on the sheet\"})",
      "properties": {
        "fields": {
          "description": "Its fields: a label and the value shown, each with its own style and label_style (bold, italic, underline; Normal when left out)",
          "items": {
            "type": "object"
          },
          "type": "array"
        },
        "height": {
          "type": "number"
        },
        "images": {
          "description": "Images such as a logo",
          "items": {
            "type": "object"
          },
          "type": "array"
        },
        "lines": {
          "description": "Thin lines [x0, y0, x1, y1]",
          "items": {
            "items": {
              "type": "number"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "type": "array"
        },
        "projection_symbol": {
          "description": "Where the projection symbol starts",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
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
    },
    "zones": {
      "description": "Whether the sheet's template marks its frame with zones, letters and numbers along the edges that name the fields of the sheet (ISO 5457 on A sizes and custom sizes, ASME Y14.1 on ANSI sizes); none without the frame; as it is when left out",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "title_block"
  ],
  "title": "edit_drawing_title_block",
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

Sheets and title blocks > `edit_drawing_title_block`

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_title_block` | `drawing`, `sheet` (0), `title_block`: the whole block as a template has it (`width`, `height`, `lines`, `fields`, `images`, `projection_symbol`); `show_frame`, `show_title_block`, `zones` ([A sheet's zones](drawing-views.md#a-sheets-zones)) (as they are when left out); `revision_table` (its rows and columns, null for none; as it is when left out); `properties` (the template's own properties, replacing its list; as they are when left out) | `drawing`, `sheet`; undo step `Edit title block of Sheet1 of Drawing1`; nothing changed is no undo step |

### Parameters and properties in drawings > Parameters in drawings' texts

- **Where.** A text note on the sheet (`add_drawing_annotation` `type`
  `text` without a view), a text drawn in a view (`text` with a view), a
  leader note (`note`) and a title block field's `text` (as
  `edit_drawing_title_block` and a template give it). In a note or a text
  the references are filled in, and its other names in braces where they
  name a property or a value a title block field takes ([Properties in
  drawings' notes and texts](#properties-in-drawings-notes-and-texts));
  other braces are its own words (`{own words}` stays as written). In a
  title block field the reference is one more of the names in braces
  beside `{title}`, `{material}` and the properties
  (`drawing_templates.rs`).

#### Drawing templates and revisions > The component a sheet shows

`{part_name}` and `{sheet_part_number}` follow the sheet, where `{name}` and
`{part_number}` are the drawing's component's on every sheet. Each view of
the sheet that is not hidden shows a component by the rule of its notes'
properties ([Properties in drawings' notes and
texts](parameters.md#properties-in-drawings-notes-and-texts), `view_component`):
an occurrence's, the one that holds every body of the view or Flat Pattern,
the drawing's for the whole; a derived view its base view's. When all show
the same component, in whichever occurrences, the two names are its name (the
drawing's component's as `{name}`) and its `Part number`, empty without one.
They are empty when the views show different components, when one cannot be
told (a view that is not drawn; a view of a linked design's drawing) and on a
sheet without views. A value of that name of the sheet, the template's own
property or the drawing's component's property goes first, as for any other
name: designs and templates could have one before the names came. Such a
property of a template or a sheet is kept and edited; `edit_drawing_title_block`
adds none. Notes and texts show the same values.

Classes: the revision commands and `edit_drawing_title_block` are the
model's; `save_drawing_template`, `import_drawing_template` and
`drawing_templates` read and write library folders (file IO). Templates
and revisions are saved, undone, compared and copied with a component's
drawings as the rest of a drawing.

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

### Drawing templates and revisions > Tests of templates and revisions

- `core/model-tests/drawing/src/blank_template_tests.rs`: a Blank sheet
  and a template without its frame drawn and exported to PDF, SVG and DXF
  without the groups left out, their views' area, the values kept; the
  options set and refused through `edit_drawing_title_block`; a template
  without the options read with both on.

### Views > Hidden views

**The sheets' contents.** The `drawings` query gives each sheet of a
drawing (not a cut sheet) `frame` and `title_block` (whether its
template draws them: true for the simple title block, the template's
`show_frame` and `show_title_block` otherwise; the title block editor's
Frame and Title block options set them, `edit_drawing_title_block`) and
`contents`: its views in their order (a parent before the views from
it), each `{"view", "type", "parent", "letter", "label", "hidden",
"annotations": [{"annotation", "type", "hidden"}]}`, worked out from the
definition alone (nothing is projected). `views` is the count. `items`
are the sheet's own items, on no view, in the order they
were made, each `{"annotation", "type"}` with the `drawing` query's type:
its text notes (`text`), surface finish symbols (`finish`), custom tables
(`custom_table`) and parameter tables (`parameter_table`); what is drawn on it (`line`, `arc`, `text`,
`hatch`), a circle an `arc` with `"circle": true`, a rectangle one item
`"type": "rectangle"` whose `sides` are the numbers of its four lines and
whose `annotation` is the first of them, as long as it has all four; and
the dimensions, center marks, centerlines, notes and balloons of what is
drawn (`linear`, `radius`, `center_mark`, …). A view's row has `items` of
its own, what is drawn in the view (`line`, `arc`, `rectangle`, `text`,
`hatch`; a hatch is always drawn in a view), as the sheet's. None of them
can be hidden alone. Leaders between views and inspection items are not
listed.

## Title block lines' Width and Pattern

A line of a template's title block has the Width and the
Pattern a line drawn on a sheet has, and a Pattern Scale of its own:

- **In the template.** A thin continuous line of scale 1 is its four
  numbers, `[x0, y0, x1, y1]`, as every line before, so that existing
  templates, designs and the built-in ones read, write and draw as
  before. Any other line is an object: `{"points": [x0, y0, x1, y1],
  "width": "thick", "pattern": "dashed", "pattern_scale": 2}`, `width`
  `thin` (left out), `thick` or `extra_thick`, `pattern` `continuous`
  (left out), `dashed`, `chain` (Center Line) or `phantom` (Long Dash
  Double Dot), `pattern_scale` more than 0 and at most 100 (1, left
  out). `edit_drawing_title_block`, `save_drawing_template`, the
  libraries' files, `drawing_templates` and the `drawing` query's
  `title_block_layout` keep them so; anything else is refused (another
  width or pattern, another key, a scale of 0 or more than 100).

## A sheet's zones

A template's `zones` (true; left out while false, so a template or a design
without it reads and writes as ever) marks the sheet's frame with zones:
fields named by a letter along the upright edges and a number along the level
ones, so that `A2` names a place on the sheet. `edit_drawing_title_block`
takes `zones` (as it is when left out), `save_drawing_template` keeps it, and
no built-in or imported template has it.

A sheet draws them as the group `zones`, after `frame`: thin ticks from the
frame outward 5 mm long where two fields meet, and each field's letter or
number 3.5 mm high in its middle, along all four edges (A4: the top and the
right only, as ISO 5457 has it). In a margin narrower than 5 mm they are as
much smaller; margins under 2 mm are refused with `zones`. Exports (PDF, SVG,
DXF, DWG) and prints have them as drawn. They change neither the views' area
nor anything else on the sheet. The zones stand along the frame: with
`show_frame` false there are none, and `edit_drawing_title_block` then keeps
none.

```json
{"cmd": "edit_drawing_title_block", "drawing": "D1", "zones": true,
 "title_block": {"width": 180, "height": 36}}
{"cmd": "edit_drawing_view", "drawing": "D1", "view": 3, "show_zone": true}
```

Code: `ZoneGrid` in `core/model/src/drawing/zones.rs`,
`SheetTemplate::zones_shown`, `DrawingView::show_zone`,
`DrawingSheet::zone_grid`, `DrawingSheet::zone_at`,
`DrawingSheet::label_in_zone`; `zones` in
`core/model-drawing/src/template.rs`, `section_middle` in
`core/model-drawing/src/compose.rs`; `label_zones` in
`core/model-api/src/drawing_view_zones.rs`. Tests:
`core/model-tests/drawing/src/zones_6959_tests.rs`,
`core/model-tests/drawing/src/zone_apart_7114_tests.rs`. The application:
[app/command-notes/drawing-zones.md](../../../../app/command-notes/drawing-zones.md).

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

### Drawing annotations' commands and queries > `drawing`

The `drawing` query gives the drawing's `sheets`, each with `name`,
`size`, `orientation`, `projection`, `width`, `height`, `title_block`,
`units`, `annotations`, `template` and `views` (each view's fields as the
view commands describe them: [Drawings in the
design](drawing-views.md#drawings-in-the-design) and the sections after
it). The sheet asked for is drawn: each view's `box` on the sheet (null
when it shows nothing), its `warnings`, or `error` (why it is not drawn:
`the body F9.b0 is gone` when nothing of its subject is left, `the
occurrence O3 is gone`, `its parent, view 2, is not drawn`, a kernel
failure) with `broken` and a 30 mm `box` about its place, so that it can
be picked and deleted; the sheet's `scale` (the first base view's) and
`warnings`; `title_fields`, `frame`, `title_box`, `title_block_layout` and
`revision_table_layout` ([`edit_drawing_title_block`](#edit_drawing_title_block)).
The drawing's settings: `decimals`, `text_height`, `standard`,
`decimal_separator`, `paper_units`, `label_height`, `center_pattern`,
`center_reach`, `letter_gap`, `sections_along_line`, `drag_box`, `grid`,
`snap_grid` ([Drawing settings](drawing-views.md#drawing-settings)),
and `extension_gap`, `line_widths`, `thin_width`, `thick_width`,
`extra_thick_width`, `widths`, `length_display`, `fraction_precision`,
`dimension_color` ([Drawing settings that annotations
follow](#drawing-settings-that-annotations-follow)); `revisions` and
`next_revision`; `datum_letters` (the letters of the model's and every
drawing's datum labels, what a frame can refer to).

### Sheets and title blocks > `edit_drawing_title_block`

```json
{"cmd": "edit_drawing_title_block", "drawing": "D1", "title_block": {"width": 180, "height": 36,
  "fields": [{"label": "CHECKED BY", "text": "{Checked By}", "at": [0, 30], "size": [50, 6],
              "align": "center", "label_height": 1.8}]},
 "properties": [{"name": "Checked By", "default": "QA"}]}
{"cmd": "edit_drawing_title_block", "drawing": "D1", "title_block": {"width": 180, "height": 40},
 "revision_table": {"rows": 3, "columns": [{"heading": "REV.", "width": 15}, {"heading": "CHANGE"},
   {"heading": "DATE", "width": 30}, {"heading": "APPROVED", "width": 35}]}}
{"cmd": "edit_drawing_title_block", "drawing": "D1", "title_block": {"width": 180, "height": 40},
 "revision_table": null}
```

Code: `TemplateField`, `FieldAlign`, `TemplateProperty`, `TITLE_NAMES`,
`property_name_problem`, `RevisionLayout` (`core/model/src/drawing/template_def.rs`),
`TitleBlock::properties` (`core/model/src/drawing/def.rs`), `title_block`,
`field_x`, `revision_table` (`core/model-drawing/src/template.rs`),
`title_value` (`core/model-api/src/drawing_templates.rs`). Classes: the
model's. Tests: `core/model-tests/drawing/src/title_block_tests.rs` (a
block edited, undone and refused; the simple block edited into a template;
`a_fields_align_and_label_height_are_drawn_in_every_output`),
`core/model-tests/drawing/src/template_tests.rs`
(`a_templates_own_property_is_filled_in_per_sheet_and_kept_when_saved`),
`core/model-tests/drawing/src/revision_table_5159_tests.rs` (an imported
template without a table given one: drawn above the block on the sheet and
in the PDF, SVG, DXF and DWG files, kept in the design file, by Save as
Template… and a drawing made from it, removed and undone in one step;
headings and widths drawn, kept and refused; Import Template… keeping a
drawing's columns), `core/model-tests/drawing/src/blank_template_tests.rs`
(the options set and refused), the tests in
`core/model-drawing/src/template.rs` and `template_import.rs`,
`tools/ui-drawing-title-block-test.sh`.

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

| Command | Fields | Result |
|---|---|---|
| `save_drawing_table_format` | `drawing`, `annotation` (a Bill of Materials, a Hole Table, a Bend Table, an Inspection Table or a Parameter Table) | `drawing`, `sheet`, `type`, `format`; the table's format kept for its kind in its sheet's copy of its template (a sheet of the simple title block takes a copy of the ISO template first, as `edit_drawing_title_block` does), replacing the kind's format; undo step `Save table format to template of Sheet1 of Drawing1` |
| `apply_drawing_table_format` | `drawing`, `annotation` | `drawing`, `annotation`; the table takes the template's format for its kind, every setting and its letters' height (a column format the template lacks cleared), its rows from its own view; it keeps its place, its header row put on the other side keeping its grid's lower left corner as Header Row does, and is docked only when the format is; undo step `Apply template format to Bill of Materials 3 of Drawing1`. Refused when the sheet's template keeps no format for its kind ("the sheet's template keeps no format for a Bill of Materials: …") |

- **The template.** `save_drawing_template` writes the formats with the
  rest of the sheet's template; `drawing_templates` lists them; a
  template chosen in `add_drawing`, `add_drawing_sheet` or
  `edit_drawing_sheet` brings them. The `drawing` query's sheet
  `template` gives `table_formats` (`{}` for none).
  `edit_drawing_title_block` takes `table_formats`, replacing them (`{}`
  for none), as they are when left out.

## The revision table's place

```json
{"cmd": "edit_drawing_title_block", "drawing": "D1", "title_block": {"width": 406.4, "height": 266.7},
 "revision_table": {"rows": 4, "place": "frame_top_right"}}
```

**What fits** (`SheetTemplate::fits`). The block fits in the frame without
the table's room. The table's whole box (all its rows and its header, 5 mm
each) fits in the frame and overlaps nothing the title block draws: its
outline, its lines, its fields' cells, its images and the projection
symbol (more than 0.05 mm into it). What is drawn counts, not the block's
whole box, so that a block as high as the frame with its cells along the
bottom takes a table in the corner, while a block whose top edge or a cell
would run through the table is refused.
