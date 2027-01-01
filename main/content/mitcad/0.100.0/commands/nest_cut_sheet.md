{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "nest_cut_sheet",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/nest_cut_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/nest_cut_sheet.json)

Commands \> nest\_cut\_sheet

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/nest_cut_sheet.json)

## Native command JSON Schema

Nests the parts of a cut sheet by their outlines, the largest first: parts lie in the holes of others where they fit, one with a grain turns only along the sheet's, and the spacing is what is left between two cuts. Parts that do not fit go on to further cut sheets of the same size, one undo step; a part larger than the sheet refuses it (mitcad#7222). Result: drawing, sheets (each with its drawing, name, how many parts it has and how much of it they cover), warnings. Its reference: model\_reference \{"command": "nest\_cut\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "nest_cut_sheet" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The cut sheet: its id (D1) or name |  |
| ` edge ` | ` number \| string ` | No | The room from the sheet's edges when it is not gap; mm or an expression |  |
| ` gap ` | ` number \| string ` | No | The room between two cuts and from the edges; as nested last when left out, else 5 mm; mm or an expression |  |
| ` sheets ` | ` integer ` | No | The most sheets the parts may take (an offcut not counted); as many as needed when left out | minimum: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "nest_cut_sheet",
    "drawing": "D1",
    "gap": 5
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Nests the parts of a cut sheet by their outlines, the largest first: parts lie in the holes of others where they fit, one with a grain turns only along the sheet's, and the spacing is what is left between two cuts. Parts that do not fit go on to further cut sheets of the same size, one undo step; a part larger than the sheet refuses it (mitcad#7222). Result: drawing, sheets (each with its drawing, name, how many parts it has and how much of it they cover), warnings. Its reference: model_reference {\"command\": \"nest_cut_sheet\"}.",
  "examples": [
    {
      "cmd": "nest_cut_sheet",
      "drawing": "D1",
      "gap": 5
    }
  ],
  "properties": {
    "cmd": {
      "const": "nest_cut_sheet"
    },
    "drawing": {
      "description": "The cut sheet: its id (D1) or name",
      "type": "string"
    },
    "edge": {
      "description": "The room from the sheet's edges when it is not gap; mm or an expression",
      "type": [
        "number",
        "string"
      ]
    },
    "gap": {
      "description": "The room between two cuts and from the edges; as nested last when left out, else 5 mm; mm or an expression",
      "type": [
        "number",
        "string"
      ]
    },
    "sheets": {
      "description": "The most sheets the parts may take (an offcut not counted); as many as needed when left out",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "nest_cut_sheet",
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

### nest_cut_sheet

```json
{"cmd": "nest_cut_sheet","drawing":"CutSheet1","gap":5}
```

Nests every part of the cut sheet `drawing` with [Nest
Parts](manufacturing.md#a-nests-layout)' engine (`add_cut_sheet` with
`"nest": true` does the same): the parts largest first, by their true
outlines, each on the first sheet where it fits at its lowest, then leftmost
place, also inside the holes of others.

| Field | |
|---|---|
| `drawing` | the cut sheet |
| `gap` | the room between the parts, mm or an expression, not negative; left out as it was nested last, 5 mm the first time |
| `edge` | the room from the sheet's edges; left out the same as a `gap` given, else as it was nested last |
| `sheets` | the most sheets there are, at least 1; left out: as many as needed. An offcut is not counted |

What is packed is the path of each part's cut ([its
kerf](manufacturing.md#kerf-compensation-on-cut-sheets)), so `gap` and `edge`
are the material left between two cuts and beside the sheet's edges: parts
`gap` 5 cut with a kerf of 1.5 lie 6.5 mm apart, and a wide kerf never cuts
into the neighbor.

A part with a grain (its own `grain`, else a BUILD panel's) turns only so that
it runs along the sheet's `grain`; the others take any quarter turn. A cut
sheet with an `offcut` fills it first; its further sheets are whole ones of
`width` × `height`.

**Further sheets.** Parts that do not fit on the sheet go on to further cut
sheets of the same size, kerf and settings, made in the same undo step beside
it (`CutSheet2`, `CutSheet3`, …, or the sheet's own name with a number); each
part keeps its id. None is left past the edge: a part larger than an empty
sheet refuses the nesting (`A component is larger than the sheet, with its
grain and the room from the edges: make the sheet larger.`), and so do parts
that need more than `sheets` (`The components need more sheets than there are:
allow more sheets or make them larger.`). A part whose outline cannot be
worked out keeps its place. In the application's job a nesting that takes long
shows how far it has come, and Cancel leaves the design as it was.

The answer: `drawing`, `sheets` (this one first, then the further ones, each
`{"drawing", "name", "parts", "used"}`: how many parts it has and how much of
it they cover, 0 to 1) and all their `warnings`. One undo step, "Nest the
components of CutSheet1". What the layout was nested with is kept, and `cut_sheet`
says when it is [out of date](manufacturing.md#a-cut-sheets-lengths). A layout
saved in a design stays as it is until it is nested again.

Code: `core/model-api/src/cut_sheets/packing.rs` (`nest_sheet`),
`core/model-drawing/src/nesting.rs`. Tests:
`core/model-tests/sheet/src/cut_sheet_system_7222_tests.rs` (mock kernel) and
`cli.nest_flat_patterns_job` (OCCT: three bent parts whose rules have a kerf
nested and written as DXF, a small part in the hole of a large one, and the
files of cut sheets saved with a kerf of their own, or none, byte for byte).


## Cut sheets

| Command | Fields | Result |
|---|---|---|
| `add_cut_sheet` | `component` (uid or name; the root when left out), `name` (the next free `CutSheet<n>`), `width`, `height` (the material; 600 × 300 mm), `grain` (`width`, the default, or `height`: which way the material's grain runs), `offcut` (`{"sketch", "region"}`: a closed sketch profile the sheet is cut from; `width` and `height` are then the further sheets'), `bodies` (parts to start with, below), `count` (1), `flat` (the bodies' Flat Patterns, [below](#flat-pattern-parts-marks-and-tears)), `kerf` (0 to 10 mm, 0 for none; null or left out: From Rules, [below](#kerf-compensation-on-cut-sheets)), `nest` (place the parts by [`nest_cut_sheet`](sheet-metal.md#nest_cut_sheet)'s nesting, those that do not fit on further cut sheets), `gap`, `edge` and `sheets` (as `nest_cut_sheet`'s), `cutting` (the plasma torch's settings, each field left out its default) | `drawing`, `name`, `component`, `parts` (their ids), `sheets` (as `nest_cut_sheet`'s), `warnings`; undo step `Add CutSheet1` |
| `edit_cut_sheet` | `drawing`, `name`, `width`, `height`, `grain`, `offcut` (null: a whole sheet), `kerf` (0: none; null: From Rules), `cutting` (the torch's settings that change; the others stay) | undo step `Rename CutSheet1` or `Edit CutSheet1` |
| `add_cut_sheet_parts` | `drawing`, `bodies`, `face` (a planar face of the one body given; its largest when left out), `count` (1 to 1000), `at` (where the first one's middle goes; each in a free place of the sheet when left out, the highest, then leftmost, 5 mm between the cuts, beside the sheet when none is left), `flat`, `marks` | `parts`, `warnings`; undo step `Add component 3 to CutSheet1` or `Add 4 components to CutSheet1` |
| `edit_cut_sheet_part` | `drawing`, `part`, `place` or `move` (`[dx, dy]`), `rotation` (degrees) or `turn` (degrees more: 90 a quarter turn left, -90 right), `face` (null: the largest), `marks` (in place of the part's), `grain` (`length`, `width` or `free`; null: a BUILD panel's own, else free) | undo step `Move component 3 of CutSheet1`, `Turn component 3 of CutSheet1` or `Edit component 3 of CutSheet1` |
| `delete_cut_sheet_parts` | `drawing`, `parts` (ids) | `deleted`; undo step `Delete component 3 of CutSheet1` or `Delete 2 components of CutSheet1` |
| `export_cut_sheet` | `drawing`, `path`, `format` (`dxf` or `svg`; from the extension when left out), `labels` (false), `units` (a DXF file's length unit; the design's when left out, [DXF units](import-export.md#the-length-unit-of-dxf-files)) | `path`, `format`, `parts` (written), `outer`, `inner` (loops written), `labels`, `width`, `height`, `units` (a DXF file's unit; null for SVG), `bends`, `kerf`, `kerf_from_rules`, `kerf_notes`, `warnings` |
| `post_cut_sheet` | `drawing`, `path`, `cutting` and `kerf` in place of the cut sheet's (nothing kept) | the `cut_sheet_cutting` answer without the paths, with `path` and `lines`; writes the plasma program ([below](#cutting-a-cut-sheet-with-a-plasma-torch)); no undo step |

### Cut sheets > Cut sheet parts

A **part** is a body seen along the normal of one of its planar faces,
from outside the body: its largest planar face unless one is chosen (of
faces as large, the one facing up most: +Z, then +Y, then +X). Its
outline is the body's silhouette along that normal: the outer boundary
of its whole extent and the holes and cut-outs that go through it, so a
through hole is one inner loop however many faces its wall has, and a
blind hole or a pocket is none. Each part has an id (from 1, unique on
the cut sheet), a `place`, where the middle of its outline's box lies on
the sheet (millimetres from the sheet's lower left corner), and a
`rotation` about that middle (degrees counter-clockwise), so a part that
grows or shrinks stays where it was put. A count adds that many parts
(2 × Rib 3: two parts of the same body). Parts are moved and turned by
hand, or nested by `nest_cut_sheet` ([Cut sheets: kerf compensation and
nesting](sheet-metal.md#nest_cut_sheet)). A part
whose body (or the occurrence placing it) is gone stays on the sheet,
marked as missing; one whose face is gone or not planar says why. A part,
its face and the sketches marked on it follow the model as a drawing's
picks do: an occurrence moved to another parent, a component copied with
its cut sheet, replaced, saved as a design with a link in its place, or
its history discarded.

### Cut sheets > A cut sheet's lengths

Nothing moves by itself. A nested cut sheet keeps what it was nested with
(`nested` in the file: the material's box, the spacing, the edge clearance,
each part's size and kerf), and `out_of_date` says what is another size
since: `The sheet's size has changed since its components were nested.`,
`The spacing has changed since the components were nested.`, `A component
has another size than when it was nested.`, `The kerf has changed since the
components were nested.` `nest_cut_sheet` with the `drawing` alone nests it
again with its lengths as they are now. An older layout
was kept without this: `nested` is false and it is never out of date until
it is nested again.

### Nest Parts > A nest's layout

`nest_parts` works the layout out and keeps it as it is, one undo step:

- The packing (`mitcad_model_drawing::nesting::nest`, the one engine cut
  sheets are nested with too, [`nest_cut_sheet`](sheet-metal.md#nest_cut_sheet)):
  the parts largest
  first, each on the first sheet in use where it fits at its lowest,
  then leftmost place, `spacing` from every other part and `edge` from
  its stock's boundary, its material within the stock's contour (a
  concave offcut too). Offcuts are in use from the start, so they fill
  before new sheets are taken; a new sheet is the stock size left that
  the parts that follow fill best. A part with grain turns only so that
  its grain runs along its stock's; a free part takes any quarter turn.
  Stocks of both grains are packed one grain at a time, the offcuts'
  grain first. No part goes into another's hole: the router cuts the
  sheet's outlines in no set order, and what a cut hole held would be loose.
