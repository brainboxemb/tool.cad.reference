{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drawing_snap",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drawing_snap.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drawing_snap.json)

Drawing annotations' commands and queries \> \`drawing\_snap\`

## Upstream example (not replay-verified)

```json
{
  "point": {
    "at": [
      150,
      120
    ],
    "drawing": "D1",
    "view": 1
  },
  "query": "drawing_snap"
}
```

## Native reference text

Drawing annotations' commands and queries > `drawing_snap`

| Query | Fields | Result |
|---|---|---|
| `drawing_snap` | `command`: an `add_drawing_annotation` with its `at`, an `edit_drawing_annotation` with its `move`, an `add_drawing_view` with its `at` or an `edit_drawing_view` with its `move` or its `arrow_move` ([Snap to Grid for views and arrows](#snap-to-grid-for-views-and-arrows)); or `point`: `{"drawing", "at": [x, y], "view"?: id, "along"?: "x" \| "y", "slide"?: [dx, dy]}` ([A point sliding along a line](drawing-views.md#a-point-sliding-along-a-line)); `free` (false): placed as given, only the result's description | `at` (a new one) or `move` (a drag): the snapped place, or the one given; `snapped`; what that place gives (below) |

### Drawing settings > Labels and letters of views

**A dimension's drag preview.** `drawing_snap` of a dimension's `move`
answers `preview: {"group", "box"}`, the dimension laid out where it goes
(snapped, or free with `free`), as it does for a hole callout.

### Shaded drawing views > A dragged balloon's preview

`drawing_snap` of a balloon's drag (`edit_drawing_annotation` with its
`move`) answers its `preview` as for a dimension or a hole callout: the
balloon's group where the drag puts it (its circle with its number, the
row's of the sheet's first parts list that lists its pick, its own view's
lists first, `?` when none does, and its leader from its anchor) and its
box. Off the grid the drag is not snapped (`snapped: false`, `move` as
given, its `text_offset`); on the grid it is snapped, with the preview.

### Picks on drawing views > Where a Break's clicks snap

The `drawing_pick` query takes `break` (`"horizontal"` or `"vertical"`,
the Break's direction) with `want: "snap"` (`drawing_break_snap.rs`); its
answer is, in this order:

3. Else, while the drawing's Snap to Grid is on, the click's coordinate
   along the direction on the sheet's grid (as `drawing_snap`'s `along`
   puts a break's side, [Snap to Grid](#snap-to-grid)): `seen` `"grid"`,
   `pick` `{"grid": true}`.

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

- `edit_drawing_annotation` with its `move`: the annotation's placing
  point (`mitcad_model_drawing::annotate::placing_point`: a dimension's
  line under its text, an ordinate's end, a leader's text, a table's
  place) to the grid point nearest where the drag takes it, a text note's
  or a text's place likewise. A note's, a datum label's, a frame's, a hole
  callout's or an edge break symbol's leader snaps to 45 degrees where it
  would, its text then moved along the leader to the grid's line across
  it (`angle` and `grid` in the answer; only `angle` where the leader
  would not keep its angle so). The answer's `move` is the drag that puts
  it there, with `snapped` and `grid`.

- `edit_drawing_view` with its `move`: the view's place to the nearest
  point of the sheet's grid; a view aligned with its parent only along
  its parent (its other coordinate as dragged: the command keeps it in
  line); a linked drawing view's place too. Answer: `{"move", "snapped",
  "grid"}`; while Snap to Grid is off or `free`, the move as given with
  `"snapped": false`. A view that is not there is refused.

- **A point** instead of a command: `{"drawing", "at": [x, y], "view"?:
  id, "along"?: "x" | "y"}` (sheet mm). `at` goes to the nearest point of
  the sheet's grid, or of the grid of `view` (a view or a linked drawing
  view: the same step through its `place`) when given; with `along` only
  that sheet coordinate snaps, the other stays as given. Answer: `{"at",
  "snapped": true, "grid": step}`; while Snap to Grid is off or free
  `{"at": as given, "snapped": false}`. Refused in words: both a
  `command` and a `point` (`drawing_snap snaps a command or a point, not
  both`), a point that is not two numbers, a view the drawing does not
  have. The application asks it for a Line's or an Arc's click (In the
  View Clicked: the grid of the view clicked first; On the Sheet: the
  sheet's; a drawn line's or arc's end dragged: on the grid of its view
  or the sheet's), a break's side (the sheet's, `along` its Direction:
  Horizontal `x`, Vertical `y`; a view turned a quarter carries its
  breaks into its turned frame, so Horizontal is the sheet's x on every
  view), a detail circle's middle and edge (the sheet's), and a dragged
  label's or letter's anchor where the drag takes it (the sheet's).

`drawing_snap`'s answer to a placing click (`add_drawing_annotation` with
`at`) also gives `label`, what the annotation writes there as the sheet
writes it (a dimension's value with its prefix, decimals and tolerance,
its own words before and after), and a dimension's `value` (mm or
radians); neither when it would be broken. The application shows them in
its preview (`drawing_spacing.rs`, `snap_new`;
`drawing_annotations.rs`, `placed_label`).

Several selected items dragged together are moved by one snap, the one of
the item the drag starts on: the application asks `drawing_snap` for that
view's or annotation's `move` and gives the answer's `move` to every
`edit_drawing_view` and `edit_drawing_annotation` of the selection (an
annotation whose view moves with the selection keeps its place on its
view's grid and is not asked).

### Snap to Grid > Labels and letters moved

A detail's letter beside its circle on its parent is moved on its own as
a section's: `edit_drawing_view` takes `letter_move` with `end` 0 and
`letter_reset` 0 on a detail view (undo `Move a letter of view 3 of
Drawing1`, `Reset a letter of view 3 of Drawing1`); kept in its
`letter_offsets`' first (the second stays zero), from its place up and
right of the circle, so that it follows the circle when the circle or the
parent moves; saved with the drawing. Its `letter_boxes` has one box.
Refused in words: end 1 (`a detail has one letter, the first`), a view
without a letter to move (`only a section, a detail or an auxiliary view
has a letter to move`); a file with a detail's second offset not zero: `a
detail has one letter`. The `drawing` query's views on the sheet asked for
give `letter_at`: a section's two letters' anchors (the line's start's
first, as `letter_boxes`) or a detail's one letter's (`[[x, y]]`, the
start of its text's baseline). A drag snaps by asking `drawing_snap` the
`point` for the anchor plus the drag and sending the difference as
`label_move` or `letter_move`'s `by`.

Code: `core/model-drawing/src/grid.rs` (the grid's arithmetic and the
snaps), `annotate::placing_point`, `core/model-api/src/drawing_spacing.rs`
(`drawing_snap`, `snap_point`, `snap_new`), `core/model-api/src/drawings.rs`
(`edit_drawing`, `add_drawing_view`'s `on_grid`, `edit_drawing_view`'s
letters, `label_move`, `label_offset`, the sheet's `label_at` and
`letter_at`), `mitcad_model_drawing::compose` (`PlacedView::label_group`,
`PlacedView::label_at`, `detail_letter_at`, `detail_letter_box`,
`DetailMark::letter_offset`). Tests:
`core/model-tests/drawing-views/src/grid_snap_tests.rs` (the mock kernel:
the grid and the switch kept, refused out of range, saved and read back,
undone; a view dragged lands its place on a 5 mm point, free and off as
dragged; a projected view snaps along its parent only and stays in line;
a new view placed `on_grid` takes a grid point, its projected view along
it; a dimension's line and text, and a note's text, land on the view's
grid (through its place, not the sheet's origin) and stay on it when the
view is dragged onto the sheet's grid; a text on the sheet snaps to the
sheet's grid), `core/model-tests/drawing-views/src/grid_picks_tests.rs`
(points, labels, letters, Line, Arc, Break and Detail View),
`core/model-tests/drawing-views/src/silhouette_tests.rs` (a section's and
a detail's labels dragged, moved with their views, put back and kept in
the file), the unit tests of `grid.rs`; the Linux UI test
`tools/ui-drawing-snap-grid-test.sh`.

## A point sliding along a line

[`drawing_snap`](drawing-annotations.md#drawing_snap) of a `point` takes
`slide`, a direction on the sheet (`[dx, dy]`, any length but none):

```json
{"query": "drawing_snap", "point": {"drawing": "D1", "at": [232.4, 177.1], "slide": [0, 1]}}
```

While the drawing's Snap to Grid is on and the query is not `free`, the
point stays on the line through `at` along that direction and goes to the
nearest place on it where the coordinate that changes most along the
direction (x where both change alike) lies on the grid, the sheet's or that
of `view`: along the sheet's y the nearest grid y, `at`'s x kept; on a
diagonal through a grid point the nearest grid point on it. Answer as for
any point: `{"at": [232.4, 175], "snapped": true, "grid": 5}`; while Snap to
Grid is off or `free`, `at` as given with `"snapped": false`. Refused in
words: `slide` with `along` (*a point to snap keeps one coordinate or slides
along a direction, not both*) and a direction without a length (*the
direction a point to snap slides along has a length*).

# Drawing annotations

Each command and query of this topic has one entry, a heading with its
name: [`add_annotation`](#add_annotation), [`edit_annotation`](#edit_annotation),
[`delete_annotation`](#delete_annotation), [`annotations`](#annotations-1),
[`next_datum_letter`](#next_datum_letter),
[`geometric_characteristics`](#geometric_characteristics),
[`set_annotation_text_height`](#set_annotation_text_height),
[`annotation_text_height`](#annotation_text_height) (the model's
annotations); [`add_drawing_annotation`](#add_drawing_annotation),
[`edit_drawing_annotation`](#edit_drawing_annotation),
[`delete_drawing_annotation`](#delete_drawing_annotation),
[`propose_drawing_welds`](#propose_drawing_welds),
[`drawing_pick`](#drawing_pick), [`drawing_snap`](#drawing_snap),
[`drawing`](#drawing) (a drawing's annotations, picks and sheets);
[`edit_drawing_sheet`](#edit_drawing_sheet),
[`edit_drawing_title_block`](#edit_drawing_title_block) (sheets and title
blocks); [`sheet_metal_list`](#sheet_metal_list). The sections before
the entries say what the entries share: the annotations' fields, the
picks on a drawing's views, the annotation types and how they are drawn.

## Annotations on drawing views

Dimensions, centre marks and centrelines, leader notes, datum labels,
feature control frames, surface finish, weld and edge break symbols, hole
callouts, tables and balloons on a drawing's views, lines, arcs, texts and
hatches drawn in them, and text notes, symbols, lines and texts on its
sheets (`core/model/src/drawing/annotate_def.rs`,
`core/model-drawing/src/annotate.rs`, `api/drawing_annotations.rs`). One
engine with the [annotations of the model](#annotations): a dimension's
value is written by the same code, with its prefix (Ø, R), decimals, own
text (`format`: `decimals`, `prefix`, `before`, `after`, `replace`, and
the length display), tolerance (`tolerance`: `symmetric`, `deviations`,
`limits` or an ISO 286 `fit` code) and the same checks; a datum label's
letter and a frame's `frame` are those of [Datums and feature control
frames](#datums-and-feature-control-frames). The commands are
[`add_drawing_annotation`](#add_drawing_annotation),
[`edit_drawing_annotation`](#edit_drawing_annotation) and
[`delete_drawing_annotation`](#delete_drawing_annotation); the queries
[`drawing_pick`](#drawing_pick) (what a click picks),
[`drawing_snap`](#drawing_snap) (where a placing click or a drag lands)
and [`drawing`](#drawing) (the sheet as drawn).

**Places** are kept in millimetres of paper, relative to the picks, so
an annotation keeps its look at any scale and moves with its view and the
model: `line_offset` (a linear dimension's line across from the middle
of its picks, an ordinate's level from its origin, an angle's arc radius,
at least 2 mm whether dragged, placed or given; when left out, a linear
dimension's line goes 10 mm beyond the view's box on the side of its
picks), `text_offset` (along and across a dimension line; a leader's
text, a datum's square, a frame, a symbol from the arrow's point: 10, 8
by default, a datum's square's lower middle 0, 12, a balloon's circle 12,
10, a weld symbol's reference line 12, 10; a circle's text and a hole
callout's on a circle seen end on from its centre), `at` (where a
leader's pick was clicked, in view millimetres), `tip_along` (where a
leader's tip sits along its pick: [Leaders and symbols](#leaders-and-symbols)).
The commands place exactly where they are told; the application asks
[`drawing_snap`](#drawing_snap) where a click or a drag lands.

#### Annotations on drawing views > Dimensions > Dimensions chosen by their picks

The same pick twice is one pick, so a circle or an edge picked twice
gives its own dimension, never 0 mm; two picks on one point (a circle and
its own centre) are refused (`the picks lie on one point`), as are a point
alone (`a point alone measures nothing`), a section's cut face picked
whole, without `on_cut` (`a cut face picked whole spans its gaps`), and
more than two picks (a baseline or a chain takes them). `drawing_pick`
asked with neither `type` nor `want` (Auto) says whether its pick makes
such a dimension alone, `"alone": true`, else `"alone": false` and
`next`, the refusal's words: the application then waits for a second pick
and says so, instead of placing. A dimension of a type of its own
(`linear`, `angle`, `ordinate`, …) takes its picks as given; the
application drops a pick its tool already has (`Drawing pick: picked
already`). [`drawing_snap`](#drawing_snap) answers what the placing click
makes (`type`, `along`, a linear one's `ends` and `direction`), for the
application's preview; its `type` says `diameter` as soon as the second
pick makes one.

Code: `chosen_dimension` in `core/model-api/src/drawing_annotations.rs`,
`core/model-api/src/drawing_annotations/round_outlines.rs` (`across`).
Tests: `core/model-tests/drawing-views/src/chosen_dimension_tests.rs` (on
a plate's top: a hole's diameter, a slot side's radius, an edge's length
placed above, beside, between and beyond, an angle, parallel edges'
distance, a hole to an edge aligned, the slot's centre to a hole by the
placing click, the same pick twice, picks on one point, the `drawing_snap`
answer, the slot's centre arc, snapping points; a section's cut edge
alone the length of the piece under the click),
`core/model-tests/drawing-views/src/round_outline_tests.rs` (a round face
split along its outlines in a top view: Auto on its two edges, either
order, and on one with the face, Ø9; Linear 9 without Ø; a line of another
face on the outline's line, and edges where flat faces meet the round
one, a distance), `cross_hole_tests.rs` (a cross hole of diameter 9 in a
section along its axis: Auto on one cut line, on both or on a click there,
and a Diameter on one, make a diameter of 9 on the face picked whole; the
same in a detail view of the section; in the front view a Diameter, Auto
and a Center Mark take it), `fillet_radius_tests.rs` (Radius, Diameter and
Auto on either side's arc of a fillet cut through its axis, the section's
line on the axis and 0.4 µm off it) and `tangent_tests.rs`.

#### Annotations on drawing views > Dimensions > Linear and ordinate dimensions

An **ordinate** measures along its `along` (Horizontal when left out),
never where the click lies: the click only places its value, at the level
its `line_offset` gives. Several ordinates from one origin are separate
`add_drawing_annotation` commands with the same first pick: each its own
undo step, its own `along` and its own signed value, kept as placed when
later ones are added along another axis. `drawing_snap`'s answer to an
ordinate's placing click gives `ends` (its origin and the point it
dimensions, sheet mm) and `direction` (the axis it measures along, a unit
vector on the sheet, as turned with its view), so that the preview draws
its line from the point across the axis to the click's level
(`made` in `core/model-api/src/drawing_spacing.rs`, `ordinate_axes` in
`annotate.rs`; `ordinate_series_tests.rs`,
`tools/ui-drawing-ordinate-series-test.sh`).

#### Annotations on drawing views > Dimensions > Angles

- `drawing_snap` of an angle's placing click answers the sector the click
  would measure: `corner` (sheet), `rays` (unit, sheet) and
  `reverse_a`/`reverse_b`.

#### Annotations on drawing views > Dimensions > Radii and diameters

End on, a radius or a diameter is a line from the centre (across for a
diameter) to the rim, run on to its text on a shoulder; its text is kept
from the centre. From the side (a circle seen edge on, a round face seen
from the side) it is drawn as a linear dimension across it, and its drag
(`move`, and `drawing_snap`'s answer for it) moves it as a linear
dimension's does: the drag's part across the line moves the line
(`line_offset`), its part along the line moves the value along it
(`text_offset`'s along part), also past either extension line, the line
run on to it, under ISO and ASME. The drag starts from where the
dimension is drawn: a line placed by itself (no `line_offset`; beyond the
face's end) from that place, and under ASME a value that does not fit
between the feet, drawn beyond the line's end, from there. A circle seen
end on drags its text from the centre (`moved`, `side_on`, `round`,
`asme_drawn_between` in `annotate.rs`; `core/model-drawing/src/annotate_side_on_drag_tests.rs`).

#### Annotations on drawing views > Dimensions > ASME layout

- **A value past the line's end.** A value that does not fit between the
  feet is drawn beyond the line's end, past an arrow, the line run on to
  it. A drag of such a dimension without a `text_offset` (`move`, and
  `drawing_snap`'s answer for it) starts from where the value is drawn, as
  far beyond the end as the value's width in its own letters (`height`,
  else the drawing's) takes it: a drag of nothing leaves the value where it
  is, and the value follows the pointer from there (its `text_offset` gets
  the along part that keeps it in place, plus the drag's along part). A
  value that fits, a short upright line's elbow and every ISO dimension
  start their drag from the line's middle (`annotate::moved` with the
  dimension's words; `linear_feet`, `asme_drawn_along`, `value_words`).

### Annotations on drawing views > Hole callouts on drawing views

A drawing annotation of the type `hole_callout` writes a hole's size
information on a leader note, picked on the view instead of a hole table:

- **Its arrow**: on a circle seen end on its text is kept from the hole's
  centre, as a diameter dimension's is (`text_offset`: the shoulder from
  the centre, paper mm; stored with `"text_from_center": true`), and the
  arrow lands where the line from the shoulder to the centre crosses the
  circle, so the leader always points at the centre: placed left of the
  hole the arrow is on its left, and a drag of the text (`shift`) takes the
  arrow round the hole; the 45° snap of a leader's drag (`drawing_snap`)
  turns it about the centre. Without `at` its text goes up and right of
  the circle's right side. On a round face seen from the side the arrow
  stays at the pick's point nearest where it was clicked, its text kept
  from it. A callout of an older file (no `text_from_center`) keeps its
  text where it was drawn: its `text_offset` (from where its arrow was) is
  read so when it is drawn, its arrow then pointing at the centre, and
  stored from the centre at its next move. `edit_drawing_annotation`'s
  `text_offset` is from the centre.

## Edge break symbols on drawing views

Moved as a weld symbol's reference line is (`move`, a drag snapping its
leader to 45° steps in `drawing_snap`, `at`), turned with its view; it
follows its pick as every annotation does, and is broken when the pick is
gone. Not drawn: ISO 13715's direction of a passing or undercut (its areas
a2 and a3) and its general indication for all edges of a part.

### Drawing annotations' commands and queries > `edit_drawing_annotation`

Each field is described with what it sets: [Leaders and
symbols](#leaders-and-symbols) (`slide`, `terminator`, `finish`),
[Dimensions](#dimensions), [Colours, letters and hidden
annotations](#colours-letters-and-hidden-annotations), [Tables on drawing
views](#tables-on-drawing-views), [Lines, arcs, texts, rectangles and
hatches](#lines-arcs-texts-rectangles-and-hatches), [Centre marks,
centrelines and extensions](#centre-marks-centrelines-and-extensions).
The commands move a leader's text exactly as told; the application's drags
ask [`drawing_snap`](#drawing_snap) first.

### Drawing annotations' commands and queries > `drawing_snap`

The commands place exactly where they are told; the application asks
`drawing_snap` with the command its click or drag would run and runs that
command with the answer's place. Both a `command` and a `point` are
refused (`drawing_snap snaps a command or a point, not both`), as are
another command, a point that is not two numbers and a view the drawing
does not have. Code: `core/model-api/src/drawing_spacing.rs`
(`drawing_snap`, `snap_new`, `snap_moved`, `made`, `balloon_preview`),
`core/model-drawing/src/spacing.rs` (`gauge`, `spacing`, `snap_place`,
`snap_move`), `core/model-drawing/src/grid.rs`. Class: the model's.

## Linear dimensions aligned to an edge

- `drawing_snap` of such an `add_drawing_annotation` (its placing
  preview) answers `along` and the `direction` it measures along, and the
  value it will write (`label`, `value`).

## A dimension's hidden end

A radius seen from the side (a circle seen edge on, a round face's
outline) runs from the axis to the rim on the half its placing click
lies on, above or below the axis as the view shows it (`at` of
`add_drawing_annotation` and `edit_drawing_annotation`, and
`drawing_snap`'s preview). A drag of its value across the axis (`move`)
takes it to the other half, its value where the drag left it. The file
keeps the half as `other_half: true` when it is the half against the
circle's `across` (left out: the half it was always drawn on). An arc
seen from the side keeps its radius on the half it reaches farther,
whatever the click, unless it reaches about as far (within 1 % of its
radius) into both: then the click's half. A side-on diameter, an end-on
radius and the dimensions without these fields are placed and drawn as
before.

## Docked tables

- **`drawing_snap`** of an `edit_drawing_annotation` with its `move` on a
  table: where the drag puts the box within 3 mm (`table_dock::REACH`) of
  a corner (both its sides within reach), the nearest such corner, else
  of a side, the nearest such side: the answer `{"move", "snapped": true,
  "dock": {"outline": "frame" | "title_block", "at": …}}` puts the box
  flush there. A box that would then overlap the title block (the frame's
  lower right corner while the block is drawn), or that lies beside a
  side rather than along it, does not snap to it. This snap goes before
  Snap to Grid; out of every outline's reach the grid's snap (or none)
  as before. `free` (Shift or Alt) skips both; `together` (several
  selected items dragged by one snap) keeps to the grid.

```json
{"query": "drawing_snap", "command": {"cmd": "edit_drawing_annotation",
  "drawing": "D1", "annotation": 1, "move": [58.5, 166]}}
→ {"move": [60, 167], "snapped": true,
   "dock": {"outline": "frame", "at": "upper_right"}}
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 1,
 "move": [60, 167], "table": {"dock": {"outline": "frame", "at": "upper_right"}}}
```

Code: `core/model-leaves/src/drawing/tables_def.rs` (`TableDock`, `DockOutline`,
`DockSpot`, `TableSettings::dock`), `core/model-drawing/src/table_dock.rs`
(`Outlines`, `table_box`, `shift`, `docked_place`, `snap`),
`core/model-api/src/drawing_annotations/table_dock.rs` (`drawn_place`,
`drawn_table_place`, `snap_table_drag`), `drawing_spacing.rs`
(`snap_moved`), `drawing_tables.rs` (`TableEdit::dock`). Tests: the unit
tests of `table_dock.rs` and
`core/model-tests/drawing/src/table_dock_5473_tests.rs` (mock kernel: a
Bill of Materials on an ISO and an ANSI sheet docked on the frame's upper
right corner and on the title block's top, flush after a column and a
component are added, free after a drag off every snap and as dropped
with Shift, undone, saved and read again; a hole table and a bend table
docked and flush as their columns change; a Blank sheet snapping
nothing; a dock the title block has no side of refused). The
application:
[app/COMMANDS.md](../../../../app/COMMANDS.md#drawing-tables-docked-to-the-frame-and-the-title-block-mitcad5473).

## Notes on sheet geometry, snapping drags

**`drawing_snap` of a drag** (`edit_drawing_annotation` with `move`) of
an annotation of what is drawn on the sheet snaps as a view's
annotation's does ([`drawing_snap`](#drawing_snap)), on the sheet at 1:1,
the box beyond which a dimension is placed that of the drawn items it
picks (a rectangle's side with the whole rectangle):

- a linear, angle, radius or diameter dimension to the spacing of the
  dimension of its family placed by hand last in the drawing, a view's
  or one of what is drawn (the higher id), and to multiples of it:
  `{"move", "snapped": true, "spacing", "multiple", "from"}`; while Snap
  to Grid is on, to the sheet's grid instead (`"grid": step`); with its
  `preview` (`group` and `box`) where it goes;

- a note's leader to multiples of 45 degrees (`"angle"`), its text on
  the grid's line across it while Snap to Grid is on;

- a balloon's circle to the sheet's grid while it is on, with its
  `preview`;

- `"free": true`: as dragged.

A new dimension's placing click (`drawing_snap` of an
`add_drawing_annotation` without a view) snaps to the same spacing when
Snap to Grid is off and the click is not free.

## Snap to Grid for views and arrows

[`drawing_snap`](#drawing_snap) answers two more commands, so that the
application shows where a click or a drag lands before it runs the
command:

- **A new view's placing click**: an `add_drawing_view` with its `at`
  (Base View, Flat Pattern View, a projected, an auxiliary, a section or
  a detail view). The view is worked out exactly as the command works it
  out (the same function, `define_added_view`, which the
  `drawing_view_preview` query shares), with `on_grid` unless `free`,
  and nothing is stored. Answer: `place` (the view's place: on the
  sheet's grid while the drawing's Snap to Grid is on, an aligned view's
  along its parent only, in line with it), `box` (`[[x0, y0], [x1, y1]]`,
  its box on the sheet as the drawing's `box` then has it), `at` (the
  box's middle), `snapped` (whether the grid took part; false while Snap
  to Grid is off, with `free` and for a revolved cross-section, which
  stays on its line) and, when snapped, `grid` (the step, mm). The
  command with the same fields and `"on_grid": true` stores the view at
  that `place` with that `box`. The view is projected as the command
  projects it; the projection is kept in the drawing's projection cache,
  so the click's command reuses it. A command without `at` is refused
  (*drawing_snap snaps a placing click: the command has no `at`*), and so
  is anything the command itself refuses.

- **A viewing arrow's drag**: an `edit_drawing_view` with its
  `arrow_move` (`{"end", "by"}`: a section's arrow, or an auxiliary
  view's viewing arrow, moved along its leg). While Snap to Grid is on
  and it is not `free`, `by` becomes the nearest whole number of grid
  steps (a drag of less than half a step moves it by 0). Answer:
  `{"arrow_move": {"end", "by"}, "snapped", "grid"}`; while Snap to Grid
  is off or `free`, `by` as given and `"snapped": false`. A view the
  drawing does not have is refused (*… has no view N*), as is a `by` that
  is not a number. `move` takes precedence when both are given.

## Centered dimension text on the grid

`drawing_snap` of a placing click answers `at` as the line's middle and
`text_at` the same place; of a drag, the `move` that takes the line and the
text there, `line_offset`, `text_offset` (null) and the `preview`. The
application then runs the command with `on_grid`. With `together` (several
items dragged by one snap) the drag snaps as with the setting off, and each
linear dimension's own `on_grid` puts it on the grid.

## Near and far sides of two rounds

A linear dimension measures between two circles, arcs or round faces to the
near or the far side of each, chosen apart: from the top of one arc to the
top of another, a wall between concentric circles, the overall height of
two holes. A pick of a round picked whole keeps its side in `tangent`:

- **The contact points are not stored.** They follow from both rounds and
  the dimension's direction together, in the preview (`drawing_snap`'s
  `ends`), the placed dimension, after an edit of `along` or `reference`,
  after `picks` re-attached and when the part or the view changes. The
  value is their distance along the direction, and the extension lines
  start at them.
