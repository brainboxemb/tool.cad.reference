{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "nest_cut_sheet",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/nest_cut_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/nest_cut_sheet.json)

Sheet process profiles \> Cut sheets: kerf compensation and nesting

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/nest_cut_sheet.json)

## Native command JSON Schema

Places every part of a cut sheet by simple automatic nesting: each turned so its longer side lies along the sheet's width, in rows from the lower left corner, the tallest first (mitcad#1939). Result: drawing, warnings. Its reference: model\_reference \{"command": "nest\_cut\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "nest_cut_sheet" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The cut sheet: its id (D1) or name |  |
| ` gap ` | ` number ` | No | The room between parts and from the edges, mm; 5 when left out |  |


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
  "description": "Places every part of a cut sheet by simple automatic nesting: each turned so its longer side lies along the sheet's width, in rows from the lower left corner, the tallest first (mitcad#1939). Result: drawing, warnings. Its reference: model_reference {\"command\": \"nest_cut_sheet\"}.",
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
    "gap": {
      "description": "The room between parts and from the edges, mm; 5 when left out",
      "type": "number"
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

### Cut sheets: kerf compensation and nesting

`add_cut_sheet` and `edit_cut_sheet` take `kerf` (mm, 0 to 10; 0 or left
out: none); the `drawing` query of a cut sheet gives it. `export_cut_sheet`
moves each loop's path half the kerf away from the material, outer loops
out and holes in (`cut_sheet::kerf_compensated`: each piece moved along
its normals, a line as a line and an arc as an arc about its centre
(mitcad#2570), other curves as the lines of their points; where two lines
meet the corner is mitred, a mitre longer than four times the offset
bevelled; where an arc meets another piece the path turns about the
corner outside it or both end where they cross inside it), so the beam
leaves each part at its size.

```json
{"cmd":"nest_cut_sheet","drawing":"CutSheet1","gap":5}
```

`nest_cut_sheet` (and `add_cut_sheet` with `"nest": true`) places every
part by simple automatic nesting (`cut_sheet::nest`): each turned so that
its longer side lies along the sheet's width when it fits so, then in rows
from the sheet's lower left corner, the tallest first, `gap` (default 5 mm)
apart and from the edges. Parts that do not fit on the sheet are warned
about as before. One undo step, "Nest the parts of CutSheet1".


## Cutting a cut sheet with a plasma torch

**Nesting.** `add_cut_sheet` takes `gap` (mm, 5 when left out): the room
between the parts it nests (`"nest": true`) and from the sheet's edges, as
`nest_cut_sheet`'s `gap`. With `"flat": true` and each body's `count` it
lays sheet-metal parts with their copies out at once:

```json
{"cmd": "add_cut_sheet", "flat": true, "width": 2500, "height": 1250,
 "kerf": 1.5, "nest": true, "gap": 6,
 "bodies": [{"body": "F3.b0", "count": 2}, {"body": "F6.b0", "count": 1}]}
```

## Cut sheets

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
nesting](commands.md#cut-sheets-kerf-compensation-and-nesting)). A part whose body (or the occurrence placing
it) is gone stays on the sheet, marked as missing; one whose face is
gone or no longer planar says why.
