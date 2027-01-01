{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "bend_table",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/bend_table.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/bend_table.json)

Queries \> bend\_table

## Native reference text

### bend_table

The bend table of a sheet's Flat Pattern without a file. An MCP read-only
query.

```json
{"query": "bend_table", "body": "F3.b0"}
```

Arguments: `body`, and optional `reference_side` (`front` or `back`, for this
answer only). It answers what [export_bend_table](#bend-table-export) writes
in JSON: `bends` and `rows`, in the [bend order](#bend-order), each row with
`order`, its bend's number. An invalid or blocked sheet gives the Flat
Pattern's refusal. Code: `core/model-api/src/lib.rs` (`Query::BendTable`).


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

### Feature definitions > sheet_rules

| Field | Meaning |
|---|---|
| `thickness` | The sheet's thickness. |
| `bend_radius` | The inside radius of bends that do not give their own. |
| `allowance` | How bends develop: one of the [allowance methods](#allowance-methods), `k_factor` (`{"type": "k_factor", "k": …}`: the neutral surface `k` of the thickness from the inside), `bend_allowance`, `bend_deduction`, `crease_table`, `kerf_bend`, `bend_table` or `equation` ([Rules: bend table and unfold equation](#rules-bend-table-and-unfold-equation)). |
| `reference_side` | `front` or `back`: with `front` a Face's material runs from sketch offset 0 to `+thickness`, with `back` from `-thickness` to 0 along the sketch normal (a Face's `thickness_side` may change it per Face). |
| `bend_relief` | `{"type", "width", "depth"}` with `rectangular`, `round` or `slit` (Tear: no material removed, its width and depth may be 0); used where a flange, bend or fold ends inside the sheet ([Bend reliefs](#bend-reliefs)). |
| `corner_relief` | `{"type", "width", "depth"}` with `rectangular`, `round` or `tear` (not `slit`); supplies the Corner Relief feature when that has no override, and the relief a Flange cuts by itself where its bend meets another bend at a corner. Corner relief uses `width` for the rectangular and round shapes; `depth` is kept in the definition (it must still be a length above the tolerance). |
| `flange_corner_relief` | Optional `true` or `false`: whether a Flange whose bend meets another bend at a corner cuts `corner_relief` there ([`sheet_corner_relief`](#sheet_corner_relief)). |
| `process` | Optional: `metal`, `board` or `laser_sheet`; left out, the component's material decides ([Sheet process profiles](#sheet-process-profiles)). |
| `kerf` | Optional: the cutting beam's width, mm, at least 0, default 0 ([Sheet process profiles](#sheet-process-profiles)). |
| `flute` | Optional: the board's flute, for a crease table. |
| `standard_box` | Optional: the options of the standard box the rules were made for ([`add_standard_box`](#add_standard_box)). |
| `manufacturing` | Optional: what the shop can cut and bend, for the Manufacturing Check ([Limits for the Manufacturing Check](#limits-for-the-manufacturing-check)). |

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

### Flat Pattern > Bend notes and bend tables on drawings

A Flat Pattern view's bend notes start with the bend's number (`1: UP 90°
`number`. The bend table on a drawing view
(`bend_table`), a row per bend in the bend order: [Tables on drawing
views](drawing-annotations.md#tables-on-drawing-views). Code:
`drawing_flat.rs` (`bend_numbers`).
(`bend_numbers`), `tables_def.rs` (`BEND_COLUMNS`, `check_bends`).

### Flat Pattern views > Flip: the other side of the blank

- A Flip touches nothing else: the body's Flat Pattern item (its Seen
  From, fixed face, x axis and bend order), the `bend_table` query,
  `export_flat_pattern_dxf`, Export Bend Table, cut sheets and other
  views. Each side's evaluation is kept apart in the model's Flat Pattern
  cache (keyed by body and side), so a flipped view does not evaluate the
  blank again each time it is drawn and does not push the body's own side
  out.

### Snap to Grid > What `drawing_snap` snaps

The commands place exactly where they are told; the `drawing_snap` query
([Dimension spacing](drawing-annotations.md#dimension-spacing)) says where
a placing click or a drag snaps. While the drawing's `snap_grid` is on and
the query is not `free`:

- `add_drawing_annotation` with its `at`: an annotation with a place of
  its own on a view (every type but center marks, centerlines, center
  patterns and edge extensions) to the nearest point of its view's grid,
  an angle's arc to a radius of whole steps on the line from its corner
  through the click; a table (`hole_table`, `parts_list`, `bend_table`)
  and a `text` on the sheet (a `text` drawn in a view: its view's grid)
  to the sheet's grid. The answer: `{"at", "snapped": true, "grid":
  step}`, a dimension's with what it says of the dimension placed
  (`type`, `line_offset`, `label`, …) but no `spacing`: on the grid, the
  grid takes the place of the spacing snap.

## Annotations on drawing views

| `type` | Picks | Shows |
|---|---|---|
| `dimension` | one or two | the dimension its picks choose, stored as that type ([Dimensions chosen by their picks](#dimensions-chosen-by-their-picks)) |
| `linear` | two | the distance of the picks along the view's x (`"along": "horizontal"`), its y (`"vertical"`) or `"aligned"` (square to a straight edge picked, else along the line between them), or along or square to a reference edge (`"parallel_to_edge"`, `"perpendicular_to_edge"` with `reference`: [Linear dimensions aligned to an edge](#linear-dimensions-aligned-to-an-edge)); left out, from the placing click ([Linear and ordinate dimensions](#linear-and-ordinate-dimensions)); a straight edge stands for its middle, its extension line starts at its end nearer the dimension line |
| `angle` | two straight edges, circles or arcs seen edge on, free-form edges drawn as straight lines, centre lines, edge extensions' lines or straight lines drawn in the view | the angle of one sector of their crossing as seen, an arc about their corner (refused for parallel ones) with an arrow at each end, each along the chord from its tip to the arc's point an arrow length back so that its base's middle lies on the arc; the value outside the arc's middle, across its bisector, its near edge 1 mm clear of the arc whatever the text's height ([Angles](#angles)) |
| `radius`, `diameter` | a circle or a round face, or a centre pattern's circle | its true radius or diameter: end on, a line from the centre (across for a diameter) to the rim, run on to the text on a shoulder; from the side, a linear dimension across it ([Radii and diameters](#radii-and-diameters)) |
| `ordinate` | an origin and a point | the point's coordinate from the origin along the view's x or y (`along`), on a leader to the origin's level |
| `center_mark` | a circle seen end on, or a round face from the side | crossed centre lines beyond the rim, or the face's centreline ([Centre marks, centrelines and extensions](#centre-marks-centrelines-and-extensions)) |
| `centerline` | a round face, two circles or points, two parallel edges, or two concentric arcs | the axis; the line through the centres; the line halfway between the edges, over both; a curved slot's centre arc. A circle seen edge on counts as the straight line it is drawn as: two of them, or one beside a straight edge or a section's cut line, whose lines are parallel and not one line give the line halfway between those lines, over both (a turned part's end faces' rims: square to its axis, as long as the larger rim); two drawn on one line keep the line through their centres. A circle seen tilted (drawn as an ellipse, as on an isometric view or on an inclined face) is no such line: it counts by its centre, so two of them give the line through their centres |
| `center_pattern` | one circle seen end on, or several | the pattern's circles found from one, with the circle or the line through their centres |
| `edge_extension` | two straight edges, or one | thin lines running the edges on to where they meet, or one edge beyond its ends |
| `note` | one | `text` (lines split at `\n`) on a shoulder, a leader to the pick's point nearest where it was clicked ([Leaders and symbols](#leaders-and-symbols)) |
| `datum` | one | the letter (`letter`; the first one neither the drawing's datum labels nor the model's have) in a square on a leader ending in a filled triangle (ISO 5459; a filled dot on a face picked face on, `terminator`): the triangle's base along the pick at the tip (an edge's direction, a circle's tangent, a round face's outline; square to the leader on a point), on the square's side of it; the leader from the triangle's apex to the middle of the square's side that faces it (bottom, top, left or right), never through the square or its letter |
| `frame` | one | `frame`'s cells (the characteristic's symbol drawn as lines, the zone, the datums) on a leader from the end of the frame its arrow lies beyond, else from the middle of its lower or upper side, never through the frame |
| `finish` | one; none on the sheet | ISO 1302's symbol on the surface: `finish` `{"process": "any" \| "removal" \| "no_removal", "text": "Ra 1.6", "rotation": 30, "stand": "left"}`, square to its pick on the side away from the material unless turned by `rotation`; without `view`, with `sheet` and `at`, a symbol of the sheet |
| `hole_callout` | a hole's circle seen end on, or its round face from the side | the lines the model's hole callout writes for that hole, on a shoulder with a leader to the pick ([Hole callouts on drawing views](#hole-callouts-on-drawing-views)) |
| `weld` | one: an edge, a corner or a joint's edge | a weld symbol by ISO 2553 or AWS A2.4 as the drawing's standard says ([Weld symbols on drawing views](#weld-symbols-on-drawing-views)) |
| `edge_break` | one: an edge or a corner | an edge break symbol by ISO 13715 ([Edge break symbols on drawing views](#edge-break-symbols-on-drawing-views)) |
| `hole_table`, `parts_list`, `bend_table` | none, or a hole table's origin | a table ([Tables on drawing views](#tables-on-drawing-views)) |
| `balloon` | one: an edge or a face of a component's body | that component's number in a parts list, in a circle on a leader to the pick |
| `line`, `arc`, `rectangle`, `hatch`, `text` | none (`refs` for a drawn item's points) | lines, arcs, rectangles, hatches and texts drawn outside the model, in a view or on the sheet ([Lines, arcs, texts, rectangles and hatches](#lines-arcs-texts-rectangles-and-hatches)); a `text` on the sheet is a text note |

### Annotations on drawing views > Colours, letters and hidden annotations

**Colour.** Every annotation on a view takes a colour of its own
(`AnnotationType::takes_color`): a dimension (`linear`, `angle`,
`radius`, `diameter`, `ordinate`), `hole_callout`, `center_mark`,
`centerline` and `center_pattern`, a leader `note`, the symbols (`datum`, `frame`, `finish`,
`weld`, `edge_break`), a `balloon`, an `edge_extension` and the tables
(`hole_table`, `parts_list`, `bend_table`); so does a text, a surface
finish symbol and a custom table on the sheet (stored as the note's
`color`). An annotation of what is drawn on the sheet takes one too.
`edit_drawing_annotation`'s `color`, one of `red`, `yellow`, `green`,
`cyan`, `blue`, `magenta`, `gray`; `null` sets it back to Auto (the
sheet's ink). It is stored as the annotation's `color` (left out for Auto)
and listed in the `drawing` query's annotation entries, each of which says
whether it takes one (`takes_color`) and a text colour
(`takes_text_color`), what the Drawing panel shows its rows by. A line,
an arc, a hatch or a text drawn in a view or on the sheet keeps its pen in
the sheet's ink and is refused a colour (`only an annotation, a text on
the sheet, a symbol or a table has a color of its own: …`). A table's
colour is its grid's and its texts'; a balloon's its circle's, leader's
and number's; a symbol's its lines', leader's and texts'.

## Tables on drawing views

| `type` | Picks | What it is |
|---|---|---|
| `hole_table` | none, or one point: its origin | the round holes of the bodies the view shows that the view sees end on (`Kernel::round_holes`, with the threads of the `threads` query), where it shows them (in a detail's circle, beside breaks, behind a section's plane), tagged in the view beside each hole and listed |
| `parts_list` | none | the components the view shows, each once with how many of its occurrences the view shows, and the parts to buy of what it shows (purchased items of designs, a printable bearing's balls: [Purchased items of a design](linked-designs.md#purchased-items-of-a-design)); numbered |
| `bend_table` | none | the bends of the Flat Pattern its view shows, a row per bend in the bend order ([Bend Order](sheet-metal.md#bend-order)) |
| `balloon` | one: an edge or a face of a component's body | that component's number in a parts list, in a circle on a leader to the pick |
| `parameter_table` | none, and no view: it is on the sheet | the design's parameters with their values ([Parameter tables on drawings](#parameter-tables-on-drawings)) |

#### Drawing annotations' commands and queries > `drawing_snap` > Snap to Grid

While the drawing's `snap_grid` is on ([Snap to Grid on a drawing's
sheets](drawing-views.md#snap-to-grid):
the step `grid`; the sheet's grid through the sheet's lower left corner,
a view's through its `place`) and the query is not `free`:

- `add_drawing_annotation` with its `at`: an annotation with a place of
  its own on a view (every type but centre marks, centrelines, centre
  patterns and edge extensions) to the nearest point of its view's grid,
  an angle's arc to a radius of whole steps on the line from its corner
  through the click; a table (`hole_table`, `parts_list`, `bend_table`)
  and a `text` on the sheet (a `text` drawn in a view: its view's) to the
  sheet's grid. The answer: `{"at", "snapped": true, "grid": step}`, a
  dimension's with what it says of the dimension placed but no `spacing`:
  the grid takes the place of the spacing of the dimension before.

## Table formats kept in the sheet template

A sheet template keeps, besides its frame, title block and revision
table, the format a new table of each kind starts with on its sheets:
`table_formats`, keyed `parts_list` (a Bill of
Materials), `hole_table`, `bend_table`, `inspection_table` ([Inspection
balloons and tables](#inspection-balloons-and-tables)) and
`parameter_table` ([Parameter tables on
drawings](#parameter-tables-on-drawings)). A format is a table's
settings (`table` of the `drawing` query's annotation) without `place`,
with `height` (its letters', paper mm; the drawing's when left out):
the columns and their order, `sort`, `descending`, `title`,
`column_formats`, `row_height`, `header_row`, `header_style`,
`split_rows`, `repeat_header`, `split_side`, `split_gap`, a bill of
materials' `levels` and `group_identical`, a hole table's `tags` and
`origin`, and its `dock` when the table was docked (a free table's place
is not kept). Left out of a template while it has none, so older
template files read and write as before; a format with a `place`, an
unknown field or settings its kind refuses makes the template invalid
(`its hole_table format: …`). A Custom Table holds cells, not a format,
and has none.

- **New tables.** `add_drawing_annotation` of a `parts_list`,
  `hole_table` or `bend_table` on a sheet whose template keeps a format
  for its kind starts the table with it, placed `at` (a docked format's
  place worked out from its dock), with the format's `height` unless
  `height` is given; its `table` settings then change what they give
  (the tools send only the options changed from their defaults, so
  Rows, Group identical parts, Origin and Tags left alone keep the
  format's). A format whose widths or row height its letters do not fit
  is refused ("the sheet template's format for a parts list does not
  fit its text: …"). A property column the design lacks shows empty
  cells.
