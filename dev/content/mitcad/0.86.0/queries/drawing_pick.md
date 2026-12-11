{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "drawing_pick",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/drawing_pick.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/drawing_pick.json)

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


## Hidden views and annotations, and the sheets' contents

**What a hidden view takes with it.** A hidden view is still worked out
with its sheet (the views from it follow its scale, place and turn), but
nothing of it is drawn: its lines, label, centre marks, retrieved
dimensions and the model's annotations it would bring in (left to the
other views), its annotations (whatever their own `hidden`), the lines,
arcs and texts drawn in it, and what the views from it draw on it (a
section's line, a detail's circle). Its projected, section and detail
views stay drawn, as they show their own projections; a section's line
and a detail's circle are drawn while both the view and its parent are
shown, so a hidden section or detail takes its mark off its parent too.
A laid out section without a parent is marked on the first view drawn
that sees its plane edge on. The `drawing` query lists a hidden view
(`hidden: true`) without a `box`, `group` or `label_box`, so that the
application neither draws nor picks it; `drawing_pick` without a `view`
does not find one. An annotation not drawn is listed among the sheet's
`annotations` with `shown: false` (`hidden`: its own flag), `broken`
false and no `box` or `label`, and is not laid out (no warning about
it); a drawn one has `shown: true`, `hidden: false`. The export
(`export_drawing`, `mitcad-cli export-drawing`) and File › Print draw the
sheet as the query does, so they leave hidden items out; reopened, the
design draws them hidden as it was saved. The title block's bodies,
material and mass still count a hidden view's bodies: the view is part
of the drawing.

## The choices of a press held still on a view

GitHub mitcad/Mitcad#1099: where projected edges and corners of several
bodies lie on or close to one another, a click takes the top-ranked one;
the application's pick list (app/COMMANDS.md "The Dimension tool's pick
list") lets the user take another. `drawing_pick` with `"choices": true`
answers as without it, and adds `choices`: every distinct reference
within the click's reach there that the `type` or `want` takes, each as
the answer gives the click's pick (`view`, `pick`, `seen`, `at`, `items`;
`alone` and `next` when neither `type` nor `want` is given; `outline`
when asked; `center_line`, `pattern_circle` as the click's would), with
`name`, the body's name as the view shows it (its occurrence's where it
has one). The click's own pick is the first; `"pick": null` has none.

## Drawing picks on edges and faces stored as splines

A drawing reads the edges and faces of the bodies its views show
(`DrawingAnnotationsOps::geometry_kept`, the body geometry `drawing_pick`,
the Dimension tool and `add_drawing_annotation` pick from) as the `edges`
and `faces` queries do ([Faces and edges with
geometry](#faces-and-edges-with-geometry), mitcad#1863): an edge stored as
a B-spline or Bezier curve within 1e-6 mm of a line or a circle is that
line or circle, and a face stored as a B-spline, Bezier, revolution or
extrusion surface within 1e-6 mm of a plane or a cylinder is that one
(`face_lists::recognise_listed_edges` and `recognise_listed_faces`, which
ask `Kernel::recognised_edge_geometries` and
`Kernel::recognised_face_geometries` about the stored ones only). A body
folded by `sheet_fold` or a sheet feature stores its flanges' planes, its
bends' cylinders and its holes' rims as splines, and so does the developed
blank of a Flat Pattern view; before, a hole's rim was picked as the chord
between its ends (`drawing_pick` with `want` `circle` or `round` found
nothing) and no diameter, radius or angle could be placed on such a body
(GitHub mitcad/Mitcad#1115). Now, in the folded views and in a Flat
Pattern view:

- a hole's rim seen end on, or its wall, gives its diameter, a rounded
  slot's end and a bend's arc seen end on their true radius, and a hole's
  wall seen from the side its diameter, to the Diameter and Radius types
  and to the Dimension tool's Auto;

- two straight flange edges give the angle between them as the view sees
  it, to the Angle type and to Auto;

- linear dimensions are picked as before, now on the edges' true lines.

## Lines and arcs that follow their snaps, and Hatch

**References.** `add_drawing_annotation` of a `line` or an `arc` with a
`view` takes `refs`: one per point of `points` (a line's two ends; an
arc's centre, start and end), each the `pick` a `drawing_pick` with
`"want": "snap"` answered for that click (an edge's end, a straight
edge's middle, a circle's or an arc's centre: a pick with `point`, or an
extreme point) or `null` where the click snapped to nothing or onto a
centre line's foot (a pick alone does not find that again). Each given
pick is checked on the view: refused when it is a whole edge or face
("its second end refers to a point of the model: …"), when the view does
not show it, or when the point is not where it lies (an arc's end: not
in its direction from the centre). The points are kept as before: where
the item was drawn.

## Drawing picks take only what the view draws

GitHub mitcad/Mitcad#1098: a dimension from a board's edge to a small
through hole's centre could take a point next to the centre that the view
does not draw: with a first pick (`from`), the hole circle's extreme point
on the line from it lies within 2 mm of paper of a click by the centre,
and as it lies on the drawn circle it was ranked before the centre; or the
point where the hole's seam, seen end on, meets the rim. `drawing_pick`
(and `add_drawing_annotation`'s picks given as sheet points, which use the
same picker) now take only what the view draws, for every `type` and
`want` but `snap`:

- **Left out of a click**: a seam (an edge between a face and itself) and
  its ends, unless the seam lies on a visible line of the view where the
  click is nearest it (a revolved body's outer outline, mitcad#1909); an
  edge the view sees end on (a point) and its ends (a corner there is
  still the drawn edges' ends that meet there); a whole circle's rim
  point (an extreme point of a whole circle or round face seen end on, a
  hole's; an arc's, a silhouette's and a round face's seen from the side
  stay, as they stand for a drawn line, such as the top of a bend's
  outline); a centre (`"point": "center"`) unless a centre
  mark or a centre line the view draws (its automatic ones, its centre
  mark, centre pattern and centreline annotations) passes within 0.05 mm
  of paper of it. A circle within reach is taken instead, and a
  dimension to it measures to its centre; `want: point` still takes a
  circle's centre through its circle. Where no centre lies within the
  click's reach, the centres stay for a click on a centre mark's line
  (mitcad#1338).

- **`choices`** (a press held still, "The choices of a press held still on
  a view") lists them all: also the circles' and round faces' rim points
  along the view's x and y without `from`. With `choices` the answer has
  `choices` also when the click itself takes nothing (`"pick": null`) but
  something undrawn lies within reach; with nothing there, neither.

- **Words**: each answer (the click's and each choice) has `seam: true`
  for a seam or a point of one, `rim: true` for a whole circle's rim point, and
  `feature`, the name of the feature that made the round face (a cylinder
  or a torus) the pick is of or bounds (`Hole1` for a hole's circle,
  centre, rim point or seam), so that the application can name a centre
  and a point beside it differently.

- **Unchanged**: picks already stored (an annotation's `pick` objects)
  resolve as before, drawn or not; `snap` takes any point.

## Drawing picks: hidden and tangent lines only where the view draws them

Follow-up of [Drawing picks take only what the view
draws](#drawing-picks-take-only-what-the-view-draws-mitcad3175) (GitHub
mitcad/Mitcad#1098). Before, an edge on a hidden line or on a tangent
line (an edge between faces that meet tangentially) was only ranked after
the visible ones: where nothing visible lay within reach, a click took it
even when the view did not draw it. `drawing_pick` (and
`add_drawing_annotation`'s picks given as sheet points), for every `type`
and `want` but `snap`, now also leave out of a plain click:

- an edge, its end (`start`, `end`) or its extreme point that lies where
  the click is nearest it on a hidden line of a view whose style has no
  `hidden_lines` (or that draws none, an isometric or a section view), or
  on a tangent line of a view whose style has no `tangent_edges`. Where
  the view draws the line (hidden lines dashed, tangent edges thin), the
  click takes it as before.

- What lies on a line the view draws (a visible one, a cut face's
  outline, a hidden line it shows) is always taken. To tell a hidden or a
  tangent line from one the view does not draw for another reason (a
  thread's convention), the view is projected again with every line, once
  per query and kept in the views' projection cache; an edge on no line
  of that projection, or on a visible line of it, is taken as before. A
  drawing drawn only from the cache takes the edge as before.

- **`choices`** lists them, each with `undrawn`: `hidden` or `tangent`
  (a hidden tangent line: `tangent` where the view has no tangent edges),
  so that the application names them ("Hidden edge of Plate", "Tangent
  edge point of Plate").

- **Unchanged**: stored picks resolve as before, so existing dimensions
  keep their references; `snap` takes any point.

## Drawing picks: a round face only where the view draws it

A follow-up of "a plain click takes hidden and tangent lines only where
the view draws them" (mitcad#3499). `drawing_pick` (and
`add_drawing_annotation`'s picks given as sheet points), for every `type`
and `want` but `snap`:

- **A round face seen from the side** (`seen` `axis`) is left out of a
  plain click when none of its two outlines (its radius either side of
  its axis; half of four points along each within a tenth of its radius,
  as the automatic centrelines judge a drawn face) lies on a line the
  view draws (a visible line, a cut face's outline, a hidden line it
  shows) while one lies on a hidden or a tangent line of the view's
  projection with every line. A face on no line of that projection
  either is taken as before. **`choices`** lists it with `undrawn`:
  `hidden` where an outline lies on a hidden line the view leaves out
  (also when a tangent line lies there too), else `tangent`.

- **A straight edge the view draws along a round face's axis** (both its
  ends on the axis's line, within 0.05 mm of paper): a click on the axis
  (within half the radius) for `any`, `dimension` or `datum` takes that
  edge rather than the face, whichever is nearer the eye. `round` and
  `circle` still take the face.

- **Unchanged**: stored picks resolve as before; `snap` takes any point.

## A local section's depth picked on a view across it

`add_local_section` and each entry of `local_sections` also take
`depth_from: {"view": v, "pick": {…}}` or `depth_from: {"view": v, "at":
[x, y]}`: the view `v` it is picked on, and the pick there as the
`drawing_pick` query lists one (`body`, `occurrence`, `edge` or `face`,
`point`), or a sheet point on `v` where the nearest pick is found as a
dimension's click finds it (`want` `any`). `depth` is still given: the
value kept for when the reference is given up, and cut while it is lost.

## A cross hole's cut lines and round face on drawings

A dimension on one of a round face's cut lines, on both, or on one and the
face is the face's diameter: the Dimension's Auto (`"type": "dimension"`)
makes a `diameter` and a `diameter` or `radius` keeps the face picked
whole (no `on_cut`), drawn across its axis seen from the side; a
`drawing_pick` of a cut line says `"alone": true`. When the section leaves
too little of the face behind to see it from the side (its axis in front
of the plane), such a dimension is refused in words: `the round face the
section cuts is not seen from the side: …; dimension it in a view that
sees it whole`. A piece's point that lies on no piece any more makes the
annotation broken: `the point picked on the cut of the round face lies on
no piece of it`.

## Where an edge extension's lines cross, as a dimension's point

**Clicks.** `drawing_pick` and a command's picks given as sheet points
offer the crossing of each edge extension of two edges the view draws, as
a point within 2 mm of paper (the reach of an edge's end), where the view
shows it, to a dimension's clicks only: with no `type` (the Dimension
tool's Auto, `want` `dimension`) and with a dimension `type` whose clicks
take points (`linear`, the baseline and chain series, `ordinate`); not to
other annotations (a note, a balloon, a centre mark) nor to a `want` given
without a type other than `dimension`. The answer's `seen` is `point`,
its `pick` the pick above, and `extension_crossing` is `true`; a held
press's list (`choices`) has it too. Where a model corner lies on the
crossing (a sharp corner), a click takes the corner, which the view draws.
Two straight edges picked in the Auto still make an angle between them:
the crossing is picked as a point of its own, never from two edge picks
(the report's other suggestion, not built, since it would change what
an existing pair of picks means).

## Drawing defaults, sketches, patterns and turned views

A centre pattern and an edge extension are refused when they cannot be
drawn when added (a straight edge for a pattern, parallel edges), and
broken when their picks are gone or no longer draw them. Undo steps
`Add centre pattern 7 to Drawing1`, `Add edge extension 8 to
Drawing1`. The `drawing_pick` query's `type` picks circles for the
first, straight edges for the second.

## Dimensions chosen by their picks

The same pick twice is one pick, so a circle or an edge picked twice
gives its own dimension, never 0 mm; two picks on one point (a circle
and its own centre) are refused (`the picks lie on one point`), as are a
point alone (`a point alone measures nothing`), a section's cut face
picked whole, without `on_cut` (`a cut face picked whole spans its
gaps`), and more than two picks (a baseline or a chain takes them).
`drawing_pick` asked with neither `type` nor `want` (the Dimension
tool's Auto) says whether its pick makes such a dimension alone,
`"alone": true`, else `"alone": false` and `next`, the refusal's words
(mitcad#1361): the application then waits for a second pick and says
so, instead of placing. A
linear one's `along` (unless given) follows its placing click `at`, as a
sketch's dimensions do (`mitcad_model_drawing::annotate::placed_along`):
placed above or below its picks' points (between them along x, beyond
them along y) `horizontal`, beside them `vertical`, between them both
ways or beyond them both ways `aligned` (square to a straight edge
picked, else along the line between them); points level or plumb
measure along that axis wherever it is placed; without `at`, the axis
they lie further apart along; on a view seen from an angle, `aligned`.
The annotation is stored as the type chosen (`linear`, `radius`, …), so
files keep their form. With `series` it is a series of `linear` ones.

**Snapping points.** `drawing_pick` takes `"want": "snap"`: the nearest
edge end, straight edge's middle (`"point": "center"` of the edge) or
circle's or arc's centre within 3 mm of paper; with none of them there
(mitcad#1362), the click's foot on the nearest centre line within 3 mm:
a round face's axis seen from the side (the pick its face) or a line of
a centre mark the view draws (the pick that centre), its `at` the foot,
`"center_line": true` and the line first among its `items`; nothing
else. The application's Line and Arc, Section View's line and Break's
sides snap their clicks on a view to it. A circle
or an arc seen end on that `drawing_pick` gives (any `want`) lists its
centre among its `items` (`{"point"}`), where a click picks it.

## Corners and centre lines on drawing views

**A corner to a centre line.** A click on a line of a centre mark that
a view draws (its automatic centre marks while `center_marks` is on, a
`center_mark` annotation's mark, or a `center_pattern`'s radial line
through one of its circles, mitcad#1693), within 3 mm of
paper and with no edge or point within reach, picks the centre of that
mark's circle or arc (`"point": "center"` of its edge), for
`drawing_pick` (`want` `any` or `point`) and for a command's picks given
as sheet points. `drawing_pick` then answers `"seen": "point"`,
`"center_line": true` and `items` with the mark's line first, then the
centre (`{"point"}`). A corner and such a centre make a `linear`
dimension (*Dimensions chosen by their picks*), in either order: placed
above or below them `horizontal`, beside them `vertical`, so that it
measures from the corner to the mark's vertical or horizontal line. A
click away from a drawn mark picks nothing there, as before (a circle
without a mark keeps its rim and centre picks only); a round face seen
from the side is picked on its axis, its centreline, as before.

**The corners a sheet shows.** The `drawing_corners` query (`drawing`,
`sheet` (0)) gives `views`: for each drawn view of the sheet its `view`
and `points` (sheet mm), the ends of its edges that a click picks
(`"point": "start"` or `"end"`, the same candidates as `drawing_pick`'s;
on a section the ends of its cut lines' pieces too, mitcad#1361) that lie on a line the view draws as visible and that the view sees
(inside a detail's circle, outside a break), each place once. A view
the model could not draw is left out. The application draws them as
dots while its Preferences › Display › *Always show corners in drawings*
is on; they are never written to a file, an export or a print. Class:
the model's.

## Line styles in drawing views

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_line` | `drawing`, `view`; what: `body`, `occurrence`, `edge` (as a pick names them: an edge of a body by its topological name, a body alone, or an `occurrence` alone: every body it and its occurrences place), or `at` (a sheet point on the view: the edge a click there picks, `drawing_pick`'s `"want": "edge"`) with `of` (`edge` (default), `body`, `component`: the occurrence that places the picked body); `width` (`thin`, `thick`, `extra_thick`) and `pattern` (`continuous`, `dashed`, `chain`, `phantom`), one or both (a new choice starts wide and continuous, an existing one keeps the part not given); or `reset: true` | `drawing`, `view`, `line` (the choice as kept, null after a reset); undo step `Edit line in view 1 of Drawing1` or `Reset line in view 1 of Drawing1`; a reset of what has no choice changes nothing |

**The query, files and exports.** The `drawing` query's view gives
`lines`, its choices in their file form (`body`, `occurrence`, `edge`,
`width`, `pattern`); `drawing_pick` takes `"want": "edge"` (an edge,
whole, whatever its curve). Files: a view's `lines`, left out when empty;
a component's copied drawing maps their bodies, occurrences and edges,
and an occurrence moved to another parent takes their paths along, as
annotations' picks. The sheet, the PDF and SVG files and print draw a
chosen line with its width's line width and its pattern's dashes. Since
mitcad#1546 a DXF file's pen layers carry their line types and weights:
`DASHED`, `CHAIN` and `PHANTOM` defined in the `LTYPE` table with their
dashes (scaled with an inch file) on the dashed, long dash dotted and long
dash double dotted layers (`PHANTOM`, `PHANTOM_THICK`,
`PHANTOM_EXTRA_THICK` the new ones), `CONTINUOUS` on the others, and each
layer's weight the pen's width in hundredths of a millimetre (group 370:
13, 18, 35, 50, 70); `mitcad_dxf` writes and reads `Linetype` and
`Layer::lineweight`. DWG keeps the layers only.

## Pick marks as wide as their lines

The `drawing_pick` query's `items` of a line, a circle or an arc carry
the `pen` (a name of the `drawing` query's `pens` table) of the lines the
view draws there: of the projected lines that lie on it, the widest one's,
with the view's chosen line styles (mitcad#1546); a line along a centre
mark (`center_line`) is `chain` unless it lies on a line of the view. An
item the view draws no line under has
no `pen`; a `point` never has one. The application draws a hover's or a
pick's mark that wide at the zoom (at least a pixel) and 2 pixels more on
each side, never narrower than 2 pixels (the hover) or 2.5 (a pick), and
see-through so that the line shows under it; a point keeps its own size
(mitcad#1338). Tests: `line_style_tests.rs`
(`a_picks_mark_carries_the_pen_of_the_lines_it_lies_on`) and
`app/tests/drawing_sheet_view.cpp` (the mark's width at two zooms and its
pixels beside the line); pictures of a hovered and a picked edge, fitted
and zoomed in: `tools/ui-drawing-mark-width-look.sh <dir>`.

## A drawn line's own edge, the hovered body and the preview's value

**A line the view draws is its straight edge's.** A click for anything
(`drawing_pick`'s `want` `any`, `dimension` or `datum`, the Dimension
tool's Auto, a linear dimension, a note) that finds a round face seen from the side
(`"seen": "axis"`) on its outline, nearer the outline than half its
radius from its axis, picks instead the straight edge drawn along that
outline within 3 mm of paper, parallel to the axis: the edge where a
rounded tube's corner meets its flat side lies on the tube's long line,
which is also the round face's outline. Alone that edge is the tube's
length. A click on the face's axis keeps the face, and the `radius`,
`diameter` and centre mark types (`want` `circle`) pick the face on its
outline too.

**The hovered body.** `drawing_pick` takes `"outline": true`: its answer
then has `outline`, `{"body": <the body's name>, "lines": [[[x, y], …],
…]}`, the visible lines the view draws of the picked body (each a list
of sheet points; an arc in steps of at most 10 degrees), so that the
application shows which of bodies that meet at a corner the pick is on.
`lines` is empty when the kernel does not say which body a line is of.

## A center pattern's bolt circle and center lines as picks

**Clicks.** `drawing_pick` and a command's picks given as sheet points:

- With no `type` (the Dimension tool's Auto, `want` `dimension`), and
  with `type` `radius` or `diameter` (`want` `round`), a click within 3
  mm of paper of a centre pattern's circle or arc picks it, unless a
  model edge or face is as near (a point within 2 mm still comes first
  for Auto). `drawing_pick` answers `"seen": "circle"`,
  `"pattern_circle": true`, its circle or arc in `items`.

- With `type` `angle` (`want` `straight`), a click within 3 mm of a
  centre line the view draws (a centre mark's line, a pattern's radial
  line where it is drawn, a centreline) picks that line, unless a
  straight edge is as near. `drawing_pick` answers `"seen": "line"`,
  `"center_line": true`, the drawn line first in `items`. An edge
  extension (`want` `line`) and a centre mark or pattern (`want`
  `circle`) pick model edges only, as before.

- With Auto, a click on a centre mark's line or a pattern's radial line
  picks the circle's centre, as for a corner to a centre line
  (mitcad#1338).

## Curved outlines and extreme points on drawing views; labels moved

**Silhouettes.** `drawing_pick` (and a command's picks given as sheet
points) finds, beside each body's edges and faces, the silhouettes of its
curved faces other than cylinders (cones, spheres, tori, free-form faces)
seen along the view's direction, as the geometry kernel works them out
(`Kernel::face_silhouettes`, kept per body version and direction). A
torus seen from the side keeps its tube's arcs either side of its axis
(`side`, mitcad#1694); a silhouette on an edge's line is that edge. A
silhouette that is a line, or a circle or an arc seen end on (a torus's
outer and inner outlines seen along its axis and a sphere's outline are
their circles, taken from the surface), is picked whole: its pick is the
face with `outline`, a point of it in its body's coordinates, and the
`drawing_pick` answer's `seen` is `line` or `circle`. Alone it makes what
an edge of its kind makes: an arc a `radius`, a circle a `diameter`, a
line its length (between its extreme points along it). A silhouette of
another curve is picked by its extreme points only. When the view is drawn
again the outline is found again: of the face's silhouettes seen along the
view's direction, the one nearest that point, so it follows the model; when
the face has none there any more the annotation is broken, its `error`
`the outline of a curved face it was picked on is gone: the view no longer
sees the face turn away there` (no names).

**Extreme points.** A pick's `extreme` (a direction in its body's
coordinates) makes it the point of what the rest of it names (an edge, a
round face seen from the side or end on, a torus face's side, an outline)
that lies furthest that way as the view sees it: a circle's point facing
that way (an arc's, or its end furthest that way), a line's end (its middle
when it runs square to the direction), a round face's outline on that side.
`drawing_pick` with `want` `any`, `point`, `snap` or neither (`dimension`)
offers as points the extreme points of each silhouette along the view's
x and y, and takes `from`, a sheet point (the Dimension tool sends its
first pick's): then also those of circles seen end on and round faces seen
from the side along the view's x and y, and of each of these and the
silhouettes along the line from `from` (its farthest and its nearest
point), for an aligned dimension. One where a pick's point already is
(an edge's end) is that pick. Its `seen` is `point`; alone it waits for a
second pick (`"alone": false`). A linear dimension from an edge to an
extreme point measures to that point, so a vertical one from a bend's
straight bottom edge to the top of its outline reads its overall height;
the pick follows the model as the rest of it does. `extreme` takes no
`point`, `on_face`, `on_cut` or `drawn`; `outline` is a pick of a curved
face alone (with `point` `center`: a circle outline's centre). A
pick refused: `an outline is a pick of a curved face alone`, `an extreme
point is of an edge, a round face or an outline picked whole`.

## A drawing's own hole callouts

A drawing annotation of the type `hole_callout` (`add_drawing_annotation`
on a view, as the other leaders) writes a hole's size information on a
leader note, picked on the view instead of a hole table:

- **Its pick** is one circle seen end on, or a round face seen from the
  side, of a hole, picked as a center mark's is (`drawing_pick` with
  `"type": "hole_callout"` wants a circle or a round face). `at` is where
  its text goes; it is drawn as a note is, the text on a shoulder at the
  end of a leader with an arrow, in the drawing's letters (`height`: its
  own).
