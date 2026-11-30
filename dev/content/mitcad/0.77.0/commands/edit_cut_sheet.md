{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "edit_cut_sheet",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/edit_cut_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/edit_cut_sheet.json)

Cut sheets

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/edit_cut_sheet.json)

## Native command JSON Schema

Renames a cut sheet and changes its material's size. Its reference: model\_reference \{"command": "edit\_cut\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_cut_sheet" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The cut sheet: its id (D1) or name |  |
| ` cutting ` | ` object ` | No | The plasma torch's settings of the cut sheet's grbl program; add\_cut\_sheet: each left out takes its default, edit\_cut\_sheet: each left out stays as it is |  |
| ` height ` | ` number ` | No | The material's height, mm |  |
| ` kerf ` | ` number ` | No | The cutting beam's width, mm (0 to 10; 0: none) |  |
| ` name ` | ` string ` | No | Its new name |  |
| ` width ` | ` number ` | No | The material's width, mm |  |


### Structure: ` cutting `

- ` cut_height ` — ` number `: The torch's height while it cuts, mm (1.5)
- ` feed ` — ` number `: The cut feed, mm/min (2000)
- ` lead_in ` — ` number `: The longest lead-in, mm (4)
- ` line_numbers ` — ` boolean `: N words on every line; default: ` false `
- ` pierce_delay ` — ` number `: How long it waits after it fires, s (0.5)
- ` pierce_height ` — ` number `: The torch's height while it pierces, mm (3.8)
- ` travel_height ` — ` number `: The height it moves across at, mm (10)
- ` units ` — ` string `: The program's units; enum: ` ["millimetres", "inches"] `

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
  "description": "Renames a cut sheet and changes its material's size. Its reference: model_reference {\"command\": \"edit_cut_sheet\"}.",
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
    "height": {
      "description": "The material's height, mm",
      "type": "number"
    },
    "kerf": {
      "description": "The cutting beam's width, mm (0 to 10; 0: none)",
      "type": "number"
    },
    "name": {
      "description": "Its new name",
      "type": "string"
    },
    "width": {
      "description": "The material's width, mm",
      "type": "number"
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
| `edit_cut_sheet` | `drawing`, `name`, `width`, `height` | undo step `Rename CutSheet1` or `Edit CutSheet1` |

### Sheet process profiles > Cut sheets: kerf compensation and nesting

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

## Cutting a cut sheet with a plasma torch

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

Tests: `core/model-tests/sheet/src/cut_sheet_cutting_tests.rs` (mock
kernel: two sheet-metal parts, one twice, nested 6 mm apart with a kerf
of 1.5; each path the part's box grown by 0.75; the program's torch
switched per loop, its notes and units; an overlap, parts closer than the
kerf and a part off the sheet said in words with their parts and the
program refused, nested again and written; the settings kept, changed
field by field, refused in words and undone; the paths drawn over the
sheet), `tools/cli/tests/cut_sheet_cutting.json` (`cli.cut_sheet_cutting`,
OCCT: an L with a hole and a bend twice and a plate with a hole, each hole
before its outer boundary, two bend lines left out, the program written;
a kerf wider than the L's hole refused for those two parts),
`core/model-drawing/src/cut_sheet.rs` (`kerf_tests`: arcs moved as arcs,
corners at arcs), `core/cam/src/sheet_cut.rs` and
`core/cam/tests/sim/sheet_cut_sim.rs` (`docs/cam.md`), and the dialogs'
`tools/ui-nest-flat-patterns-test.sh` (`app/COMMANDS.md`).
