{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "add_cut_sheet",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/add_cut_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/add_cut_sheet.json)

Cut sheets

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/add_cut_sheet.json)

## Native command JSON Schema

Adds a cut sheet to a component's Drawings folder (the root's when left out): its material's size and the parts it starts with, laid out. Result: drawing, name, component, parts (their ids), sheets (each cut sheet made with its drawing, name, how many parts it has and how much of it they cover), warnings. Its reference: model\_reference \{"command": "add\_cut\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_cut_sheet" ` | Yes |  |  |
| ` bodies ` | ` array ` of (` string \| object `) | No | The bodies it starts with as parts: each a body's uid or name, or \{"body", "occurrence", "count", "grain"\} with the occurrence path that places it, how many of it (the command's count when left out) and its grain (length, width or free; a BUILD panel's own, else free, when left out) |  |
| ` component ` | ` string ` | No | The component (uid or name) |  |
| ` count ` | ` integer ` | No | How many of each | minimum: ` 1 `; maximum: ` 1000 ` |
| ` cutting ` | ` object ` | No | The plasma torch's settings of the cut sheet's grbl program; add\_cut\_sheet: each left out takes its default, edit\_cut\_sheet: each left out stays as it is |  |
| ` edge ` | ` number \| string ` | No | The room from the sheet's edges when it is not gap; mm or an expression |  |
| ` flat ` | ` boolean ` | No | Each body's Flat Pattern as its part (its developed blank, outline and bend lines) instead of a face's outline; a sheet-metal body only, and no face | default: ` false ` |
| ` gap ` | ` number \| string ` | No | The room between two cuts and from the edges; as nested last when left out, else 5 mm; mm or an expression |  |
| ` grain ` | ` string ` | No | Which way the material's grain runs; along the width by default | enum: ` ["width", "height"] ` |
| ` height ` | ` number \| string ` | No | The material's height (default 300); mm or an expression |  |
| ` kerf ` | ` number \| string \| null ` | No | The width the cut takes away, mm (0 to 10; 0: none) or an expression, for every part; null: From Rules, each part's own Sheet Rules' kerf. Outer outlines are cut half of it outside, holes half of it inside |  |
| ` name ` | ` string ` | No | Its name; default the next free one |  |
| ` nest ` | ` boolean ` | No | The parts nested by their outlines; those that do not fit go on to further cut sheets of the same size | default: ` false ` |
| ` offcut ` | ` object ` | No | The offcut the first sheet is cut from: a closed sketch profile without holes; further sheets are width by height |  |
| ` sheets ` | ` integer ` | No | The most sheets the parts may take (an offcut not counted); as many as needed when left out | minimum: ` 1 ` |
| ` width ` | ` number \| string ` | No | The material's width (default 600); mm or an expression |  |


### Structure: ` bodies `

- ` Array item ` — ` string \| object `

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
    "cmd": "add_cut_sheet",
    "height": 1220,
    "name": "Plywood 12",
    "width": 2440
  },
  {
    "bodies": [
      "Side",
      {
        "body": "Shelf",
        "occurrence": "O2"
      }
    ],
    "cmd": "add_cut_sheet",
    "count": 2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a cut sheet to a component's Drawings folder (the root's when left out): its material's size and the parts it starts with, laid out. Result: drawing, name, component, parts (their ids), sheets (each cut sheet made with its drawing, name, how many parts it has and how much of it they cover), warnings. Its reference: model_reference {\"command\": \"add_cut_sheet\"}.",
  "examples": [
    {
      "cmd": "add_cut_sheet",
      "height": 1220,
      "name": "Plywood 12",
      "width": 2440
    },
    {
      "bodies": [
        "Side",
        {
          "body": "Shelf",
          "occurrence": "O2"
        }
      ],
      "cmd": "add_cut_sheet",
      "count": 2
    }
  ],
  "properties": {
    "bodies": {
      "description": "The bodies it starts with as parts: each a body's uid or name, or {\"body\", \"occurrence\", \"count\", \"grain\"} with the occurrence path that places it, how many of it (the command's count when left out) and its grain (length, width or free; a BUILD panel's own, else free, when left out)",
      "items": {
        "type": [
          "string",
          "object"
        ]
      },
      "type": "array"
    },
    "cmd": {
      "const": "add_cut_sheet"
    },
    "component": {
      "description": "The component (uid or name)",
      "type": "string"
    },
    "count": {
      "description": "How many of each",
      "maximum": 1000,
      "minimum": 1,
      "type": "integer"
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
    "edge": {
      "description": "The room from the sheet's edges when it is not gap; mm or an expression",
      "type": [
        "number",
        "string"
      ]
    },
    "flat": {
      "default": false,
      "description": "Each body's Flat Pattern as its part (its developed blank, outline and bend lines) instead of a face's outline; a sheet-metal body only, and no face",
      "type": "boolean"
    },
    "gap": {
      "description": "The room between two cuts and from the edges; as nested last when left out, else 5 mm; mm or an expression",
      "type": [
        "number",
        "string"
      ]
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
      "description": "The material's height (default 300); mm or an expression",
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
      "description": "Its name; default the next free one",
      "type": "string"
    },
    "nest": {
      "default": false,
      "description": "The parts nested by their outlines; those that do not fit go on to further cut sheets of the same size",
      "type": "boolean"
    },
    "offcut": {
      "additionalProperties": false,
      "description": "The offcut the first sheet is cut from: a closed sketch profile without holes; further sheets are width by height",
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
      "type": "object"
    },
    "sheets": {
      "description": "The most sheets the parts may take (an offcut not counted); as many as needed when left out",
      "minimum": 1,
      "type": "integer"
    },
    "width": {
      "description": "The material's width (default 600); mm or an expression",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "add_cut_sheet",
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

Cut sheets

| Command | Fields | Result |
|---|---|---|
| `add_cut_sheet` | `component` (uid or name; the root when left out), `name` (the next free `CutSheet<n>`), `width`, `height` (the material; 600 × 300 mm), `grain` (`width`, the default, or `height`: which way the material's grain runs), `offcut` (`{"sketch", "region"}`: a closed sketch profile the sheet is cut from; `width` and `height` are then the further sheets'), `bodies` (parts to start with, below), `count` (1), `flat` (the bodies' Flat Patterns, [below](#flat-pattern-parts-marks-and-tears)), `kerf` (0 to 10 mm, 0 for none; null or left out: From Rules, [below](#kerf-compensation-on-cut-sheets)), `nest` (place the parts by [`nest_cut_sheet`](sheet-metal.md#nest_cut_sheet)'s nesting, those that do not fit on further cut sheets), `gap`, `edge` and `sheets` (as `nest_cut_sheet`'s), `cutting` (the plasma torch's settings, each field left out its default) | `drawing`, `name`, `component`, `parts` (their ids), `sheets` (as `nest_cut_sheet`'s), `warnings`; undo step `Add CutSheet1` |

### Commands > add_flat_pack

Turns a box solid into the six plates of a laser-cut box: the
[flat_pack](#flat_pack) feature and a cut sheet with its plates nested
(`add_cut_sheet` with `nest`), one undo step "Flat Pack". `body` and
`thickness` are needed; `inside`, `finger_width` and `clearance` are the
feature's; `width`, `height` and `kerf` (0 to 10 mm) are the cut sheet's, as
[`add_cut_sheet`](manufacturing.md#cut-sheets) takes them (the plates have no
Sheet Rules, so without `kerf` the cut sheet says that it needs one).
The answer has the feature's `uid`, its `bodies`, the cut sheet's `drawing`
and its `warnings`. A refused Flat Pack leaves nothing. In the application,
Flat Pack is offered for laser sheet only ([sheet_process](#sheet_process)).

### Commands > nest_cut_sheet

Nests every part of the cut sheet `drawing` with [Nest
Parts](manufacturing.md#a-nests-layout)' engine (`add_cut_sheet` with
`"nest": true` does the same): the parts largest first, by their true
outlines, each on the first sheet where it fits at its lowest, then leftmost
place, also inside the holes of others.

## Bills of Materials

```json
[{"query": "parts_list", "properties": ["Kind"], "kind": ["Sheet part"]},
 {"query": "sheet_metal_list"},
 {"cmd": "add_cut_sheet", "flat": true,
  "bodies": [{"body": "F3.b0", "count": 1}, {"body": "F6.b0", "count": 2}]}]
```

The application's Bill of Materials window has the kind and structure
filters, the views, Group identical parts and a Sheet Metal tab
([app/COMMANDS.md](../../../../app/COMMANDS.md), *Cut List and Bill of
Materials kinds*, *BOM Structure and the Bill of Materials' views*).
Tests: `core/model-tests/sheet/src/bom_kind_tests.rs` (the kinds of
sheet-metal, imported, solid, mixed and subassembly components, as the
property, the rows and a search; the BOM Structure's default, an override,
a value refused, the filters; the Sheet Metal list of a two-part assembly,
one part placed twice; a cut sheet with two flat patterns, one seen from
its back, writing their developed outlines to DXF and SVG, a solid refused
and parts whose body is gone warned of),
`core/model-tests/build-frames/src/bom_kind_tests.rs` (a BUILD profile
Normal and a library cap Purchased, the user's choice over the library's),
`core/model-tests/drawing/src/bom_structure_tests.rs` (a small assembly
with one component of each structure: the structured and parts-only
views' rows, quantities, numbers, masses and totals, a structure changed;
a drawing's parts list at both levels and its balloons),
`core/model-tests/build-frames/src/bom_group_view_tests.rs` (four placed
library profiles, three equal, and an equal one made by hand: five rows in
the parts-only view, two grouped; the structured view combining siblings
only; a Reference kept apart), `core/model-tests/assembly/src/bom_edit_3538_tests.rs`,
`core/model-tests/links/src/bom_supplier_3538_tests.rs`,
`tools/ui-bom-kinds-test.sh`, `app.ui-windows-bom-kinds`,
`tools/ui-bom-structure-test.sh`, `app.ui-windows-bom-structure` (the
shared `tools/ui-scripts/bom-structure.mitcad-ui`: a subassembly set to
Inseparable, Phantom and Reference and both views changing, Group
identical parts in Parts only and Structured), `tools/ui-bom-edit-test.sh`.

## Cut sheets

```json
[{"cmd": "add_cut_sheet", "width": 600, "height": 300,
  "bodies": ["Rib 3", "Spar"], "count": 2},
 {"cmd": "edit_cut_sheet_part", "drawing": "CutSheet1", "part": 2, "turn": 90},
 {"cmd": "export_cut_sheet", "drawing": "CutSheet1", "path": "ribs.dxf", "labels": true}]
```

### Cut sheets > Flat Pattern parts, marks and tears

- **Flat Pattern parts.** `add_cut_sheet` and `add_cut_sheet_parts` take
  `"flat": true`: each body's part is then its Flat Pattern instead of a
  face's silhouette (`flat` in the file's part and in the queries): its
  developed blank from the body's own Flat Pattern settings and side, its
  outline (each region's exterior and holes, pieces of one line or circle
  joined again) as cut edges on `CUT_OUTER` and `CUT_INNER`, and its
  bends' centre lines on `BEND_UP` and `BEND_DOWN` as the Flat Pattern's
  DXF has them (in the SVG, layers of open paths). A flat part takes no
  `face` (refused in `add_cut_sheet_parts` and `edit_cut_sheet_part`).
  Adding a body whose pattern cannot be developed is refused with the
  reason; a flat part whose body is gone or whose pattern cannot be
  developed stays on the sheet with a warning (`component 2 (Body1): ...`), as
  a missing part does. `export_cut_sheet` answers `bends` too. Example:
  [Bill of Materials kinds and the Sheet Metal
  list](drawing-annotations.md#bills-of-materials).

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

With `"flat": true`, `"nest": true` and each body's `count`,
`add_cut_sheet` lays sheet-metal parts with their copies out at once, on
further cut sheets of the same size when one does not hold them:

```json
{"cmd": "add_cut_sheet", "flat": true, "width": 2500, "height": 1250,
 "kerf": 1.5, "nest": true, "gap": 6,
 "bodies": [{"body": "F3.b0", "count": 2}, {"body": "F6.b0", "count": 1}]}
```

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

### Panelize > Panelize's Sheet Parts

A [Panelize](#panelize) with `sheet_parts: true` makes each panel a sheet
part of one panel, so that it is listed with its dimensions in the
`sheet_metal_list` query (the Bill of Materials' Sheet Parts tab), goes
onto cut sheets with `add_cut_sheet`'s `flat` and is nested like any other
sheet part. Left out it is false: the Panelize makes plain bodies. The
Panelize panel of the app has it on for a new Panelize.
