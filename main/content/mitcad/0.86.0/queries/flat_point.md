{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "flat_point",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/flat_point.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/flat_point.json)

Sheet Unfold, Refold and Flat Pattern \> Flat Pattern

## Native reference text

### Flat Pattern

A Flat Pattern is a derived document item, one per sheet-metal body, saved in
the design file (`flat_patterns`). It is not a timeline feature and never a
body: body lists, occurrences and physical properties do not see it, and all
occurrences of a component share it. It is evaluated on demand at the timeline
marker from the body's current sheet state, so edits made after it was set are
included.

```json
{"cmd":"set_flat_pattern","body":"F3.b0","stationary":{"feature":"F3","slot":0},
 "x_axis":{"type":"panel_x"},"reference_side":"front"}
{"cmd":"remove_flat_pattern","body":"F3.b0"}
```

`set_flat_pattern` creates or changes the item; omitted fields keep their
previous values, and a new item fixes the body's first panel, the panel's own x
axis and the front side. It fails for a body that has no sheet state at the
marker or a panel the sheet does not have. Where the fixed panel's feature
gives the sheet no panel any more (the sheet made again, such as by Convert
to Sheet Metal on the body an import's fallback stored, mitcad#3407), the
item develops from the sheet's first panel, and `set_flat_pattern` without a
`stationary` fixes that one. Setting the same values again is no
undo step; each change and `remove_flat_pattern` is one undo step that
recomputes nothing.

Paste New and inserting a copy of a design (mitcad#125) copy the items of the
copied bodies, split pieces `F<cut>.b<k>` included, with their settings and the
fixed panel's feature mapped to its copy; each copy has its own item. A
component copied as bodies (made from bodies, or linked) has no sheet state
and no item.

```json
{"query":"flat_pattern","body":"F3.b0"}
```

Every bend is developed while the fixed panel stays where it is. The drawing
is in the fixed panel's material coordinates (its chart), so it does not move
with the body and does not depend on which bends the timeline has opened.
`reference_side: "back"` views the back surface: the drawing is mirrored
(`x -> -x`). A valid answer has `status: "valid"`, the source `sheet_version`,
`stationary`, `x_axis`, `reference_side`, `thickness`, the 3D `frame` of the
drawing on the viewed surface in the body's coordinates (`origin`, `x_axis`,
`y_axis`, `normal`), `regions` (the union of all developed charts: one closed
material region, exterior loop first, then holes, as exact bounded curves),
the developed `area`, the developed solid's `volume`, 2D `bounds`, `domains`
(`domain` and `to_flat`, each chart's isometry into the drawing) and `bends`.
Each bend has `bend`, signed `angle`, `radius`, `k_factor`, `allowance`,
`direction` (`up` when its inside is on the viewed side, otherwise `down`),
`centerlines` at `u = BA/2` and `tangents` at `u = 0` and `u = BA`, each line
clipped to the bend's remaining material. A sheet without a body or sheet state
at the marker gives `status: "unavailable"`; an invalid sheet, a stale or
inconsistent development, a self-overlap or a developed solid that does not
build gives `invalid`; a later failure that blocks the sheet gives `blocked`.
They return `diagnostics` and no `regions`, so nothing can be exported from
them. For an invalid or blocked sheet the one diagnostic says why in words,
as a sheet feature on that sheet does (mitcad#1636): the feature that took
the sheet meaning away by its name, its reason and what can be done
(mitcad#3407): a change that only removed material points to Sheet Cut
(`this body is no longer sheet metal: Extrude2 changed it in a way its sheet
metal cannot hold (the cut keeps the cutter's walls, …); to cut across
bends, use Sheet Cut instead`; so does a change without a sheet-metal form,
such as a Scale), one that added material to the sheet's features that add
it (`… (it adds material where it crosses a bend); to add material to sheet
metal, use Face, Flange or Extend instead`), and an import's fallback, the
body its file stores in place of an item the import could not rebuild (a
base feature that replaces the body), says so, why that body is no sheet in
words and that the feature's import note gives the import's reason (`this
body is no longer sheet metal: the import could not rebuild Flange5 and took
the body the file stores for it, which its sheet metal cannot hold (the
file's body adds material outside the sheet's flat faces); the feature's
import note says why it was not rebuilt; to unfold the finished part,
convert it with Convert to Sheet Metal`; where the feature carries the
import's note, the Flat Pattern names the import's reason from it instead,
mitcad#3560: `… could not rebuild Flange4 (sheet walls Flange4 (bend) and
Flange4 (bend 4) pass through each other) and took …`); or the feature that failed on a blocked
sheet (`this body's sheet metal is blocked: Move1 failed on it`), without
internal ids; the browser's Flat Pattern row shows it. The sheet's stored
diagnostics with the features' ids are its `causes` (`feature`, `message`),
for agents. Every other diagnostic is in words too (mitcad#1639): the body
is "this body", the walls a failed development names are named by their
features as the timeline names them (`SheetFlange3`, `SheetFlange3 (wall
2)`, `SheetFlange1 (bend)`), the feature of an overlay by its name; the
same diagnostics with the ids (`body F3.b0 has no Flat Pattern`, `panel F6
slot 0 does not develop flat: …`) are its `details`, given only where they
differ. Omitting `body` lists every item. Repeated queries reuse the evaluation
while the sheet state, rules, settings and algorithm are unchanged.

```json
{"query":"flat_point","body":"F3.b0","flat":[2.8,10]}
{"query":"flat_point","body":"F3.b0","model":[3.5,10,-0.5]}
```

`flat_point` maps a drawing position to the body (`model`, on the front
surface), or a point of the body (inside its material) to the drawing (`flat`),
both with the `domain`, its `chart` coordinates and the material `depth` from
the front surface. A point outside the material fails. Both queries are
available through MCP's read-only query interface. The DXF export and what
the command UI asks follow (mitcad#210).


### Lofted Flange > Lofted Flange: holes, bends and the approximate development

- **Holes and cuts.** An ordinary feature that cuts the lofted flange's
  body through its thickness (Hole, a cutting Extrude) keeps its sheet:
  the cut's walls met on the front are laid into the chart (on a flat
  facet exactly, by the facet's own map; elsewhere through the rulings'
  triangles as a spline) and taken out of it, so the Flat Pattern shows the
  hole where it lies laid flat (`regions`: the outline, then a loop per
  hole). Refused in words, leaving the body without its sheet meaning:
  material added ("it adds material to the sheet…"), walls that are not at
  right angles to the sheet or do not go through ("…this one is slanted,
  or does not go through"); a cut reaching the sheet's edge is a notch
  (mitcad#2575 below). `flat_point` maps a point of the lofted body into
  the drawing.

#### Contour Flange, Convert to Sheet Metal and Perforate > Convert to Sheet Metal > Approximate development by triangulation

The feature informs how approximate the pattern is, for example "laid flat
approximately by 96 triangles: lengths along its edges differ from the
faces' by up to 0.012 mm, across it by up to 0.087 mm". The Flat Pattern
(`flat_pattern`) gives it as `approximation`: `method` (`triangulation`),
`triangles`, `edges` (the largest difference, mm, of a length along the
pattern's edges from the faces'), `across` (of a length across it: the
faces' lines between the edges, the straight lines between them, the
diagonals not laid), `seam` (opened at a seam) and `folds` (`start`, `end`
in flat coordinates and `angle` in degrees, positive folded towards the
side seen: where two triangles meet at 0.01° or more); `sheet_bodies`
gives it without the folds. `export_flat_pattern_dxf` with `"folds": true`
writes the fold lines on `BEND_UP` and `BEND_DOWN`. The folded body stays
as it was; sheet features refuse the sheet ("the sheet is laid flat
approximately, by triangulation"), `flat_point` has no place on the body
for it, and ordinary features take its sheet meaning away. The kernel
samples each face over its parameters (`Kernel::sheet_face_grid`). Tests:
`sheet/folded/triangulated_tests.rs`, `geometry.sheet_face_grid`, the CLI
fixture `sheet_convert_triangulated`, the UI test
`sheet-convert-triangulated`.
