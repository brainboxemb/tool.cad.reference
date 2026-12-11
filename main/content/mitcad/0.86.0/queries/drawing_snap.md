{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "drawing_snap",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/drawing_snap.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/drawing_snap.json)

Dimension spacing

## Native reference text

Dimension spacing

| Query | Fields | Result |
|---|---|---|
| `drawing_snap` | `command`: an `add_drawing_annotation` with its `at`, or an `edit_drawing_annotation` with its `move`; `free` (false): placed as given, only the result's description | `at` (a new one) or `move` (a drag): the snapped place, or the one given; `snapped`; `line_offset` and `text_offset` that place gives; `family` and `beyond` (its distance as its family measures it, when it has one); when snapped `spacing`, `multiple` and `from` (the dimension the spacing came from). A note's, a datum label's or a frame's drag (*Leader angles*, below): `move`, `snapped`, `text_offset`, and when snapped `angle`. What else is no dimension (a table, a line drawn outside the model; a note's placing click) gets the place given and `"snapped": false`. Another command is refused |

## Drawing center line ends, section letters and Drawing settings

**A dimension's drag preview.** `drawing_snap` of a dimension's `move`
answers `preview: {"group", "box"}`, the dimension laid out where it goes
(snapped, or free with `free`), as it did for a hole callout (mitcad#2253).

## An ordinate's placing preview

`drawing_snap`'s answer to an ordinate's placing click
(`add_drawing_annotation` with `"type": "ordinate"` and `at`) gives, beside
its `type`, `along`, `label` and `value`, the ordinate it makes as a linear
dimension's answer does: `ends`, its origin and the point it dimensions
(sheet mm), and `direction`, the axis it measures along (a unit vector on
the sheet: the view's x for `horizontal`, its y for `vertical`, as turned
with its view). The axis is always its `along` (Horizontal when left out),
never where the click lies: the click only places its value, at the level
its `line_offset` gives. So the application previews the ordinate as it
will be drawn: its line from the point across the axis to the click's
level.

## A side-on radius's or diameter's value dragged along its line

A radius or a diameter of a circle seen edge on or a round face seen from
the side is drawn as a linear dimension across it. Its drag
(`edit_drawing_annotation`'s `move`, and the `drawing_snap` query's
answer for it) now moves it as a linear dimension's drag does: the
drag's part across the line moves the line (`line_offset`), its part along
the line moves the value along it (`text_offset`'s along part), also past
either extension line, the line run on to it, under ISO and ASME. Before,
only the line moved and the value stayed between the extension lines.

## Annotations on drawing views

`series`:
`"baseline"` makes a linear dimension from the first pick to each other
one, their lines 7 mm apart; `"chain"` from each to the next, in a row.
An angle's arc keeps a radius of 2 mm at least, whether dragged, placed
or given as `line_offset`. The commands move a leader's text exactly as
told; the application's drag of a note's text, a datum's square or a
frame first asks `drawing_snap`, which snaps the leader to multiples of
45 degrees (*Dimension spacing*, *Leader angles*; mitcad#1294).

## Dimension spacing

A dimension placed on a drawing's view, or dragged, snaps to the
spacing of the dimension placed before it in the drawing and to
multiples of it (mitcad#1173), so that dimensions stacked beside a
view lie evenly apart; no grid and no setting. The `drawing_snap` query
works it out; the commands still place exactly where they are told, so
the application asks it with the command its click or drag would run
and runs that command with the answer's place.

**Leader angles** (mitcad#1294). A drag of a note's text, a datum
label's square or a feature control frame (`edit_drawing_annotation`
with `move`) snaps in `drawing_snap` so that its leader runs at a
multiple of 45 degrees (0, 45, 90, … 315, counter-clockwise from the
sheet's x) when it would run within 4 degrees of one, its length kept:
a note's leader from its arrow to its shoulder, a frame's from its
arrow to the side of the frame it leaves, a datum's from its triangle's
apex to the side of its square it meets (*Annotations on drawing
views*). `free`: as dragged. The answer's `angle` is the snapped one.
A hole callout's drag also returns `preview` when the callout can be
drawn. Its `group` has the same items as in the drawing's `groups` and
its `box` gives the bounds in sheet millimetres. The group is laid out
after applying the answer's `move`, with or without a snap (mitcad#2253).
The logic is `core/model-drawing/src/annotate.rs` (`leader_line`,
`snap_leader`, `datum_label`); tests there (a datum on a horizontal edge
with its square below left, above, left and right; a frame left, right,
above and below its arrow; drags near 45, 90 and 180 degrees and ten
degrees off) and in `spacing_tests.rs`.

## Dimensions chosen by their picks

`drawing_snap` (*Dimension spacing*) takes such a command too and its
answer says what the placing click makes, for the application's
preview: `type`, `along`, and a linear one's `ends` (its picks' points on
the sheet) and `direction` (what it measures along, a unit vector on the
sheet).

Tests: `core/model-tests/drawing-views/src/chosen_dimension_tests.rs` (on
a plate's top: a hole's diameter, a slot side's radius, an edge's
length placed above, beside, between and beyond, an angle, parallel
edges' distance, a hole to an edge aligned, the slot's centre to a hole
by the placing click, the same pick twice, picks on one point, the
`drawing_snap` answer, the slot's centre arc, snapping points),
`core/model-tests/drawing-views/src/pick_tests.rs` (a snap onto a hole's
axis seen from the side and onto a centre mark's line, mitcad#1362),
`core/model-drawing/src/annotate.rs` (`placed_along`, the slot's centre
arc), `app/tests/drawing_tools.cpp`, `app.ui-windows-drawing-dimension-picks`
(`tools/ui-windows-drawing-dimension-picks-test.ps1`). A section's cut
edge (mitcad#1361): `chosen_dimension_tests.rs`
(`a_sections_cut_edge_alone_is_the_length_of_the_piece_under_the_click`:
a stepped part with a hole, the piece beside the hole 30 and not the
line across it, its corners, `alone`, the face picked whole and a point
in the hole refused), `tools/ui-drawing-section-dimension-test.sh` and
`app.ui-windows-drawing-section-dimension`
(`tools/ui-windows-drawing-section-dimension-test.ps1`: the cut edge
beside the hole picked alone reads 30, a corner waits for a second
pick).

## A drawn line's own edge, the hovered body and the preview's value

**The preview's value.** `drawing_snap`'s answer to a placing click
(`add_drawing_annotation` with `at`) also gives `label`, what the
annotation writes there as the sheet writes it (a dimension's value with
its prefix, decimals and tolerance, its own words before and after), and
a dimension's `value` (mm or radians); neither when it would be broken.

## ASME values past a line's end dragged from where they are

Under ASME a linear (or aligned) dimension's value that does not fit
between the feet of its line is drawn beyond the line's end, past an arrow
(above). A drag of such a dimension without a `text_offset`
(`edit_drawing_annotation`'s `move`, and the `drawing_snap` query's
answer for it) starts from where the value is drawn, as far beyond the end
as the value's width in its own letters (`height`, else the drawing's)
takes it: a drag of nothing leaves the value where it is, and the value
follows the pointer from there (its `text_offset` gets the along part
that keeps it in place, plus the drag's along part). A value that fits,
a short upright line's elbow and every ISO dimension start their drag as
before. `annotate::moved` takes the dimension's words for this (`None`:
from the line's middle, as before); the api passes them for linear
dimensions.

## A drawing's own hole callouts

A drawing annotation of the type `hole_callout` (`add_drawing_annotation`
on a view, as the other leaders) writes a hole's size information on a
leader note, picked on the view instead of a hole table:

- **Its arrow** (mitcad#2212): on a circle seen end on its text is kept
  from the hole's centre, as a diameter dimension's is (`text_offset`:
  the shoulder from the centre, paper mm; stored with
  `"text_from_center": true`), and the arrow lands where the line from the
  shoulder to the centre crosses the circle, so the leader always points
  at the centre: placed left of the hole the arrow is on its left, and a
  drag of the text (`shift`) takes the arrow round the hole; the 45°
  snap of a leader's drag (`drawing_snap`) turns it about the centre.
  Without `at` its text goes up and right of the circle's right side. On
  a round face seen from the side the arrow stays at the pick's point
  nearest where it was clicked, its text kept from it. A callout written
  before keeps its text where it was drawn: its `text_offset` (from where
  its arrow was) is read so when it is drawn, its arrow then pointing at
  the centre, and stored from the centre at its next move;
  `edit_drawing_annotation`'s `text_offset` is from the centre.
