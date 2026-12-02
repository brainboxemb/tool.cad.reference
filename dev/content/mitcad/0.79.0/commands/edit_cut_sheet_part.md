{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "edit_cut_sheet_part",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/edit_cut_sheet_part.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/edit_cut_sheet_part.json)

Cut sheets

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/edit_cut_sheet_part.json)

## Native command JSON Schema

Moves, turns or reorients a part; what is given changes. Its reference: model\_reference \{"command": "edit\_cut\_sheet\_part"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_cut_sheet_part" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The cut sheet: its id (D1) or name |  |
| ` part ` | ` integer ` | Yes | The part by its id |  |
| ` face ` | ` string \| null ` | No | A planar face of its body it is seen along, by its topological name; null for the largest |  |
| ` marks ` | ` array ` of (` object `) | No | Sketches whose curves and texts are engraved or scored on the part, laid along the face it is seen along |  |
| ` move ` | ` array ` of (` number `) | No | Moved by this: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` place ` | ` array ` of (` number `) | No | Its new place: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` rotation ` | ` number ` | No | Its angle, degrees counter-clockwise |  |
| ` turn ` | ` number ` | No | Turned by this many degrees more (90: a quarter turn left) |  |


### Structure: ` marks `

- ` Array item ` — ` object `
    - ` kind ` — ` string ` (required in this object): Engraved or scored; enum: ` ["engrave", "score"] `
    - ` sketch ` — ` string ` (required in this object): A sketch by its uid (F9)

### Structure: ` move `

- ` Array item ` — ` number `

### Structure: ` place `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_cut_sheet_part",
    "drawing": "D1",
    "part": 2,
    "turn": 90
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves, turns or reorients a part; what is given changes. Its reference: model_reference {\"command\": \"edit_cut_sheet_part\"}.",
  "examples": [
    {
      "cmd": "edit_cut_sheet_part",
      "drawing": "D1",
      "part": 2,
      "turn": 90
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_cut_sheet_part"
    },
    "drawing": {
      "description": "The cut sheet: its id (D1) or name",
      "type": "string"
    },
    "face": {
      "description": "A planar face of its body it is seen along, by its topological name; null for the largest",
      "type": [
        "string",
        "null"
      ]
    },
    "marks": {
      "description": "Sketches whose curves and texts are engraved or scored on the part, laid along the face it is seen along",
      "items": {
        "additionalProperties": false,
        "properties": {
          "kind": {
            "description": "Engraved or scored",
            "enum": [
              "engrave",
              "score"
            ],
            "type": "string"
          },
          "sketch": {
            "description": "A sketch by its uid (F9)",
            "type": "string"
          }
        },
        "required": [
          "sketch",
          "kind"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "move": {
      "description": "Moved by this: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "part": {
      "description": "The part by its id",
      "type": "integer"
    },
    "place": {
      "description": "Its new place: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "rotation": {
      "description": "Its angle, degrees counter-clockwise",
      "type": "number"
    },
    "turn": {
      "description": "Turned by this many degrees more (90: a quarter turn left)",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "part"
  ],
  "title": "edit_cut_sheet_part",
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
| `edit_cut_sheet_part` | `drawing`, `part`, `place` or `move` (`[dx, dy]`), `rotation` (degrees) or `turn` (degrees more: 90 a quarter turn left, -90 right), `face` (null: the largest) | undo step `Move part 3 of CutSheet1`, `Turn part 3 of CutSheet1` or `Edit part 3 of CutSheet1` |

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

### Sheet process profiles > Marks, profile layers and Flat Pack editing

A cut sheet's part takes `marks` (`add_cut_sheet_parts` with the parts,
`edit_cut_sheet_part` in place of the part's): `[{"sketch":"F9","kind":"engrave"}]`,
`kind` `engrave` or `score`. Each sketch's curves and text outlines
(construction curves left out) are laid on the part along the face it is
seen along (on a Flat Pattern part, in its fixed panel's plane, mirrored
for a back view) and placed with it; `export_cut_sheet` writes them on the
part's profile's engrave and score layers (`ENGRAVE`, `SCORE` for laser
sheet and metal; `PRINT`, `SCORE` for board) and as SVG layers. A Flat
Pattern part's bend lines take its profile's bend layers (`BEND_UP` and
`BEND_DOWN` for metal, `CREASE` and `CREASE_REVERSE` for board, `SCORE` for
laser sheet), and a kerf bend's slits are cut on `CUT_INNER` in place of its
line. A part's profile is its body's sheet rules', else its component's
material's, else metal. The Materials window's **Sheet Process** (By Class,
naming the class's, or Metal, Board, Laser Sheet) sets a material's
`sheet_process` (`edit_material`). `export_die_line` takes `marks` too, laid on the
Flat Pattern's fixed panel.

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
