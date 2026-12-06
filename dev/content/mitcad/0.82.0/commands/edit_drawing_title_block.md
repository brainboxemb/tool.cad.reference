{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "edit_drawing_title_block",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/edit_drawing_title_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/edit_drawing_title_block.json)

Drawing templates of one's own: sizes, images and the title block

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/edit_drawing_title_block.json)

## Native command JSON Schema

Sets a sheet's title block as the title block editor leaves it: its size, lines, fields and images, kept in the sheet's copy of its template, and whether the template draws its frame and its title block. Its reference: model\_reference \{"command": "edit\_drawing\_title\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing_title_block" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` title_block ` | ` object ` | Yes | The title block in the frame's lower right corner, mm from its lower left corner (model\_reference \{"section": "Drawing templates of one's own: sizes, images and the title block (mitcad#1625)"\}) |  |
| ` sheet ` | ` integer ` | No | The sheet, from 0 (default 0) | minimum: ` 0 ` |
| ` show_frame ` | ` boolean ` | No | Whether the sheet's template draws its frame (mitcad#2325); as it is when left out |  |
| ` show_title_block ` | ` boolean ` | No | Whether the sheet's template draws its title block, its fields and the revision table (mitcad#2325); as it is when left out. A sheet without a title block is refused unless this is true |  |


### Structure: ` title_block `

- ` fields ` — ` array ` of (` object `): Its fields: a label and the value shown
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
  "description": "Sets a sheet's title block as the title block editor leaves it: its size, lines, fields and images, kept in the sheet's copy of its template, and whether the template draws its frame and its title block. Its reference: model_reference {\"command\": \"edit_drawing_title_block\"}.",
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
    "title_block": {
      "additionalProperties": false,
      "description": "The title block in the frame's lower right corner, mm from its lower left corner (model_reference {\"section\": \"Drawing templates of one's own: sizes, images and the title block (mitcad#1625)\"})",
      "properties": {
        "fields": {
          "description": "Its fields: a label and the value shown",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Drawing templates of one's own: sizes, images and the title block

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_title_block` | `drawing`, `sheet` (0), `title_block`: the whole block as a template has it (`width`, `height`, `lines`, `fields`, `images`, `projection_symbol`); `show_frame`, `show_title_block` (as they are when left out; mitcad#2325) | `drawing`, `sheet`; undo step `Edit title block of Sheet1 of Drawing1`; nothing changed is no undo step |

## Drawing templates of one's own: sizes, images and the title block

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

- `edit_drawing_title_block` sets the options when given; a sheet whose
  template has no title block is refused unless the command puts the
  block back (`Sheet1 of Drawing1 has no title block: its template Blank
  leaves it out (show_title_block true puts it back)`).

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

## Parameters in drawings' texts

- **Where.** A text note on the sheet (`add_drawing_annotation` `type`
  `text` without a view), a text drawn in a view (`text` with a view), a
  leader note (`note`) and a title block field's `text` (as
  `edit_drawing_title_block` and a template give it). In a note or a text
  only the references are filled in: its other braces are its own words
  (`{title}` stays `{title}`). In a title block field the reference is one
  more of the names in braces beside `{title}`, `{material}` and the
  properties (`drawing_templates.rs`), whose meaning does not change.

## Hidden views and annotations, and the sheets' contents

**The sheets' contents.** The `drawings` query gives each sheet of a
drawing (not a cut sheet) `frame` and `title_block` (whether its
template draws them: true for the simple title block, the template's
`show_frame` and `show_title_block` otherwise; the title block editor's
Frame and Title block options set them, `edit_drawing_title_block`) and
`contents`: its views in their order (a parent before the views from
it), each `{"view", "type", "parent", "letter", "label", "hidden",
"annotations": [{"annotation", "type", "hidden"}]}`, worked out from the
definition alone (nothing is projected). `views` stays the count.
