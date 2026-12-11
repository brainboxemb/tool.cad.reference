{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "flat_pattern",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/flat_pattern.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/flat_pattern.json)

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

## Contour Roll

The Flat Pattern (`set_flat_pattern`, `flat_pattern`,
`export_flat_pattern_dxf`) is the blank, each arc a bend line across it
(`bends`: its inside radius, its angle, positive when its inside is the
back, the allowance its developed width, its centre line and tangent
lines from the roll's start to its end). Other sheet metal features, and
the sheet's re-derivation after an ordinary feature changes the body,
refuse it in words (`a contour roll's sheet is changed by editing the
contour roll: other features do not take it as sheet metal yet`).

## Punch

The sheet keeps its thickness: each form's other surface is its standing
surface offset by the thickness. A louver rises across its width from
its closed side to `height` at its open side, sheared open there, and
its ends ramp down to the face at 45 degrees along its length; a lance
is raised whole by `height` and sheared along both long sides, its ends
ramping at 45 degrees (a height below the thickness is a half-shear); a
dimple's wall slants by the draft to a flat top, its bends round; a
knockout cuts a ring of slots around its disc, broken by its tabs; a
flanged hole is a collar of the sheet's thickness with the hole through
it. The body stays a sheet: the punch is kept in the sheet's state
(`sheet_state`'s `overlays`, `{"type":"punch","feature":…,"panel":{…},
"side":"front","points":[…],"u_axis":[…],"v_axis":[…],"shape":{"form":
"louver",…},"flat":"formed","clearance":4,"thickness":1}`, the points and
axes in the panel's chart, `side` the surface the forms stand out of)
and pressed again wherever the panel lies, so Unfold, Refold, a flange, a
later cut or a rules edit keep it; a `sheet_fold` whose line leaves all
of a punch's forms on its moving side gives the punch to the moving
panel. The Flat Pattern keeps the blank flat and lists the forms
(`flat_pattern`'s `forms`: `feature`, `form`, `flat`, `direction` `up`
when the forms stand out of the viewed side, `points` and `curves` as
lines, arcs and circles in flat coordinates); the DXF draws them on the
layer `FORM`, as `flat` says. A sheet without forms has no `FORM` layer
and an empty `forms`.

## Bend Order

- **The `flat_pattern` query** of a valid pattern has `bend_order`:
  `{"set": false, "bends": [{"number": 1, "bend": {"feature": "F5", "slot": 0}}, …]}`
  (`set` whether an order is kept), and its `settings` the kept
  `bend_order`.

Tests: `core/model-tests/sheet/src/sheet_bend_order_tests.rs` (the
automatic order of a bracket's four bends, a set order with a bend
removed and bends added, picks moved to their numbers and the refusals,
the bend table's rows and CSV column; on the mock kernel the command's
refusals in words, the order saved and opened with the Flat Pattern and
the same blank and DXF with it), `cli.sheet_bend_order`
(`tools/cli/tests/sheet_bend_order.json`, OCCT: a 100 x 60 bracket with
four flanges in its automatic order and two set orders through the
`bend_table` and `flat_pattern` queries and a drawing's Flat Pattern view
with its numbered notes and a bend table; a bend deleted and one added),
`cli.drawing_flat_pattern_view` (the numbered note), and
`app/tests/drawing_tools.cpp` (the Bend Table tool).

## Drawing picks on edges and faces stored as splines

Code: `core/model-api/src/face_lists.rs` (`recognise_listed_edges`,
`recognise_listed_faces`), `core/model-api/src/drawing_annotations.rs`
(`geometry_kept`, `free_form`, `angle_on_straight_edges`, `pick_at_from`,
`chosen_dimension`). The mock kernel's `stored_curves` and
`stored_surfaces` store edges and faces as splines whose recognised
geometry `edge_curves` and `surfaces` give. Tests:
`core/model-tests/drawing-views/src/sheet_pick_tests.rs` (a hole's rim
and wall, a bend's arc and two flange edges stored as splines: diameter,
radius and angle by type and by Auto, a linear control; a free-form edge
beside a flange edge: Auto picks it, the Angle type the straight edge, an
angle on it refused; the dimensions after reopening and after an edit
that keeps the names) and, on the geometry kernel,
`tools/cli/drawing-sheet-picks-reported-test.py` (`cli.drawing_sheet_picks_reported`,
mitcad#3387: the reported U-shaped support rebuilt over MCP, 3 mm, a
`sheet_face` of lines, arcs, circles, rounded slots and a free-form
cut-out folded twice at 105 degrees, with a mirrored copy beside it, its
front, top, right and Flat Pattern views at 1:7.5: holes' diameters, slot
ends' and a bend arc's radii and the angle of a base edge and a flange
edge on the support and on the copy, each click worked out from the
`edges` and `flat_pattern` answers; where an edge lies exactly behind
another, as a hole's bottom rim behind its top one or a flange's far
edge behind its near one, the near one is picked, with hidden lines off
and on; the free-form edge is not picked for an angle and an angle on it
is refused; every dimension the same after saving and opening again, the
angles following an edit of both folds to 100 degrees with the picks'
names kept).

## Punch: forms of components and vertices as points

The state keeps the form as `"shape":{"form":"component","tool":"F5.b0",
"cutter":"F7.b0","min":[-6,-6],"max":[6,6]}`, the box it covers on the
face in its frame (the tool's box grown by the thickness, with the
cutting body's): its footprint for the checks (edges, bends, other forms,
beads) and for the Flat Pattern's `footprint`; and the punch's `outline`,
where the tool meets the face (a section 0.0001 mm above it) and where the
cutting body crosses the sheet's middle, as lines, arcs and circles in the
form's frame (a curve of another kind as lines along it): the Flat
Pattern's `formed` (its footprint when it has no outline). `mark` is a
cross of half its reach, at most 2.5 mm a side, as for the built-in forms.
`flat_pattern`'s `forms` give `"form":"component"`.

**The Flat Pattern on screen.** A sheet shown flat (`set_flat_pattern`
with `shown`) shows its forms as each punch's `flat` says: the
application draws `flat_pattern`'s `forms` on the pattern's viewed
surface (`frame`), as the DXF's layer `FORM` does.

## Fillet and Chamfer on sheet corners away from bends

An ordinary `fillet` of constant radii, or `chamfer` of equal distances,
on a valid sheet whose edges are all thickness edges at panel corners
(`sheet_reference` names each as a `corner`, with `straight: true`) and
none beside a bend now also rounds or bevels them in the developed outline
as `sheet_corner_round` and `sheet_corner_chamfer` do, when each corner
lies between two straight boundaries of its panel that no seam or bend
tangent line joins: for example the inside corners at the back of a
flange's rectangular relief. The body stays a sheet: `sheet_state` is
`valid`, `sheet_unfold`, `sheet_refold`, `sheet_bend`, `sheet_fold`,
`sheet_perforate`, `flat_pattern`, `export_flat_pattern_dxf`, the
`bend_table`, a drawing's Flat Pattern view and a nested cut sheet have
the rounded or bevelled corners. The result is the ordinary feature's own
shape, so the feature does not warn. A round or bevel larger than the
corner's sides fails with the limit in words (`Fillet1 cannot round a
corner of the sheet through its thickness: the round is larger than the
sides of the corner allow; make it smaller.`, `… cannot bevel … the
chamfer is longer than …`). Corners on a seam or a bend's tangent line,
or on an arc, and selections with an edge of a face's surface go on as
before: the ordinary feature, re-derived by the sheet-domain adapter or
kept as an overlay.

## Bend Order on a Flat Pattern shown in the view

The `flat_pattern` query's `bend_order` (section "Bend Order") adds
`automatic`: the sheet's bends in their automatic order, also while an
order is set (`[{"feature": "F5", "slot": 0}, …]`, the bends only, without
numbers). The application's Bend Order panel numbers the bend lines of a
sheet shown flat with it while *Automatic Order* is checked, before OK.
Nothing else changes: `set_bend_order` and the order kept are as before.
Code: `core/model/src/document/flat_patterns.rs` (`flat_pattern_json`).
Tests: `core/model-tests/sheet/src/sheet_bend_order_tests.rs` (a sheet
without bends: `automatic` empty), `cli.sheet_bend_order` (the bracket's
automatic order F5, F7, F4, F6 beside the set order F6, F4, F5, F7) and the
UI test `tools/ui-sheet-bend-order-flat-test.sh` (app/COMMANDS.md).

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
