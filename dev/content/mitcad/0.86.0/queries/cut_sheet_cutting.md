{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cut_sheet_cutting",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cut_sheet_cutting.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cut_sheet_cutting.json)

Cutting a cut sheet with a plasma torch

## Native reference text

## Cutting a cut sheet with a plasma torch

GitHub mitcad/Mitcad#732: sheet-metal Flat Patterns nested on a
[cut sheet](commands-2.md#cut-sheets) and cut with a plasma torch on a grbl 1.1
controller (`docs/cam.md`, *Sheet cutting*, says why this cutter and
controller). Code: `core/model-api/src/cut_sheets/cutting.rs`,
`core/cam/src/sheet_cut.rs`.

**Nesting.** `add_cut_sheet` takes `gap` (mm, 5 when left out): the room
between the parts it nests (`"nest": true`) and from the sheet's edges, as
`nest_cut_sheet`'s `gap`. With `"flat": true` and each body's `count` it
lays sheet-metal parts with their copies out at once:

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

**The cutting paths** (`cut_sheet_cutting` query: `drawing`, `cutting`
and `kerf` to try in place of the cut sheet's, nothing kept, `geometry`
(true)): each part's loops where it lies on the sheet, moved half the kerf
away from the material once (`cut_sheet::kerf_compensated`, as the DXF and
SVG exports move them; outer boundaries out, holes in), each a closed
loop of lines and arcs (mitcad#2570: the parts' lines stay lines and
their arcs and circles stay arcs about their centres, their radii grown
or shrunk by half the kerf; B-splines, polylines and an arc curving into
the part tighter than half the kerf as the lines of their points; where
an arc meets another piece at a corner the path turns about the corner
on an arc of half the kerf outside it, or both end where they cross
inside it; two lines meet mitred), put in order by
`mitcad_cam::sheet_cut::plan`: a loop only after
every loop inside it (a part's holes before its outer boundary; a part
lying in another part's hole, hole and all, before that hole), and of the
loops that may be cut the one nearest the torch, a loop of the part being
cut first. Each is cut with the part on the torch's right (outer
boundaries clockwise, holes counter-clockwise). The torch pierces in the
scrap off the middle of the loop's edge nearest to it (an arc's middle, a
whole circle's point opposite its start), along the edge's
normal, `lead_in` away or half the way to the next path the normal meets
or to the sheet's edge when that is nearer (a small hole is pierced in its
middle), and runs straight onto the loop. Bend lines and engraved and
scored marks are never cut.

The answer: `drawing`, `name`, `ready` (no problem), `problems`
(`{"message", "parts"}`: what keeps the sheet from being cut, in words
without names, ids or coordinates, and the parts it concerns), `process`
(`plasma`), `controller` (`grbl 1.1`), `settings`, `kerf`, `cuts`
(`order` from 1, `part`, `outer`, `pierce`, `start` (where the lead-in
meets the loop), `lead_in` and `length` (mm; an arc's length along it),
`arcs` (how many of its edges are cut as arcs, `G2`/`G3`; a whole circle
two), with `geometry` the `path` from `start` round to `start` in the
direction cut, its arcs as points along them), `pierces`, `holes`,
`cut_length` (the loops and lead-ins, mm), `travel_length` (the moves
with the arc off from the work zero and back, mm), `arc_time` (s: the cuts
at the feed and the pierce delays; the moves across depend on the
machine) and `left_out` (`bend_lines`, `marks`). The problems:

| Problem | When |
|---|---|
| `Two components overlap: move them apart.` | the parts' material overlaps (the layout's warning) |
| `Two components lie closer together than the kerf: leave more room between them.` | the parts' paths, moved half the kerf out, overlap |
| `A component reaches past the edge of the sheet: move it onto the sheet or make the material larger.` | a part leaves the sheet |
| `A component has a hole or notch narrower than the kerf: the torch cannot cut it to size. Make it wider or the kerf smaller.` | a point of a path comes nearer than half the kerf to an edge of its part (its lines and arcs measured exactly) |
| `A component's body is gone: …`, `A component's outline cannot be worked out: …`, `A component has no outline to cut.` | a part that is not worked out |
| `A component has a kerf bend's slits, which a plasma torch cannot cut: …` | a Flat Pattern part with a kerf bend |
| `The cut sheet has no component to cut: …` | no part |
| the settings' refusals | settings out of range |

The `drawing` query takes `cutting_paths` (false): a cut sheet's answer
then has `cutting_paths` (the query's answer without the paths) and,
with `geometry`, a group of class `cut-path` (id `cut-paths`) over the
parts: each move across from the work zero, between loops and back as a
`hidden` line, each lead-in and loop `thin`, each pierce point a circle
of 0.6 mm with its place in the order beside it.

**The program** (`post_cut_sheet`: `drawing`, `path`, `cutting` and
`kerf` in place of the cut sheet's, nothing kept; class file IO, no undo
step): refused while there is a problem (`The cut sheet cannot be cut
yet. Two components overlap: move them apart.`), else written as grbl
1.1's G-code by `sheet_cut::post_grbl_plasma` (`docs/cam.md`, *Sheet
cutting*): lines as `G1`, arcs as `G2` and `G3` with their centres as
`I` and `J` (mitcad#2570). The answer is the query's without the paths,
with `path` and `lines`.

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
