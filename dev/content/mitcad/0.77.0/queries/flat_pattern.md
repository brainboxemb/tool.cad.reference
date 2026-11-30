{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "flat_pattern",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/flat_pattern.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/flat_pattern.json)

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
marker or a panel the sheet does not have. Setting the same values again is no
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
the sheet meaning away by its name, its reason and a pointer to Sheet Cut
(`this body is no longer sheet metal: Extrude3 changed it in a way its sheet
metal cannot hold (it adds material where it crosses a bend); to cut across
bends, use Sheet Cut instead`), or the feature that failed on a blocked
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


### Sheet process profiles > Kerf bends (living hinges)

A kerf bend is laser sheet's one bend: a Fold (or Flange or Bend) whose
allowance, its own or the rules', is `kerf_bend`. Its neutral surface lies
in the middle of the thickness (K 0.5), so the strip unfolds to its
mid-thickness length. Its radius is at least the lattice's least,
`t p / (2 w) - t / 2` (`SlitLattice::min_radius`: a row's slit, `w` wide,
closes at most by its width, so the inside surface may shorten by at most
`w / p`); a fold without a radius of its own takes the larger of the
rules' radius and that least, and a smaller radius of its own is refused
in words ("the kerf bend's radius (5 mm) is smaller than its slit lattice
bends to (6.5 mm): space the slits closer or widen them"). `w` is the
lattice's `slit_width`, else the rules' `kerf`; without either the bend is
refused. The bend's record carries the lattice (`lattice` of the
`sheet_state`'s bend), and its Flat Pattern bend (`flat_pattern`'s
`bends[].slits`) has the slits in place of reliefs and its centre line:
rows `pitch` apart across the developed strip (as many as fit, centred),
each row's slits `slit_length` long with `gap` between them and from the
strip's material ends (its chords: openings of the strip are kept), every
other row shifted by half a period, pieces shorter than the gap left out.
The Flat Pattern DXF writes the slits on the inner cut layer. OCCT:
`cli.sheet_kerf_bend`.

## Flat Pattern views

The `drawing` query gives a drawn Flat Pattern view `flat_pattern`:
`body`, `name`, `occurrence` (null for none), `size` (the blank's width
and height in the view, model mm), `bends` (how many bends have lines),
`up` and `down` (how many lines of each), `bend_notes`, and `bend_lines`,
each with its `bend` (`{"feature", "slot"}`), `piece`, `up`, `pen`
(`chain` or `phantom`), `angle` (degrees), `radius`, `line` (its two ends
on the sheet) and `note` (null with the notes off). In the design file
the view's `subject` is kept as given.

## Lofted Flange

- The Flat Pattern (`flat_pattern`) is the chart laid in the plane touching
  the first ruling: its outline, the folds between facets as `bends` (each
  one line, its signed `angle`, `radius` 0, `allowance` 0, `up` or `down`)
  and, die formed, the lines where flat regions meet formed ones as
  `facet_lines`. The DXF writes the bends on `BEND_UP` and `BEND_DOWN` and
  the facet lines on `FACET_LINE`; a drawing's flat view draws them as bend
  lines and thin lines.

## Bead

The sheet keeps its thickness: across the bead the other surface is the
face's curve offset by the thickness (each bend of the bead has the inside
radius `radius`, so the face has `radius + thickness` where it is the
outside). Along a line the section is swept straight, about an arc it
turns about the arc's centre, a corner between two lines turns it on the
corner's outer side, a round end turns half of it half a turn. The body
stays a sheet: the bead is kept in the sheet's state (`sheet_state`'s
`overlays`, `{"type":"bead","feature":…,"panel":{…},"side":"front",
"chains":[…],"section":{…}}`, the centre lines in the panel's chart) and
pressed again wherever the panel lies, so Unfold, Refold, a flange or a
rules edit keep it. The Flat Pattern keeps the blank flat and lists the
beads (`flat_pattern`'s `beads`: `feature`, `direction` `up` when the bead
stands out of the viewed side, `outline` and `centerlines` as lines and
arcs in flat coordinates); the DXF draws them on the layer `BEAD`.

### Sheet-metal command UI and Flat Pattern DXF > Sheet bodies for the browser

`{"query":"sheet_bodies"}` lists every sheet-metal body at the marker: `body`,
`name`, `status`, `rules` and `rules_name`, the resolved `thickness`,
`bend_radius` and `k_factor`, the numbers of `panels`, `bends` and `open`
bends, and `flat_pattern`: null without an item, else its `status` (with
`area` and `bends` when valid, `diagnostics` otherwise: the reason in words,
as `flat_pattern` gives it), `shown`, `stationary` and `reference_side`.

### Sheet-metal command UI and Flat Pattern DXF > DXF export

With `folds` (mitcad#2442), a pattern laid flat by triangulation also has
the lines its triangles fold along on `BEND_UP` and `BEND_DOWN`
([Approximate development by
triangulation](#approximate-development-by-triangulation-mitcad2442)).
All four (five) layers are declared even when empty. Coordinates are the
pattern's frame (the fixed panel's material axes on the viewed side; `back`
mirrors `x`), so the drawing stays put when the body is edited, and are
written in `units` (the design's length unit when left out, mitcad#1408;
`mm`, `cm`, `m`, `in`, `ft` and the other units `set_units` reads; `unit` is
its older name) with `$INSUNITS` and `$MEASUREMENT` set
([DXF units](commands.md#the-length-unit-of-dxf-exports-mitcad1408)).
`version` is `r2000` (default) or `r12`. The answer has `path`, `body`, `unit`
and `units` (both the unit written), `stationary`, `reference_side`, `entities`, `layers` (`name`, `entities`),
`bends` (`up`, `down`) and `bounds` (in the unit). `mitcad-cli export-flat`
runs it; MCP's `model_export` takes `format: "dxf"` with `flat_pattern` (the
body) instead of `sketch`. The `sheet_reference`, `sheet_seam` and
`sheet_bodies` queries are MCP read-only queries, and the sheet feature types
and `set_flat_pattern`/`remove_flat_pattern` are MCP model commands.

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
