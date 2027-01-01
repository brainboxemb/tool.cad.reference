{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flat_pattern",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/flat_pattern.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/flat_pattern.json)

Queries \> flat\_pattern

## Native reference text

### flat_pattern

The Flat Pattern of a sheet-metal body as evaluated at the marker
([Flat Pattern](#flat-pattern)). An MCP read-only query.

```json
{"query": "flat_pattern","body":"F3.b0"}
```

Omitting `body` lists every item. Every bend is developed while the fixed
panel stays where it is, seen from the item's Seen From side
([Seen From and the drawing's frame](#seen-from-and-the-drawings-frame)).

**A valid answer** has `status: "valid"`, the source `sheet_version`,
`stationary`, `x_axis`, `reference_side`, `thickness`, the 3D `frame` of the
drawing on the viewed surface in the body's coordinates (`origin`, `x_axis`,
`y_axis`, `normal`; its normal away from the material), `regions` (the union
of all developed charts: one closed material region, exterior loop first,
then holes, as exact bounded curves), the developed `area`, the developed
solid's `volume`, 2D `bounds`, `domains` (`domain` and `to_flat`, each chart's
isometry into the drawing), `bends`, `settings` (the item's, its kept
`bend_order` among them) and `bend_order`. Each bend has `bend`, signed
`angle`, `radius`, `k_factor`, `allowance`, `direction` (`up` when its inside
is on the viewed side, otherwise `down`), `centerlines` at `u = BA/2` and
`tangents` at `u = 0` and `u = BA`, each line clipped to the bend's remaining
material; a kerf bend's also has `slits`, the slits in place of reliefs
([Kerf bends](#kerf-bends-living-hinges)). `bend_order` is `{"set": false, "bends": [{"number": 1, "bend":
{"feature": "F5", "slot": 0}}, …], "automatic": [{"feature": "F5", "slot":
0}, …]}`: `set` whether an order is kept, `bends` the order in force with
numbers, `automatic` the sheet's bends in their automatic order (also while an
order is set; empty for a sheet without bends).

A valid answer also has:

- `tears`: each Tear bend relief's slit as one cut line `{start, end,
  length}`, from the middle of its mouth on the outline to the middle of its
  bottom, in flat coordinates (a notch of the outline whose bottom is the Tear
  clearance long between two sides square to it). The outline and its area
  keep the notch as the body has it. The blank of a fold whose bend ends at a
  line torn by a slit is the blank less the slits' Tear clearance.
- `forms`: one per punch (`feature`, `form`, `"component"` for a component's
  form, `flat`, `direction` `up` when the forms stand out of the viewed side,
  `points`, and `curves` as lines, arcs and circles in flat coordinates); empty
  without forms ([sheet_punch](#sheet_punch)).
- `beads`: `feature`, `direction`, `outline` and `centerlines` as lines and
  arcs in flat coordinates ([sheet_bead](#sheet_bead)).
- `approximation`, for a sheet laid flat by triangulation
  ([sheet_convert](#sheet_convert) with `development` `triangulated`):
  `method` (`triangulation`), `triangles`, `edges` (the largest difference, mm,
  of a length along the pattern's edges from the faces'), `across` (of a
  length across it: the faces' lines between the edges, the straight lines
  between them, the diagonals not laid), `seam` (opened at a seam), `holes`
  (the number of holes laid out) and `folds` (`start`, `end` in flat
  coordinates and `angle` in degrees, positive folded towards the side seen:
  where two triangles meet at 0.01° or more; kept only where there is
  material). A pattern split where its strip's edges meet is two fans touching
  at a point: the Flat Pattern builds a blank of each fan and shows them
  together, and its `area` and `volume` are both fans'.

**Other answers.** A sheet without a body or sheet state at the marker gives
`status: "unavailable"`; an invalid sheet, a stale or inconsistent
development, a self-overlap or a developed solid that does not build gives
`invalid`; a later failure that blocks the sheet gives `blocked`. They return
`diagnostics` and no `regions`, so nothing can be exported from them. For an
invalid or blocked sheet the one diagnostic says why in words, as a sheet
feature on that sheet does: the feature that took the sheet meaning away by
its name, its reason and what can be done, without internal ids:

- a change that only removed material points to Sheet Cut (`this body is no
  longer sheet metal: Extrude2 changed it in a way its sheet metal cannot hold
  (the cut keeps the cutter's walls, …); to cut across bends, use Sheet Cut
  instead`); so does a change without a sheet-metal form, such as a Scale;
- one that added material points to the sheet's features that add it (`…
  (it adds material where it crosses a bend); to add material to sheet metal,
  use Face, Flange or Extend instead`);
- an import's fallback, the body its file stores in place of an item the
  import could not rebuild (a base feature that replaces the body), says so,
  why that body is no sheet and that the feature's import note gives the
  import's reason (`this body is no longer sheet metal: the import could not
  rebuild Flange5 and took the body the file stores for it, which its sheet
  metal cannot hold (the file's body adds material outside the sheet's flat
  faces); the feature's import note says why it was not rebuilt; to unfold the
  finished part, convert it with Convert to Sheet Metal`); where the feature
  carries the import's note (`Stands in for Flange4 (sheet walls … pass
  through each other. …)`), the diagnostic names the import's own reason from
  it instead, the first item's reason in its brackets, its first sentence
  (`this body is no longer sheet metal: the import could not rebuild Flange4
  (sheet walls Flange4 (bend) and Flange4 (bend 4) pass through each other)
  and took the body the file stores for it, which its sheet metal cannot hold
  (the file's body adds material outside the sheet's flat faces); to unfold
  the finished part, convert it with Convert to Sheet Metal`); without a note
  (a base feature made by a script) it points to the note. A sheet feature's
  refusal on such a body is its own;
- the feature that failed on a blocked sheet (`this body's sheet metal is
  blocked: Move1 failed on it`).

The browser's Flat Pattern row shows that diagnostic. The sheet's stored
diagnostics with the features' ids are its `causes` (`feature`, `message`),
for agents. Every other diagnostic is in words too: the body is "this body",
the walls a failed development names are named by their features as the
timeline names them (`SheetFlange3`, `SheetFlange3 (wall 2)`, `SheetFlange1
(bend)`), the feature of an overlay by its name; the same diagnostics with the
ids (`body F3.b0 has no Flat Pattern`, `panel F6 slot 0 does not develop flat:
…`) are its `details`, given only where they differ.

Code: `core/model/src/sheet/flat.rs` (`evaluate`, `current`,
`fingerprint`), `core/model/src/sheet/flat_tears.rs`,
`core/model/src/sheet.rs` (`refusal_noted`, `stood_in_reason`,
`FeatureWords::noted`), `core/model/src/document/flat_patterns.rs`
(`flat_pattern_json`, `flat_feature_note`). Tests: `flat_tears_tests.rs` (no
kernel), `sheet.rs` (`refusal_tests`).


## Measure

| Query | Fields | Result |
|---|---|---|
| `measure` | `a`, `b` (optional) selections ([Selections by names and as entities](#selections-by-names-and-as-entities)); `a_at`, `b_at` (optional, where a click hit each pick, [Where a pick was clicked](#where-a-pick-was-clicked)); `face_range` (optional, two faces, [Bounded face separation](#bounded-face-separation)); `explode` (optional, [Measure in an exploded view](#measure-in-an-exploded-view)) | `a`, `b`: `kind` and `volume`, `area`, `length`, `point`, `circle` {`center`, `axis`, `radius`, `sweep`}, `wall` {`diameter`, `radius`} of the cylindrical face a closed edge that is no circle goes round ([Measure in the design](#measure-in-the-design)), `axis` {`origin`, `direction`} ([Measure with axes](#measure-with-axes)), `plane` {`origin`, `normal`} of a planar face or a datum plane (the middle of the face on its plane, the normal out of the material), `line` {`origin`, `direction`} of a straight edge or sketch line (its start and the unit direction to its end), a face's `boundary_length`, `outer_boundary_length`, `inner_boundary_length` ([Boundary lengths of a face](#boundary-lengths-of-a-face)), a sheet body's `flat_pattern` ([A sheet body's Flat Pattern boundary](#a-sheet-bodys-flat-pattern-boundary)), a toroidal face's `torus` ([A toroidal face's ring](#a-toroidal-faces-ring)), `occurrence` (the path resolved, by ids, for a selection that gave one), `at` (for a pick with a click) as they apply; with `b` also `between`: `main` (`"offset"` or `"distance"`), `main_points` (the main dimension's two endpoints), `distance` (the finite shapes' minimum), `on_a`, `on_b`, `inside`, `angle` (null unless both have a normal, a direction or an axis), `offset` (only for two parallel planes, [Measure in the design](#measure-in-the-design)), `axis_distance`, `axis_points`, `center_distance`, `max_distance`, `max_points` (two round picks with parallel axes, their farthest points across the axes) ([Measure with axes](#measure-with-axes)), `maximum_distance` (with `face_range`) |

### Measure > A sheet body's Flat Pattern boundary

The answer for a whole body (`{"body": …}`, its entity form `{"kind":
"body", …}` or its name) that is a sheet-metal body at the marker has
`flat_pattern`, the lengths of its developed blank's boundary in mm:

- `outer_boundary_length`: the outer contour of the blank (of each piece
  of material, added together): the outer cutting perimeter;

- `inner_boundary_length`: its holes and cut-outs added together;

- `boundary_length`: the two added.

They are the lengths of the contours the Flat Pattern DXF cuts
(`CUT_OUTER` and `CUT_INNER`), read from the developed outline the
developed solid (`flat_pattern_shape`) is made of: each region's first
contour is outer, its others inner, consecutive pieces of one line or
circle joined, a Tear's slit closed across its mouth and counted once as
its cut line, as the drawing writes it. Bend lines, tangent lines, facet
lines, beads and forms are no boundary. Lines, arcs and circles are
exact; an ellipse or spline contour is measured along the curve. The
pattern is developed with the Flat Pattern item's settings, or, for a
sheet without an item, with those a new item gets, as an export takes
them. A sheet whose Flat Pattern cannot be developed has `flat_pattern`
with `refusal`, the Flat Pattern's own words why (*the Flat Pattern of
Bracket is invalid: …*), and `detail`, the agent's text with the ids,
where it says more. A body that is no sheet, a face, an edge, a vertex
and a datum have no `flat_pattern`. On a folded part an edge across a
bend is an arc of the inner or outer skin, whose length is not the
bend's developed length: only these values are the blank's.

### Feature definitions > Sheet corners away from bends

An ordinary `fillet` of constant radii, or `chamfer` of equal distances,
on a valid sheet whose edges are all thickness edges at panel corners
(`sheet_reference` names each as a `corner`, with `straight: true`) rounds
or bevels them in the developed outline as
[sheet_corner_round](#sheet_corner_round) and `sheet_corner_chamfer` do:
beside a bend with a warning (`Fillet1 rounds a corner beside a bend:
rounded through the thickness in the sheet's flat outline, as Corner
Round does`, `bevels … as Corner Chamfer does`; the sheet-metal
reference's sheet rules), and away from every bend, when each corner lies between two straight
boundaries of its panel that no seam or bend tangent line joins, without
one: for example the inside corners at the back of a flange's rectangular
relief. The body stays a sheet: `sheet_state` is `valid`, `sheet_unfold`,
`sheet_refold`, `sheet_bend`, `sheet_fold`, `sheet_perforate`,
`flat_pattern`, `export_flat_pattern_dxf`, the `bend_table`, a drawing's
Flat Pattern view and a nested cut sheet have the rounded or bevelled
corners. The result is the ordinary feature's own shape, so the feature
does not warn. A round or bevel larger than the corner's sides fails with
the limit in words (`Fillet1 cannot round a corner of the sheet through
its thickness: the round is larger than the sides of the corner allow;
make it smaller.`, `… cannot bevel … the chamfer is longer than …`).
Corners on a seam or a bend's tangent line (other than the corner beside a
bend), or on an arc, and selections with an edge of a face's surface take
the ordinary feature, re-derived by the sheet-domain adapter or kept as an
overlay.

#### Sheet-metal bodies > Bend reliefs

- *In the Flat Pattern* each slit is one cut line in `tears`
  ([`flat_pattern`](#flat_pattern)).

### Feature definitions > sheet_punch

**The Flat Pattern.** The Flat Pattern keeps the blank flat and lists the
forms (the `forms` of [flat_pattern](#flat_pattern)); the DXF draws them on
the layer `FORM`, as `flat` says. A
component's form draws its `outline` as `formed` (its footprint when it has
no outline); `mark` is a cross of half its reach, at most 2.5 mm a side, as
for the built-in forms. A sheet without forms has no `FORM` layer and an
empty `forms`. A sheet shown flat (`set_flat_pattern` with `shown`) shows
its forms as each punch's `flat` says: the application draws
`flat_pattern`'s `forms` on the pattern's viewed surface (`frame`), as the
DXF's layer `FORM` does.

### Feature definitions > sheet_bead

The body stays a sheet: the bead is kept in the sheet's state
(`sheet_state`'s `overlays`, `{"type":"bead","feature":…,"panel":{…},
"side":"front","chains":[…],"section":{…}}`, the centre lines in the
panel's chart) and pressed again wherever the panel lies, so Unfold,
Refold, a flange or a rules edit keep it. A `sheet_fold` whose line leaves a
bead on its moving side gives the bead to the moving panel (`panel` becomes
the fold's), so it folds with it. The Flat Pattern keeps the blank flat and
lists the beads (`flat_pattern`'s `beads`: `feature`, `direction` `up` when
the bead stands out of the viewed side, `outline` and `centerlines` as
lines and arcs in flat coordinates); the DXF draws them on the layer
`BEAD`.

### Queries > sheet_bodies

Every sheet-metal body at the marker, for the browser's Sheet Metal folder:
`body`, `name`, `status`, `reason` (for a sheet a feature took away, which
feature and why, in words, as a sheet feature on the body is refused; else
null), `rules` and `rules_name`, the resolved `thickness`,
`bend_radius`, `allowance` (the rules' allowance method's type, such as
`k_factor`, `bend_table` or `equation`), `k_factor` (null for a method other
than a K-factor), `process` and `kerf`, the numbers of `panels`, `bends` and
`open` bends, and `flat_pattern`: null without a Flat Pattern item, else its
`status` (with `area` and `bends` when valid, `diagnostics` otherwise: the
reason in words, as [`flat_pattern`](#flat_pattern) gives it), `shown`,
`stationary`, `reference_side` and `face` (the face picked as the Fixed Face
on a lofted flange or a contour roll, else null). For a sheet laid flat by triangulation
([`sheet_convert`](#sheet_convert) with `development` `triangulated`) it gives
the Flat Pattern's `approximation` (`method`, `triangles`, `edges`, `across`,
`seam`, `holes`) without the `folds`. The browser's rules row names the
allowance method ("bend table", "unfold equation"). It is an MCP read-only
query.

### Flat Pattern > Bend Order

Code: `core/model/src/sheet/bend_order.rs` (`numbered`),
`core/model/src/document/flat_patterns.rs`. Tests:
`core/model-tests/sheet/src/sheet_bend_order_tests.rs` (the automatic order
of a bracket's four bends, a set order with a bend removed and bends added,
picks moved to their numbers and the refusals, the bend table's rows and CSV
column, a sheet without bends with `automatic` empty; on the mock kernel the
command's refusals in words, the order saved and opened with the Flat Pattern
and the same blank and DXF with it), `cli.sheet_bend_order`
(`tools/cli/tests/sheet_bend_order.json`, OCCT: a 100 x 60 bracket with four
flanges in its automatic order F5, F7, F4, F6 and two set orders, F6, F4, F5,
F7 among them, through the `bend_table` and `flat_pattern` queries and a
drawing's Flat Pattern view with its numbered notes and a bend table; a bend
deleted and one added), `cli.drawing_flat_pattern_view` (the numbered note)
and `app/tests/drawing_tools.cpp` (the Bend Table tool).

### Flat Pattern > DXF export

The layers of the table are declared even when empty. Coordinates are the pattern's frame
([Seen From and the drawing's frame](#seen-from-and-the-drawings-frame)), so
the drawing stays put when the body is edited, and are written in `units`
(the design's length unit when left out; `mm`, `cm`, `m`, `in`, `ft` and the
other units `set_units` reads; `unit` is an older name of it) with `$INSUNITS`
and `$MEASUREMENT` set
([DXF units](import-export.md#the-length-unit-of-dxf-files)).
`version` is `r2000` (default) or `r12`. The answer has `path`, `body`, `unit`
and `units` (both the unit written), `stationary`, `reference_side`,
`entities`, `layers` (`name`, `entities`), `bends` (`up`, `down`) and `bounds`
(in the unit). `mitcad-cli export-flat` runs it; MCP's `model_export` takes
`format: "dxf"` with `flat_pattern` (the body) instead of `sketch`. It is a
file IO command.

### Insert Sheet Parts > sheet_swept_flange

**The Flat Pattern** keeps the area of the formed neutral surface where the
path turns, and the profile's developed length beside straight edges. The
latter is exact. A flange that turns cannot be laid flat without stretching,
so `flat_pattern` (and a drawing's flat view in `drawing`) then has

## Flat Pattern views

The `drawing` query gives a drawn Flat Pattern view `flat_pattern`:
`body`, `name`, `occurrence` (null for none), `size` (the blank's width
and height in the view, model mm), `bends` (how many bends have lines),
`up` and `down` (how many lines of each), `bend_notes`, `flipped`,
`seen_from` (`front` or `back`: the side the view shows), and
`bend_lines`, each with its `bend` (`{"feature", "slot"}`), `piece`,
`up`, `pen` (`chain` or `phantom`), `angle` (degrees), `radius`, `line`
(its two ends on the sheet) and `note` (null with the notes off), and
`tears` (each Tear's one cut line: `line` on the sheet and `length`;
[Tears](manufacturing.md)).
In the design file the view's `subject` is kept as given.

### Picks on drawing views > Edges and faces stored as splines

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
`tools/cli/drawing-sheet-picks-reported-test.py`
(`cli.drawing_sheet_picks_reported`: a reported U-shaped support rebuilt
over MCP, 3 mm, a `sheet_face` of lines, arcs, circles, rounded slots and
a free-form cut-out folded twice at 105 degrees, with a mirrored copy
beside it, its front, top, right and Flat Pattern views at 1:7.5: holes'
diameters, slot ends' and a bend arc's radii and the angle of a base edge
and a flange edge on the support and on the copy, each click worked out
from the `edges` and `flat_pattern` answers; where an edge lies exactly
behind another, as a hole's bottom rim behind its top one or a flange's
far edge behind its near one, the near one is picked, with hidden lines
off and on; the free-form edge is not picked for an angle and an angle on
it is refused; every dimension the same after saving and opening again,
the angles following an edit of both folds to 100 degrees with the picks'
names kept).

## Tangent lines of a Flat Pattern view

- **The query.** The `drawing` query's `flat_pattern` entry of the view
  has `tangent_edges` (whether the view draws them for its body) and
  `tangent_lines`: each line's ends on the sheet (`line`) and its `pen`;
  empty with Tangent Edges off. Its `bend_lines` are as before.

#### Annotations on drawing views > Picks on drawing views > What a click picks

Code: `core/model-api/src/drawing_annotations.rs` (`pick_at_from`,
`pickable`, `candidates_and_outlines`, `extreme_candidates`,
`ClickDrawn`, `Undrawn`, `round_face_pick`, `PickQuery`,
`DrawingAnnotationsLocal::pick_choices`, `same_choice`, `resolve_found`,
`resolve_drawn`, `seen_edge`), `drawing_annotations/` (`detail_cuts.rs`,
`line_ends.rs`, `edge_crossings.rs`, `tangents.rs`, `cross_holes.rs`, `round_cuts.rs`,
`thread_picks.rs`, `pick_cache.rs`), `core/model-api/src/drawing_silhouettes.rs`,
`core/model-api/src/face_lists.rs`, `core/model/src/drawing/annotate_def.rs`
(`ViewPick`, `PickPoint`, `EdgeCrossing`, `Want`). Tests in
`core/model-tests/drawing-views/src/`: `click_drawn_tests.rs`,
`click_hidden_tests.rs`, `pick_list_tests.rs`, `tangent_tests.rs`,
`silhouette_tests.rs`, `detail_cut_tests.rs`, `edge_crossing_tests.rs`,
`cross_hole_tests.rs`, `fillet_radius_tests.rs`,
`edge_on_corner_7653_tests.rs`, `round_corner_7745_tests.rs`,
`sheet_pick_tests.rs`,
`chosen_dimension_tests.rs` (`a_click_on_a_rounded_tubes_long_line_dimensions_its_length`,
`a_corner_is_dimensioned_to_a_centre_marks_line`,
`the_corners_of_a_view_are_its_visible_edge_ends`), `pick_tests.rs`,
`pick_reuse_4888_tests.rs`, `extension_crossing_tests.rs`,
`center_end_tests.rs`; `core/model-tests/drawing/src/view_sketch_follow_tests.rs`
(`a_drawn_items_snap_takes_circles_quadrants_which_it_follows`);
`tools/cli/drawing-sheet-picks-reported-test.py`
(`cli.drawing_sheet_picks_reported`: a folded support's holes, slots and
bend arcs and the angle of two flanges by clicks worked out from the
`edges` and `flat_pattern` answers), `tools/cli/drawing-edge-crossing-reported-test.py`
(`cli.drawing_edge_crossing_reported`), `cli.drawing_pick_reuse_reported`,
`tools/cli/drawing-round-corner-reported-test.py`
(`cli.drawing_round_corner_reported`).

## A quote package for a service

**The answer:** `path`, `size` (bytes) and `files`, each with its `name` in
the Zip and its `kind`: `step` and `flat_pattern` with `body`, `drawing`
with `drawing` (uid) and, for a sheet written alone, `sheet` (index).

## .par, .psm and .asm import

- **Report** (`report`), a component's: `file`, `format` (`par`, `psm`),
  `release`, `modeller_version`, `material`, `flat_pattern`, `bodies` (as
  the XT import's), `hidden_bodies`, `built_bounds`, `bounds`, `checks`,
  `pass`, `items`, `notices`, `warnings`, `seconds`. An assembly's:
  `file`, `format` (`asm`), `release`, `occurrences` (counts: `placed`,
  `hidden`, `suppressed` and those left out), `placements`, `files` (each
  linked file: how it was found, its outcome and its `report`), `parts`
  (`files`, `imported`, `missing`, `failed`), `assemblies`, `bodies`
  (`stored`, `built`, `solids`, `valid`), `boxes`, `pass`, `notices`,
  `warnings`, `seconds`. The command's result: `file`, `format`,
  `notices`, `report`.

## Tear slits in Flat Pattern views

A Flat Pattern drawing view leaves out the projected edges of each slit's
notch, visible and hidden: an edge all inside the slit (its bottom, its
shorter side, the thickness's edges seen end on) and the part of a side
that runs on past the mouth between the mouth and the bottom
(`drawing_flat::with_tears`, within 0.000001 mm of the slit's band). The
tear's line is drawn in their place as a visible edge, cut by a detail's
circle and breaks as the view's edges are. The `drawing` query's
`flat_pattern` adds `tears` (`[{"line": [a, b], "length"}]`, its ends on
the sheet, its length in model mm). Only a notch the clearance wide is a
tear (`flat_tears::notches`); other reliefs are drawn as their edges are.
