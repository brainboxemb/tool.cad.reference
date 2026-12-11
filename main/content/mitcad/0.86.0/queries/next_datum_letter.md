{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "next_datum_letter",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/next_datum_letter.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/next_datum_letter.json)

Annotations on drawing views

## Native reference text

## Annotations on drawing views

Dimensions, centre marks and centrelines, leader notes, datum labels,
feature control frames and surface finish symbols on a drawing's views,
and text notes on its sheets (mitcad#707 phase 2;
`core/model/src/drawing/annotate_def.rs`, `core/model-drawing/src/annotate.rs`,
`api/drawing_annotations.rs`). One
engine with the annotations of the model (*Annotations*, mitcad#702): a
dimension's value is written by the same code, with its prefix (Ø, R),
decimals, own text (`format`: `decimals`, `prefix`, `before`, `after`,
`replace`), tolerance (`tolerance`: `symmetric`, `deviations`, `limits`
or an ISO 286 `fit` code) and the same checks; a datum label's letter and
a frame's `frame` are those of *Datums and feature control frames*.

**Picks are model topology seen through the view.** A pick is
`{"body", "occurrence", "edge" | "face", "point"}`: a body the view shows,
where an occurrence places it (a path from the drawing's component;
none for its own placement), and one of its edges or round faces by its
topological name, or a point of an edge (`"start"`, `"end"`, `"center"`:
a circle's centre, a straight edge's middle; a round face's `"center"`:
its axis). Commands take a pick, or a sheet point (`[x, y]`, mm) where
the view's nearest pick is found: the bodies' named edges
(`Kernel::edge_geometries`) and round faces (`Kernel::face_geometries`,
cylinders, their ends the body's circles on their axis), projected as
the view sees them (a circle end on as a circle, from the side as its
diameter; a round face from the side as its axis between its ends); an
edge's end or a circle's centre within 2 mm of paper first, else an edge
or face within 3 mm, of what the type wants (an ordinate a point, a
circle's rim or a round face giving its centre; an angle a straight
edge; a radius, a diameter and a centre mark a circle or a round face).
A view sees what it shows (mitcad#717): an edge's part nearest the click
must lie inside a detail's circle and outside a break's band (a long edge
across a band or into a detail is picked where it shows); a section sees
what lies behind its plane (an edge in front of it is no pick, one across
it is cut there) and picks a planar face where its plane cuts it (the
cut face's edge in the face's plane, found again on every draw among the
projection's cut faces). The cut edges in the face's plane, joined end to
end, are that face's cut line in pieces (mitcad#1361: a face cut beside a
hole is cut in two); a click picks the piece under it, `{"body", "face",
"on_cut": [u, v]}`, its middle in the face's own coordinates (as
`on_face`'s below), found again on every draw as the piece that point
lies on (one it lies on no piece of makes the annotation broken: `the
point picked on the cut of the face … lies on no piece of it`), and its
ends (`"point": "start"` or `"end"`, the piece's ends along the line,
picked as corners where no edge's end is seen) and middle (`"center"`).
A face picked without `on_cut` (older files) is its whole cut line, from
its first piece's start to its last piece's end across the gaps; no
`point` but `center` goes with it. Picks as near as one
another (within 0.25 mm of paper) are told apart by the view: the one
the projection draws as a visible line first, then the one nearest the
eye. An arc is where it is (seen end on its range of angles, from the
side its reach), and a whole circle has no start or end to pick. A round
face reaches between the circles of its own edges (not those of another
face on its axis); one bounded by curves that are no circles reaches
between the points of all its edges, and a section cuts it along its
axis in cut lines of its own (mitcad#4047, *A cross hole's cut lines and
round face on drawings* in `commands.md`). Whenever the
sheet is drawn each pick is found again by its name
(`Kernel::edge_geometry`, `Kernel::face_geometry`), so the annotation
follows the model; one that is gone (its body no longer shown by the
view, its edge or face not in the body, a face that is not round) makes
the annotation **broken**: it is not drawn or exported, the `drawing`
query says why and gives it a small box beside its view, and the sheet's
warnings say `annotation 2 on view 3: the face F4:side(c1) of Body1 is
gone`.

| Command | Fields | Result |
|---|---|---|
| `add_drawing_annotation` | `drawing`, `view`, `type` (below), `picks` (picks or sheet points), `along`, `at` (a sheet point: a dimension's line and text there, a leader's text, a symbol), `format`, `tolerance`, `text`, `letter`, `frame`, `finish`, `weld` (a weld symbol's, mitcad#2350), `series`, `terminator` (a datum label's, mitcad#1296); a text note: `"type": "text"`, `sheet` (0), `at`, `text`, `height` (3.5 mm) | `annotation` (its id), `annotations` (all of a series); undo step `Add dimension 3 to Drawing1`, `Add note 4 to Drawing1`, `Add 2 dimensions to Drawing1` |
| `edit_drawing_annotation` | `drawing`, `annotation`, and what changes: `move` (`[dx, dy]`, a drag on the sheet), `slide` (`[dx, dy]`, a drag of a datum label's triangle, a frame's arrow, or a note's or a balloon's arrowhead: its tip slides along its pick, below; mitcad#1295, mitcad#3186), `at`, `picks` (drawn afresh), `along`, `format` (the fields that change; `null` back to the default), `tolerance` (`null`: none), `text`, `letter`, `frame`, `finish`, `weld`, `line_offset`, `text_offset` (`null`: the default), `arrows` (`inside`, `outside`; `null`: Auto, mitcad#4120); a text note's `text`, `at`, `move`, `height` | undo step `Move dimension 3 of Drawing1` (a move alone) or `Edit dimension 3 of Drawing1` |
| `delete_drawing_annotation` | `drawing`, `annotation` or `annotations` | `deleted`; undo step `Delete annotation 3 of Drawing1` |

| `type` | Picks | Shows |
|---|---|---|
| `linear` | two | the distance of the picks along the view's x (`"along": "horizontal"`), its y (`"vertical"`; from the picks when left out: the axis they lie further apart along) or `"aligned"` (square to a straight edge picked, else along the line between them); a straight edge stands for its middle, its extension line starts at its end nearer the dimension line |
| `angle` | two straight edges or centre lines (mitcad#1693, below) | the angle between them as seen, an arc about their corner (refused for parallel ones) with an arrow at each end, each along the chord from its tip to the arc's point an arrow length back so that its base's middle lies on the arc; the value outside the arc's middle, across its bisector, its near edge 1 mm clear of the arc whatever the text's height (mitcad#1433) |
| `radius`, `diameter` | a circle or a round face, or a centre pattern's circle (mitcad#1693, below) | its true radius or diameter: end on, a line from the centre (across for a diameter) to the rim, run on to the text on a shoulder; from the side, a linear dimension across it |
| `ordinate` | an origin and a point | the point's coordinate from the origin along the view's x or y (`along`), on a leader to the origin's level |
| `center_mark` | a circle seen end on, or a round face from the side | crossed centre lines beyond the rim, or the face's centreline |
| `centerline` | a round face, two circles or points, or two parallel edges | the axis; the line through the centres; the line halfway between the edges, over both |
| `note` | one | `text` (lines split at `\n`) on a shoulder, a leader to the pick's point nearest where it was clicked |
| `datum` | one | the letter (`letter`; the first one neither the drawing's datum labels nor the model's have) in a square on a leader ending in a filled triangle (ISO 5459, mitcad#1294; a filled dot on a face picked face on, `terminator`, mitcad#1296): the triangle's base along the pick at the tip (an edge's direction, a circle's tangent, a round face's outline; square to the leader on a point), on the square's side of it; the leader from the triangle's apex to the middle of the square's side that faces it (bottom, top, left or right), never through the square or its letter |
| `frame` | one | `frame`'s cells (the characteristic's symbol drawn as lines, the zone, the datums) on a leader from the end of the frame its arrow lies beyond, else from the middle of its lower or upper side, never through the frame (mitcad#1294) |
| `finish` | one | ISO 1302's symbol on the surface: `finish` `{"process": "any" \| "removal" \| "no_removal", "text": "Ra 1.6"}` |
| `hole_callout` | a hole's circle seen end on, or its round face from the side (mitcad#2054, below) | the lines the model's hole callout writes for that hole (count, `Ø` or thread, `THRU` or `↧` depth, counterbore or countersink), on a shoulder with a leader to the pick, worked out whenever the sheet is drawn; `format`'s `before`, `after` and `replace` |
| `weld` | one: an edge, a corner or a joint's edge (mitcad#2350) | a weld symbol by ISO 2553 or AWS A2.4 as the drawing's standard says: its arrow side's and other side's welds with their sizes, all around, field weld and tail (`weld`; *Weld symbols on drawing views*) |
| `edge_break` | one: an edge or a corner (mitcad#3793) | an edge break symbol by ISO 13715: a passing, an undercut or either, with one limit or the upper over the lower (`edge_break`; *Edge break symbols on drawing views*) |

Places are kept in millimetres of paper, relative to the picks, so an
annotation keeps its look at any scale and moves with its view and the
model: `line_offset` (a linear dimension's line across from the middle
of its picks, an ordinate's level from its origin, an angle's arc
radius; when left out, a linear dimension's line goes 10 mm beyond the
view's box on the side of its picks), `text_offset` (along and across a
dimension line; a leader's text, a datum's square, a frame, a symbol from
the arrow's point: 10, 8 by default, a datum's square's lower middle 0,
12; a circle's text from its centre), `at` (where a leader's pick was
clicked, in view millimetres), `tip_along` (mitcad#1295: where a datum
label's triangle or a frame's arrow sits along its pick, the fraction of
the way from the pick's start by its own direction, 0 to 1: an edge from
its start to its end, an arc from its first end to its second, a round
face along its axis, a circle seen from the side across from its low
end; set when the label is added or its picks change, so the tip keeps
its place on the edge when the model or the view changes; left out on a
point, a whole circle seen end on, and labels of older files, whose tip
is the pick's point nearest `at`). `slide` moves the tip to the pick's
point nearest where the drag takes it, clamped to the pick's ends (`at`
and `tip_along` then that point's), the square or the frame keeping its
`text_offset`, so it follows; a datum label on a straight edge runs on
along the edge's line past its ends instead (mitcad#1296, below), and
one on a face over the face's plane. One undo step, `Move datum A of
Drawing1` (a datum label moved is named by its letter; mitcad#1294);
refused for the other annotations except a note and a balloon, whose
text or circle stays (commands.md, *Moving a note's or a balloon's arrow*,
mitcad#3186; tests:
`core/model-drawing/src/annotate.rs`, a quarter along an edge made twice
as long, the slide and its clamp, a frame's arrow, arcs, round faces;
`drawing_annotation_tests.rs`, the slide, its undo and a longer edge in
the model).

**Datum labels on an extension line and on a face** (mitcad#1296, ISO
5459):
- A datum label on a straight edge may have its tip on the edge's line
  beyond its ends (`tip_along` below 0 or above 1, reached by `slide`):
  it then draws its own thin extension line from 1 mm off the edge's
  nearer end to 2 mm past the tip, as an `edge_extension` draws one. It
  stays an annotation of the edge, its pick unchanged, and keeps its
  fraction when the edge's length changes.
- A Datum Label click inside a planar face's outline, where the view
  sees the face face on and no edge, point or round face is within reach
  (the `drawing_pick` query's `type` `datum`, or its `want` `datum`;
  `seen` `face`), picks the face with the point: `{"body", "face",
  "on_face": [u, v]}`, the point in the face's own coordinates
  (millimetres from its plane's origin along axes chosen from the
  plane's normal, in its body's coordinates), so it keeps its place on
  the face when the model or the view changes. The face nearest the eye
  wins. The tip is that point; `slide` moves it over the face's plane.
  `on_face` is refused with an edge or a point.
- `terminator`: `"triangle"` or `"dot"` (a filled dot, 1 mm radius,
  the leader from its middle), given on `add_drawing_annotation` and
  `edit_drawing_annotation` (`null`: back to the default); left out, a
  dot on a face picked face on and a triangle on anything else. Only a
  datum label has one.
- `arrows` (mitcad#4120): a linear's, a diameter's or an angle's arrows
  `"inside"` or `"outside"`, set by `edit_drawing_annotation` (`null`:
  Auto, outside where the line or a circle's diameter is too short for
  two arrows); see *Dimension arrows inside or outside* in commands.md.

Tests: `core/model-drawing/src/annotate.rs` (a datum a quarter past its
edge's end with its extension line, on an edge twice as long and before
the start; a dot on a face, the terminator chosen, the face's axes),
`drawing_annotation_tests.rs` (`datums_on_an_edges_extension_and_on_a_face_keep_their_place`:
both kinds, the model twice as large, a dot slid, the terminator
switched and refused for a note), `tools/ui-drawing-dimension-spacing-test.sh`.

`series`:
`"baseline"` makes a linear dimension from the first pick to each other
one, their lines 7 mm apart; `"chain"` from each to the next, in a row.
An angle's arc keeps a radius of 2 mm at least, whether dragged, placed
or given as `line_offset`. The commands move a leader's text exactly as
told; the application's drag of a note's text, a datum's square or a
frame first asks `drawing_snap`, which snaps the leader to multiples of
45 degrees (*Dimension spacing*, *Leader angles*; mitcad#1294).

**Pictorial views** (an isometric view, a projected view from a
corner, any view that does not look along an axis of its component, and
their details; mitcad#717): lengths along the view's x or y, ordinates
and angles would be foreshortened, so a horizontal or vertical linear
dimension, an ordinate and an angle are refused there (and drawn broken
when a file has one); a linear dimension is aligned there unless told
otherwise and measures the true distance of its picks' points in 3D (a
straight edge's middle, a circle's centre); radii and diameters are true
anyway. A base view along a given direction (not a standard one) that
looks square at a planar face of a body it shows, and its details, are
orthographic for the annotations whose picks all lie on such bodies
(mitcad#718, mitcad#722); the isometric presets and the corner views stay
pictorial whatever face they look square at. An aligned dimension on any
view along no axis keeps measuring its picks' true distance in 3D (in
the face's plane the same as the projected one), so a file's aligned
dimensions keep their values.

**Datum letters** are one set for the model and its drawings: a datum
label of a drawing takes the first letter that neither the model's nor
any drawing's datum labels have and no frame refers to (the model's
`next_datum_letter`, which counts the drawings' too), and a letter in use
anywhere is refused (`datum A exists: DatumA`, `datum B exists: a datum
label of Drawing1`), in the model as on a drawing. An edit that keeps an
annotation's letter is no new claim (a file where two drawings share a
letter edits as before). A copy of a component (Paste New, Insert
Component as a copy) gives its drawings' datum labels the next free
letters where theirs are in use in the design, and their frames refer
to the new letters (mitcad#718). A datum's new letter reaches every frame
that refers to its old one, in the same undo step (mitcad#745): a model
datum's (`edit_annotation` with `letter`) the model's frames and every
drawing's, a drawing datum's (`edit_drawing_annotation` with `letter`)
its own drawing's frames, the other drawings' and the model's. A frame,
of the model or of a drawing, warns of a datum no label has only when
neither the model nor any drawing has that label.

**Views.** `add_drawing_view` and `edit_drawing_view` take
`center_marks` (on when a view is added: a centre mark on each circle
the view sees end on that turns half way round at least, a half hole's
too, concentric ones once, and a centreline on each round face it sees
from the side whose ends do, the spans of round faces on one line
joined into one centreline where they overlap, touch or lie so close
that their run-ons would meet, each drawn as `chain` lines piece by
piece, long dashes of one length no longer than the pen's and a dot
between each two, starting and ending on a long dash, mitcad#3526; inside a detail's circle, outside breaks
and behind a section's plane only; a view without hidden lines marks only
the circles and round faces it draws, not the holes the part hides, such
as a cross hole seen from the side through a bar, mitcad#1286) and
`retrieved_dimensions` (off: the
dimensions of the sketches that shape the bodies the view shows (those
of the features that made or name them, and of their components'
features that neither make nor name a body), seen square on, where the
view shows them (behind a section's plane, in a detail's circle, beside
breaks), written by #702's engine; the root's drawings; not on pictorial
views). A component's sketch dimensions are drawn where its occurrences
put them: once for each placement of its bodies the view shows, through
that occurrence's transform (mitcad#744; a sketch of the drawing's own
component that made a body of another component where it is), and the
square-on test and the section, detail and break filters take them
there; the sheet's `sketch_dimensions` place them the same way. A sketch
dimension a view retrieves is not drawn again by the sheet's
`sketch_dimensions`. A view's deletion takes its annotations along.

The `drawing` query's sheet asked for has `annotations`: each view
annotation in its file form with `view`, `broken`, `label` (its words on
one line: `40 ±0.1`, `Ø10 H7`, a note's lines joined by ` / `, a datum's
letter, a frame's cells joined by ` | `), `value` (a dimension's, mm or
radians), `measured` (a dimension's value as the sheet writes it without
its own texts: its prefix, value and tolerance, `40 ±0.1`, what a
`format.replace` stands in place of; mitcad#1292), `warning` (a fit code out of range, a datum referred to that no
label has), `box` (on the sheet), or `error`; then the text notes
(`"type": "text"`, `text`, `at`, `box`). Views list `center_marks`,
`retrieved_dimensions` and their annotations' ids. Groups: `dimension`
(`id` `A3`), `center-mark`, `note`, `datum`, `feature-control-frame`,
`surface-finish`, `retrieved-dimension`. The export draws them and counts
the dimensions in its `dimensions`.

The `drawing_pick` query (`drawing`, `sheet` (0), `view` (the smallest
drawn view there when left out), `at`, `type` or `want`: `any`, `point`,
`line`, `circle`, and since mitcad#1693 `dimension` (neither given: as
`any`, and a centre pattern's circle), `round` (`radius`, `diameter`: a
circle, a round face or a centre pattern's circle) and `straight`
(`angle`: a straight edge or a centre line the view draws)) gives the pick a click there makes: `view`, `pick`,
`seen` (`point`, `line`, `circle`, `axis`), `at` (its point on the
sheet) and `items` to show it (`{"point"}`, `{"line"}`, `{"circle":
{"center", "radius"}}`, `{"arc": {"center", "radius", "start", "end"}}`,
sheet mm), or `"pick": null`. The `drawing` query also gives
`datum_letters`: the letters of the model's and every drawing's datum
labels, what a frame can refer to.

Files: a view's `annotations` (`id`, `type`, `picks`, `along`,
`line_offset`, `text_offset`, `at`, `format`, `tolerance`, `text`,
`letter`, `frame`, `finish`), `center_marks`, `retrieved_dimensions`; a
sheet's `notes` (`id`, `text`, `at`, `height`); left out when empty or
off. Ids are unique among a drawing's annotations and notes; a drawing's
datum letters too. A component's copy maps its drawings' picks (bodies,
occurrences, the features in edge and face names).

Classes: the commands and `drawing_pick` are the model's. Tests:
the tests in `core/model-drawing/src/annotate.rs` (measures, layouts, checks, symbols),
`core/model-tests/drawing-views/src/drawing_annotation_tests.rs` (dimensions by names and by clicks with
tolerances and fit codes, the model changed under them, drags, broken
ones, a diameter end on and from the side, centre marks automatic and on
request, an ordinate, notes, datum labels, frames, finish symbols, text
notes, a baseline, the file, the export, refusals), `tests/drawing_tools.cpp`,
`tools/ui-drawings-test.sh`, `tools/ui-windows-drawings-test.ps1`, and
`core/model-tests/drawing-views/src/pick_tests.rs` (mitcad#717: a section's picks behind its plane and
of the faces it cuts, picks across breaks and into details, edges on one
another told apart by the eye, arcs and whole circles, a pictorial view's
refusals and aligned dimension in 3D, an angle's radius kept, a round
face's own ends and a half hole's centre mark, datum letters shared with
the model, a component's copied drawing's picks, retrieved dimensions of
the view's own bodies once), and `core/model-tests/drawing-views/src/model_follow_tests.rs` (a new
sheet without the last one's text notes, mitcad#742; views, dimensions
and balloons following an occurrence moved to another parent, and a
component's drawing refusing a move out of it, mitcad#743; retrieved
dimensions of a translated component and of one placed twice,
mitcad#744; datum letters changed in the model and on a drawing reaching
every frame, mitcad#745).
