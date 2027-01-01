{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cut_sheet_cutting",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cut_sheet_cutting.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cut_sheet_cutting.json)

Cut sheets

## Native reference text

Cut sheets

| Query | Fields | Result |
|---|---|---|
| `cut_sheet_cutting` | `drawing`, `cutting` and `kerf` to try in place of the cut sheet's (nothing kept), `geometry` (true) | the plasma torch's cutting paths and what keeps the sheet from being cut ([below](#cutting-a-cut-sheet-with-a-plasma-torch)) |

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

### Cut sheets > Kerf compensation on cut sheets

The queries of a cut sheet, `cut_sheet_cutting` and `export_cut_sheet` answer
`kerf` (the one kerf of all parts, mm; null when they differ),
`kerf_from_rules` and `kerf_notes`, what there is to know about it, each
`{"kind", "message", "parts"}`:

| `kind` | When |
|---|---|
| `different` | From Rules, and the parts' rules have different kerfs: each is cut with its own, but one cut has one width |
| `not_set` | From Rules, and a part's rules set no kerf (0): it is written without compensation, and the plasma program is refused with the note's words |
| `no_rules` | From Rules, and a part has no Sheet Rules (a plate cut as a face, a plate of Flat Pack): the same |
| `not_the_rules` | the sheet's own kerf is not the one in its parts' rules |

### Cut sheets > Cutting a cut sheet with a plasma torch

**The cutting paths** (`cut_sheet_cutting`): each part's loops where it
lies on the sheet, moved half the kerf away from the material once
([kerf compensation](#kerf-compensation-on-cut-sheets)), each a closed loop of lines
and arcs, put in order by `mitcad_cam::sheet_cut::plan`: a loop only
after every loop inside it (a part's holes before its outer boundary; a
part lying in another part's hole, hole and all, before that hole), and
of the loops that may be cut the one nearest the torch, a loop of the
part being cut first. Each is cut with the part on the torch's right
(outer boundaries clockwise, holes counter-clockwise). The torch pierces
in the scrap off the middle of the loop's edge nearest to it (an arc's
middle, a whole circle's point opposite its start), along the edge's
normal, `lead_in` away or half the way to the next path the normal meets
or to the sheet's edge when that is nearer (a small hole is pierced in
its middle), and runs straight onto the loop. Bend lines and engraved and
scored marks are never cut.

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
