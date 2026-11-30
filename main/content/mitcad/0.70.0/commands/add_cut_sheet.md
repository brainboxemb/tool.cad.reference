{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "add_cut_sheet",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/add_cut_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/add_cut_sheet.json)

Cut sheets

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/add_cut_sheet.json)

## Native command JSON Schema

Adds a cut sheet to a component's Drawings folder (the root's when left out): its material's size and the parts it starts with, laid out. Result: drawing, name, component, parts (their ids), warnings. Its reference: model\_reference \{"command": "add\_cut\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_cut_sheet" ` | Yes |  |  |
| ` bodies ` | ` array ` of (` string \| object `) | No | The bodies it starts with as parts: each a body's uid or name, or \{"body", "occurrence", "count"\} with the occurrence path that places it and how many of it (the command's count when left out) |  |
| ` component ` | ` string ` | No | The component (uid or name) |  |
| ` count ` | ` integer ` | No | How many of each | minimum: ` 1 `; maximum: ` 1000 ` |
| ` flat ` | ` boolean ` | No | Each body's Flat Pattern as its part (its developed blank, outline and bend lines) instead of a face's outline; a sheet-metal body only, and no face | default: ` false ` |
| ` height ` | ` number ` | No | The material's height, mm (default 300) |  |
| ` kerf ` | ` number ` | No | The cutting beam's width, mm (0 to 10): the export moves outer outlines out and holes in by half of it |  |
| ` name ` | ` string ` | No | Its name; default the next free one |  |
| ` nest ` | ` boolean ` | No | The parts placed by simple automatic nesting | default: ` false ` |
| ` width ` | ` number ` | No | The material's width, mm (default 600) |  |


### Structure: ` bodies `

- ` Array item ` — ` string \| object `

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
  "description": "Adds a cut sheet to a component's Drawings folder (the root's when left out): its material's size and the parts it starts with, laid out. Result: drawing, name, component, parts (their ids), warnings. Its reference: model_reference {\"command\": \"add_cut_sheet\"}.",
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
      "description": "The bodies it starts with as parts: each a body's uid or name, or {\"body\", \"occurrence\", \"count\"} with the occurrence path that places it and how many of it (the command's count when left out)",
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
    "flat": {
      "default": false,
      "description": "Each body's Flat Pattern as its part (its developed blank, outline and bend lines) instead of a face's outline; a sheet-metal body only, and no face",
      "type": "boolean"
    },
    "height": {
      "description": "The material's height, mm (default 300)",
      "type": "number"
    },
    "kerf": {
      "description": "The cutting beam's width, mm (0 to 10): the export moves outer outlines out and holes in by half of it",
      "type": "number"
    },
    "name": {
      "description": "Its name; default the next free one",
      "type": "string"
    },
    "nest": {
      "default": false,
      "description": "The parts placed by simple automatic nesting",
      "type": "boolean"
    },
    "width": {
      "description": "The material's width, mm (default 600)",
      "type": "number"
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
| `add_cut_sheet` | `component` (uid or name; the root when left out), `name` (the next free `CutSheet<n>`), `width`, `height` (the material, mm; 600 × 300), `bodies` (parts to start with, below), `count` (1) | `drawing`, `name`, `component`, `parts` (their ids), `warnings`; undo step `Add CutSheet1` |

## Cut sheets

Example:

```json
[{"cmd": "add_cut_sheet", "width": 600, "height": 300,
  "bodies": ["Rib 3", "Spar"], "count": 2},
 {"cmd": "edit_cut_sheet_part", "drawing": "CutSheet1", "part": 2, "turn": 90},
 {"cmd": "export_cut_sheet", "drawing": "CutSheet1", "path": "ribs.dxf", "labels": true}]
```

Classes: the commands and the query are the model's, `export_cut_sheet`
writes a file (`classes.rs`); MCP's `model_export` takes `cut_sheet` (and
`labels`) to write one as DXF or SVG. Tests:
`core/model-drawing/src/cut_sheet_tests.rs` (a plate with two holes and
a slot seen with its edges twice and a seam: one outer loop and three
inner within 1e-6 mm; a blind hole; placing and turning; overlaps,
touching and nesting; the DXF and SVG read back with their layers and
sizes; a polyline as a spline; B-splines cut, turned and as Béziers; a
plate whose top is a cubic B-spline split by a seam: one spline again
with its degree, knots and control points within 1e-6 mm, read back from
the DXF as a `SPLINE` and written in the SVG as a cubic Bézier; the
spline turned with its part), `core/model-tests/drawing/src/cut_sheet_tests.rs`
(the commands and queries on the mock kernel: a part added with a count,
a parameter change, a deleted body marked missing, overlaps and parts
off the sheet, the generic drawing commands, undo, the design file, the
files written and read back), `tools/cli/tests/cut_sheet.json`
(`cli.cut_sheet`: a plate with two holes and a slot through OCCT, and a
plate whose top is a B-spline of degree 2, its control points on the
sheet),
`tools/ui-drawings-test.sh` (New Drawing › Cut Sheet, two bodies added,
DXF written).

## Bill of Materials kinds and the Sheet Metal list

**Flat Pattern parts on cut sheets.** `add_cut_sheet` and
`add_cut_sheet_parts` take `"flat": true`: each body's part is then its
Flat Pattern instead of a face's silhouette, a new kind of part (`flat` in
the file's part and in the queries): its developed blank from the body's
own Flat Pattern settings and side, its outline (each region's exterior
and holes, pieces of one line or circle joined again) as cut edges on
`CUT_OUTER` and `CUT_INNER`, and its bends' centre lines on `BEND_UP` and
`BEND_DOWN` as the Flat Pattern's DXF has them (in the SVG, layers of open
paths). A body in `bodies` may give its own `count`
(`{"body": "F6.b0", "count": 2}`). A flat part takes no `face` (refused in
`add_cut_sheet_parts` and `edit_cut_sheet_part`). Adding a body whose
pattern cannot be developed is refused with the reason; a flat part whose
body is gone or whose pattern can no longer be developed stays on the
sheet with a warning (`part 2 (Body1): ...`), as a missing part does. The
`cut_sheet` query's parts add `flat` and `bends` (their count), with
`geometry` `bend_lines` (`[{"line": [a, b], "up"}]` on the sheet);
`export_cut_sheet` answers `bends` too.

```json
[{"query": "parts_list", "properties": ["Kind"], "kind": ["Sheet metal"]},
 {"query": "sheet_metal_list"},
 {"cmd": "add_cut_sheet", "flat": true,
  "bodies": [{"body": "F3.b0", "count": 1}, {"body": "F6.b0", "count": 2}]}]
```

The application's Bill of Materials window has the filter and a Sheet
Metal tab ([app/COMMANDS.md](../../../app/COMMANDS.md), *Cut List and Bill
of Materials kinds*). Tests: `core/model-tests/sheet/src/bom_kind_tests.rs`
(the kinds of sheet-metal, imported, solid, mixed and subassembly
components, as the property, the rows and a search; the BOM Structure's
default, an override, a value refused, the filters; the Sheet Metal list of a
two-part assembly, one part placed twice; a cut sheet with two flat
patterns, one seen from its back, writing their developed outlines to DXF
and SVG, a solid refused and parts whose body is gone warned of),
`core/model-tests/build-frames/src/bom_kind_tests.rs` (a BUILD profile
Normal and a library cap Purchased, the user's choice over the library's),
`tools/ui-bom-kinds-test.sh` and `app.ui-windows-bom-kinds` (the shared
`tools/ui-scripts/bom-kinds.mitcad-ui`).

### Sheet process profiles > Cut sheets: kerf compensation and nesting

`add_cut_sheet` and `edit_cut_sheet` take `kerf` (mm, 0 to 10; 0 or left
out: none); the `drawing` query of a cut sheet gives it. `export_cut_sheet`
moves each loop's path half the kerf away from the material, outer loops
out and holes in (`cut_sheet::kerf_compensated`: each loop flattened, its
edges moved along their normals, corners mitred, a mitre longer than four
times the offset bevelled), so the beam leaves each part at its size.

`nest_cut_sheet` (and `add_cut_sheet` with `"nest": true`) places every
part by simple automatic nesting (`cut_sheet::nest`): each turned so that
its longer side lies along the sheet's width when it fits so, then in rows
from the sheet's lower left corner, the tallest first, `gap` (default 5 mm)
apart and from the edges. Parts that do not fit on the sheet are warned
about as before. One undo step, "Nest the parts of CutSheet1".

### Sheet process profiles > Flat Pack

`add_flat_pack` turns a box solid into the six plates of a laser-cut
box: the `flat_pack` feature (`features/flat_pack.rs`) and a cut sheet with its
plates nested (`add_cut_sheet` with `nest`), one undo step "Flat Pack".
The answer has the feature's `uid`, its `bodies`, the cut sheet's
`drawing` and its `warnings`. `width`, `height` and `kerf` are the cut
sheet's.
