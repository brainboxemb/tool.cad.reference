{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_cut_sheet",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_cut_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_cut_sheet.json)

Cut sheets

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_cut_sheet.json)

## Native command JSON Schema

Renames a cut sheet and changes its material, its kerf and its cutting settings. The parts stay where they are: a sheet nested before says that it is out of date until it is nested again. Its reference: model\_reference \{"command": "edit\_cut\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_cut_sheet" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The cut sheet: its id (D1) or name |  |
| ` cutting ` | ` object ` | No | The plasma torch's settings of the cut sheet's grbl program; add\_cut\_sheet: each left out takes its default, edit\_cut\_sheet: each left out stays as it is |  |
| ` grain ` | ` string ` | No | Which way the material's grain runs; along the width by default | enum: ` ["width", "height"] ` |
| ` height ` | ` number \| string ` | No | The material's height; mm or an expression |  |
| ` kerf ` | ` number \| string \| null ` | No | The width the cut takes away, mm (0 to 10; 0: none) or an expression, for every part; null: From Rules, each part's own Sheet Rules' kerf. Outer outlines are cut half of it outside, holes half of it inside |  |
| ` name ` | ` string ` | No | Its new name |  |
| ` offcut ` | ` object \| null ` | No | The offcut the first sheet is cut from: a closed sketch profile without holes; null for a whole sheet; further sheets are width by height |  |
| ` width ` | ` number \| string ` | No | The material's width; mm or an expression |  |


### Structure: ` cutting `

- ` cut_height ` — ` number `: The torch's height while it cuts, mm (1.5)
- ` feed ` — ` number `: The cut feed, mm/min (2000)
- ` lead_in ` — ` number `: The longest lead-in, mm (4)
- ` line_numbers ` — ` boolean `: N words on every line; default: ` false `
- ` pierce_delay ` — ` number `: How long it waits after it fires, s (0.5)
- ` pierce_height ` — ` number `: The torch's height while it pierces, mm (3.8)
- ` travel_height ` — ` number `: The height it moves across at, mm (10)
- ` units ` — ` string `: The program's units; enum: ` ["millimetres", "inches"] `

### Structure: ` offcut `

- ` region ` — ` string ` (required in this object): The profile's region key in the sketch
- ` sketch ` — ` string ` (required in this object): The sketch (F7)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_cut_sheet",
    "drawing": "D1",
    "width": 1220
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a cut sheet and changes its material, its kerf and its cutting settings. The parts stay where they are: a sheet nested before says that it is out of date until it is nested again. Its reference: model_reference {\"command\": \"edit_cut_sheet\"}.",
  "examples": [
    {
      "cmd": "edit_cut_sheet",
      "drawing": "D1",
      "width": 1220
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_cut_sheet"
    },
    "cutting": {
      "additionalProperties": false,
      "description": "The plasma torch's settings of the cut sheet's grbl program; add_cut_sheet: each left out takes its default, edit_cut_sheet: each left out stays as it is",
      "properties": {
        "cut_height": {
          "description": "The torch's height while it cuts, mm (1.5)",
          "type": "number"
        },
        "feed": {
          "description": "The cut feed, mm/min (2000)",
          "type": "number"
        },
        "lead_in": {
          "description": "The longest lead-in, mm (4)",
          "type": "number"
        },
        "line_numbers": {
          "default": false,
          "description": "N words on every line",
          "type": "boolean"
        },
        "pierce_delay": {
          "description": "How long it waits after it fires, s (0.5)",
          "type": "number"
        },
        "pierce_height": {
          "description": "The torch's height while it pierces, mm (3.8)",
          "type": "number"
        },
        "travel_height": {
          "description": "The height it moves across at, mm (10)",
          "type": "number"
        },
        "units": {
          "description": "The program's units",
          "enum": [
            "millimetres",
            "inches"
          ],
          "type": "string"
        }
      },
      "type": "object"
    },
    "drawing": {
      "description": "The cut sheet: its id (D1) or name",
      "type": "string"
    },
    "grain": {
      "description": "Which way the material's grain runs; along the width by default",
      "enum": [
        "width",
        "height"
      ],
      "type": "string"
    },
    "height": {
      "description": "The material's height; mm or an expression",
      "type": [
        "number",
        "string"
      ]
    },
    "kerf": {
      "description": "The width the cut takes away, mm (0 to 10; 0: none) or an expression, for every part; null: From Rules, each part's own Sheet Rules' kerf. Outer outlines are cut half of it outside, holes half of it inside",
      "type": [
        "number",
        "string",
        "null"
      ]
    },
    "name": {
      "description": "Its new name",
      "type": "string"
    },
    "offcut": {
      "additionalProperties": false,
      "description": "The offcut the first sheet is cut from: a closed sketch profile without holes; null for a whole sheet; further sheets are width by height",
      "properties": {
        "region": {
          "description": "The profile's region key in the sketch",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch (F7)",
          "type": "string"
        }
      },
      "required": [
        "sketch",
        "region"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "width": {
      "description": "The material's width; mm or an expression",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "edit_cut_sheet",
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

Cut sheets

| Command | Fields | Result |
|---|---|---|
| `edit_cut_sheet` | `drawing`, `name`, `width`, `height`, `grain`, `offcut` (null: a whole sheet), `kerf` (0: none; null: From Rules), `cutting` (the torch's settings that change; the others stay) | undo step `Rename CutSheet1` or `Edit CutSheet1` |

### Cut sheets > Kerf compensation on cut sheets

The **kerf** is the width the cut takes away. A cut sheet has its own, one
value for every part, or takes it **From Rules**: each part is then cut with
the `kerf` of its own body's [Sheet Rules](sheet-metal.md#sheet-process-profiles).
`add_cut_sheet` without `kerf` (or with null) and `edit_cut_sheet` with
`"kerf": null` choose From Rules; a number or an expression is the sheet's
own, 0 for none. A cut sheet saved without From Rules keeps its number, or
none, and its files stay as they were. The files, the plasma program, the
nesting and the queries take each part's kerf from one place
(`cut_sheets/kerf.rs`, `part_kerf`).

### Cut sheets > Cutting a cut sheet with a plasma torch

**The torch's settings** are kept with the cut sheet (`cutting` in the
file; the defaults when left out) and given by the `drawing` query of a
cut sheet as `cutting`: `feed` (mm/min, 2000), `pierce_height` (mm, 3.8),
`pierce_delay` (s, 0.5), `cut_height` (mm, 1.5), `travel_height` (mm,
10), `lead_in` (the longest lead-in, mm, 4), `units` (`millimetres` or
`inches`) and `line_numbers` (false). `add_cut_sheet` takes `cutting`
(each field left out its default); `edit_cut_sheet` takes `cutting` with
the fields that change (the others stay), one undo step `Edit CutSheet1`.
Refused in words: a feed of 0 or over 100000 mm/min, a cut height of 0 or
less, a pierce height below the cut height, a travel height not above the
pierce height or over 1000 mm, a pierce delay outside 0 to 60 s, a lead-in
outside 0 to 100 mm (`The pierce height must not be below the cut
height.`), and an unknown field.

```json
[{"query": "cut_sheet_cutting", "drawing": "CutSheet1", "geometry": false},
 {"cmd": "edit_cut_sheet", "drawing": "CutSheet1", "cutting": {"feed": 3000}},
 {"cmd": "post_cut_sheet", "drawing": "CutSheet1", "path": "sheet.nc"}]
```

Code: `core/model/src/drawing/cut_sheet_def.rs`,
`core/model-drawing/src/cut_sheet.rs` (`silhouette`, `kerf_compensated`,
`PartView::tears`), `core/model-drawing/src/bspline.rs`,
`core/model-api/src/cut_sheets.rs` (`flat_part_view`),
`core/model-api/src/cut_sheets/kerf.rs` (a part's kerf and the notes),
`core/model-api/src/cut_sheets/packing.rs` (the material, the nesting, what
is out of date),
`core/model-api/src/cut_sheets/cutting.rs`, `core/cam/src/sheet_cut.rs`,
`flat_dxf::outline_loops`, `flat_tears::collapsed`
(`core/model/src/sheet/`).
