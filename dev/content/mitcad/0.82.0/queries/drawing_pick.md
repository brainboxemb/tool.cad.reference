{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "drawing_pick",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/drawing_pick.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/drawing_pick.json)

A center pattern's bolt circle and center lines as picks

## Native reference text

## A center pattern's bolt circle and center lines as picks

A flange's hole pattern is dimensioned the way it is made: the bolt
circle's diameter and the angle between the holes' centre lines.

**Picks of what a view draws.** A pick may stand for a centre line or a
centre pattern's circle that the view draws, with `drawn` beside its
body and edge or face (which name the circle it is drawn for, picked
whole: no `point`, `on_face` or `on_cut`):
- `{"kind": "pattern_circle", "pattern": 3}`: the circle through the
  centres of the circles of the `center_pattern` annotation 3 of the same
  view (an arc over them where it draws one), seen end on; the pick one
  of its circles.
- `{"kind": "pattern_line", "pattern": 3}`: that pattern's radial line
  through the pick's circle, from the pattern's centre out past the
  circle's rim.
- `{"kind": "center_mark", "arm": "right"}` (`up`, `left`, `down`): one
  line of the centre mark of the pick's circle, from its centre toward
  that side of the sheet, past its rim (an automatic mark or a
  `center_mark` annotation's).
- `{"kind": "centerline", "centerline": 4}`: the line the `centerline`
  annotation 4 of the same view draws (its axis, halfway between its
  edges, or through its two centres, run on past them); the pick its
  first.

Each is found again on every draw from the circles and the annotation
that draws it, so it follows the model as the pattern or the line does;
the annotation drawing it gone (deleted) makes it broken: `the center
pattern it is drawn by is gone`, `the centreline it is drawn by is
gone`. A centre mark, a centreline, a centre pattern, an edge extension,
a table and a balloon take no such pick (`a centerline is of the model's
edges and faces, not of a center line or a center pattern's circle`);
dimensions, notes, datum labels, frames and finish symbols do.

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

**Dimensions.** A centre pattern's circle alone makes a `diameter`
(Auto too, on an arc as well): its value the circle's diameter, its
words by default `Ø60 B.C.` (`format.after` `B.C.`, set when no `format`
is given; edited as any dimension's, e.g. `{"after": "PCD"}`). An
`angle` takes two centre lines, or a centre line and a straight edge:
the arc about where their lines cross, as for two edges; two radial
lines of a pattern meet at its centre. One centre line alone measures
nothing (`a center line alone measures nothing: ...`).

A centre pattern draws radial lines through its circles, not their
centre marks: a click on a line through a pattern's circle that the
pattern does not draw picks nothing there.

Code: `core/model/src/drawing/annotate_def.rs` (`ViewPick::drawn`,
`Drawn`, `MarkArm`, the new `Want`s, `AnnotationType::takes_drawn`),
`core/model-drawing/src/annotate.rs` (`pattern_circle`, `pattern_span`,
shared with the pattern's drawing, and `centerline_ends`),
`core/model-api/src/drawing_annotations.rs` (`resolve_drawn`,
`pattern_seen`, `drawn_candidates`, `center_mark_lines`). Tests:
`core/model-drawing/src/annotate.rs`
(`a_centre_patterns_circle_and_a_centrelines_line_are_found_for_picks`),
`core/model-tests/drawing-views/src/bolt_circle_tests.rs` (six holes on a
60 mm circle: the circle's diameter 60 with `B.C.` by Auto and Diameter,
60° between neighbouring radial lines, angles with a centre mark's line,
a centreline and an edge, both following the pattern's radius changed
to 40, broken when the pattern is deleted),
`tools/ui-drawing-bolt-circle-test.sh`, `app.ui-windows-drawing-bolt-circle`
(`tools/ui-windows-drawing-bolt-circle-test.ps1`).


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

## Annotations on drawing views

**Datum labels on an extension line and on a face** (mitcad#1296, ISO
5459):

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

## Drawing defaults, sketches, patterns and turned views

A centre pattern and an edge extension are refused when they cannot be
drawn when added (a straight edge for a pattern, parallel edges), and
broken when their picks are gone or no longer draw them. Undo steps
`Add centre pattern 7 to Drawing1`, `Add edge extension 8 to
Drawing1`. The `drawing_pick` query's `type` picks circles for the
first, straight edges for the second.
