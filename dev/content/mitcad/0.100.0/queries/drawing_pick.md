{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drawing_pick",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drawing_pick.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drawing_pick.json)

Drawing annotations' commands and queries \> \`drawing\_pick\`

## Native reference text

Drawing annotations' commands and queries > `drawing_pick`

| Query | Fields | Result |
|---|---|---|
| `drawing_pick` | `drawing`, `sheet` (0), `view` (the smallest drawn view there when left out), `at` (a sheet point), `type` (an annotation type: what it picks) or `want` (`any`, `point`, `line`, `circle`, `snap`, `datum`, `edge`, `dimension`, `round`, `straight`; neither given: `dimension`, the Dimension tool's Auto), `outline`, `from`, `from_edge`, `tangent`, `choices`, `quadrants`, `break`, `pick`, `prepare` | `view`, `pick`, `seen`, `at`, `items`, and what the pick is (below); `"pick": null` where the click picks nothing |

### Views > Auxiliary views

- `add_drawing_view` with `"type": "auxiliary"`, `parent` (a base,
  projected, section, detail or auxiliary view) and `edge`: a model edge
  as `drawing_pick` answers it (`{"body", "edge"}`, with `occurrence`), or
  a sheet point `[x, y]` where the parent's straight edge nearest it is
  found (`want: line`). It must be a whole straight edge the parent draws
  as a line of some length: an edge seen as a point, a curved edge, a
  point of an edge or a face is refused with "an auxiliary view is taken
  square to a straight edge of its parent: what was picked is no straight
  line there". `edge` on another type is refused. A parent that is a Flat
  Pattern view, or a detail of one, is refused with the drawing's own
  refusal, "a Flat Pattern view has no projected, auxiliary or section
  views", before the `edge` is looked for on the parent (the ViewType
  Auxiliary arm of `add_view_command`, `core/model-api/src/drawings.rs`).

### Views > Hidden views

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

### Section views > A fillet cut through its axis

A section whose plane runs through a torus face's axis (a fillet round a
turned part, between a bore and a shoulder; within 0.001 mm of the axis,
the planar cut lines' tolerance) cuts the face along a circle of its
tube's radius on each side of the axis; a section cuts a sphere face along
a circle (the sphere's radius through its centre, smaller off it). Where
the cut faces' outlines run along such a circle, its pieces are picks of
the section view (`drawing_pick`, a dimension's clicks), as a planar
face's cut line pieces are:

- `{"body", "face", "on_cut": [a, b]}`: the piece whole, seen end on as an
  arc of the circle (a whole circle where nothing breaks it). `on_cut` is
  the piece's middle in the face's own coordinates: on a torus the angle
  round its axis (radians, from the first of `face_axes(axis)` towards the
  second) and the tube's angle there (0 out from the axis, a quarter turn
  along it); on a sphere its longitude and latitude about the body's z
  axis. Each draw finds the piece that point lies on again, so a dimension
  on it follows the model (the fillet's radius changed).

- With `"point": "start"` or `"end"`: an arc's ends, which a click takes
  where no edge's end is seen there; `"center"`: its centre.

- **Radius** on a piece is the fillet's radius, **Diameter** twice it;
  `dimension` (Auto) makes a radius of an arc, a diameter of a whole
  circle. `drawing_pick` answers `"seen": "circle"`, and `alone: true`.

- Where the view's torus outline arc seen from the side (`side`) lies on
  such a piece, the piece stands for it in the section's picks; a saved
  `side` pick still resolves. Views that are no sections, the straight
  cut lines of planar faces and of cylinders cut along their axis keep
  their own picks. A torus cut off its axis leaves curves that are no
  circles, and offers no such pick. A piece has no extreme points of its
  own (its ends stand for them).

- A pick that does not lie on a piece: `the point picked on the cut of the
  rounded face lies on no piece of it`; a section whose plane does not cut
  the face in a circle: `the section's plane no longer cuts the rounded
  face in a circle`.

### Local sections > A local section's picked depth

`add_local_section`, each entry of `local_sections` and
`edit_local_section` take `depth_from: {"view": v, "pick": {…}}` or
`depth_from: {"view": v, "at": [x, y]}`: the view `v` it is picked on, and
the pick there as the `drawing_pick` query lists one (`body`,
`occurrence`, `edge` or `face`, `point`), or a sheet point on `v` where
the nearest pick is found as a dimension's click finds it (`want` `any`).
`depth` is still given: the value kept for when the reference is given
up, and cut while it is lost. `local_section_depth` and
`edit_local_section`'s `depth_from: null` give a pick up.

### Detail views > Edges a detail's circle cuts

- **Where the circle cuts an edge is a point.** A pick `{"body", "edge",
  "point": "detail_start"}` is where a straight edge, an arc or a circle
  first enters the detail's circle along it from its start;
  `"detail_end"` where it last leaves it before its end. Each is found
  again on every draw from the edge and the circle, so it follows the
  model and a moved or resized circle. Where the circle does not cut the
  edge on that side because that end lies inside it (a circle grown past
  it), the pick is that end, as `start` or `end`, and its annotation is
  not broken; only an edge with no piece inside the circle is refused
  (`the edge lies outside the detail's circle`). A click is offered only
  real cuts. `drawing_pick` offers them to a click as the ends of edges are
  (a point wins over an edge near it), the pick list names them *Detail
  boundary point of Body1*, and `drawing_corners` lists them with the
  ends. Off a detail (`only a detail view's circle cuts an edge`) and on
  anything but an edge picked alone (`where a detail's circle cuts an edge
  is picked by the edge alone`) they are refused. A free-form edge has
  none: its pick is its chord.

## Line styles in drawing views

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_line` | `drawing`, `view`; what: `body`, `occurrence`, `edge` (as a pick names them: an edge of a body by its topological name, a body alone, or an `occurrence` alone: every body it and its occurrences place), or `at` (a sheet point on the view: the edge a click there picks, `drawing_pick`'s `"want": "edge"`) with `of` (`edge` (default), `body`, `component`: the occurrence that places the picked body); `width` (`thin`, `thick`, `extra_thick`) and `pattern` (`continuous`, `dashed`, `chain`, `phantom`), `shown` (false: its lines left out of the view) and `color` (`auto`, `red`, `yellow`, `green`, `cyan`, `blue`, `magenta`, `gray`), one or more (a new choice starts as its lines are drawn: as its body's or occurrence's choice, else wide, continuous, the sheet's ink and shown; an existing one keeps what is not given); or `reset: true` (of a body or an occurrence it also draws again the lines of its edges left out); instead of `at` or the names, `edges`: several edges, each `{"body", "occurrence", "edge"}`, given the same choice | `drawing`, `view`, `line` (the choice as kept, null after a reset), with `edges` `lines` (each one's); one undo step `Edit line in view 1 of Drawing1` or `Reset line in view 1 of Drawing1` (`Edit lines …`, `Reset lines …` with `edges`; `Hide edge …`, `Show edge …` when edges are given `shown` alone: [Hide one edge of a view](#hide-one-edge-of-a-view)); a reset of what has no choice changes nothing |

**The query, files and exports.** The `drawing` query's view gives
`lines`, its choices in their file form (`body`, `occurrence`, `edge`,
`width`, `pattern`); `drawing_pick` takes `"want": "edge"` (an edge,
whole, whatever its curve; one the view sees as no line, no circle and no
arc is picked along the curve drawn, `seen` `curve`, its `items`
`polyline`s with `closed`). Files: a view's `lines`, left out when empty;
a component's copied drawing maps their bodies, occurrences and edges,
and an occurrence moved to another parent takes their paths along, as
annotations' picks. The sheet, the PDF and SVG files and print draw a
chosen line with its width's line width and its pattern's dashes. A DXF
file's pen layers carry their line types and weights: `DASHED`, `CHAIN`
and `PHANTOM` defined in the `LTYPE` table with their dashes (scaled with
an inch file) on the dashed, long dash dotted and long dash double dotted
layers (`PHANTOM`, `PHANTOM_THICK`, `PHANTOM_EXTRA_THICK` for the phantom
pens), `CONTINUOUS` on the others, and each layer's weight the pen's width
in hundredths of a millimetre (group 370: 13, 18, 35, 50, 70);
`mitcad_dxf` writes and reads `Linetype` and `Layer::lineweight`. A DWG
file's layers carry the same: each layer's weight (the flags' line weight
index, the default only for a layer without one), the drawing's own line
types with their dashes in the `LTYPE` table and each layer pointing at
its line type. Both files turn line weight display on (`$LWDISPLAY` 1 in
an R2000 DXF, the header flag in the DWG), so the weights show when the
file is opened.

### Lines, arcs, texts and centre patterns > Centre patterns and edge extensions

A centre pattern and an edge extension are refused when they cannot be
drawn when added (a straight edge for a pattern, parallel edges), and
broken when their picks are gone or do not draw them any more. Undo steps
`Add centre pattern 7 to Drawing1`, `Add edge extension 8 to
Drawing1`. The `drawing_pick` query's `type` picks circles for the
first, straight edges for the second. A centre pattern's bolt circle and
lines as picks: [Picks on drawing views](#picks-on-drawing-views).

## Picks on drawing views

A click on a sheet is picked by one picker: the `drawing_pick` query (its
entry is in [drawing-annotations.md](drawing-annotations.md)) and the
picks of `add_drawing_annotation` and the other commands given as sheet
points. A point (an edge's end, a circle's centre, a curve's extreme
point) is within reach 2 mm of paper from the click, an edge, a circle, a
round face or a piece of a cut line 3 mm; picks within 0.25 mm of paper
of one another are as near. Which of them comes first, a circle or an arc
beside a corner included: "Which comes first" under [What a click
picks](drawing-annotations.md#what-a-click-picks). Every pick names model
topology (a body, its occurrence, an edge or a face by its name), so an annotation measures the
model geometry, not the lines the view draws, and follows a model edit
that keeps the picked item's name. Picks already stored (an annotation's
`pick` objects) resolve whatever the view draws; the rules of this
section choose what a new click takes.

### Picks on drawing views > What a click takes

`drawing_pick` and a command's picks given as sheet points take only what
the view draws, for every `type` and `want` but `snap` (`snap` takes any
point):

- **Seams**: a seam (an edge between a face and itself) and its ends are
  left out, unless the seam lies on a visible line of the view where the
  click is nearest it (a revolved body's outer outline).

- **Edges seen end on**: an edge the view sees as a point, and its ends,
  are left out; a corner there is still the drawn edges' ends that meet
  there.

- **Rim points**: an extreme point of a whole circle or of a round face
  seen end on (a hole's) is left out of a plain click, which takes the
  circle instead; an arc's, a silhouette's and the extreme points of a
  round face seen from the side stay, as they stand for a drawn line (the
  top of a bend's outline). `choices` lists them, and so does `tangent`
  ([Tangent Near and Tangent Far](#tangent-near-and-tangent-far)).

- **Centres**: a centre (`"point": "center"`) is taken only where a centre
  mark or a centre line the view draws (its automatic ones, its
  `center_mark`, `center_pattern` and `centerline` annotations) passes
  within 0.05 mm of paper of it; else a circle within reach is taken, and
  a dimension to it measures to its centre. `want: point` takes a circle's
  centre through its circle. Where no centre lies within the click's
  reach, a click on a centre mark's line takes the centre
  ([Centre lines and centre pattern circles](#centre-lines-and-centre-pattern-circles)).

- **Hidden and tangent lines**: an edge, its end (`start`, `end`) or its
  extreme point that lies, where the click is nearest it, on a hidden line
  of a view whose style has no `hidden_lines` (or that draws none: a
  section view and a detail of one), or on a tangent
  line of a view whose style has no `tangent_edges`, is left out. Where
  the view draws the line (hidden lines dashed, tangent edges thin) the
  click takes it. What lies on a line the view draws (a visible line, a
  cut face's outline, a hidden line it shows) is always taken. To tell a
  hidden or a tangent line from one the view leaves out for another reason
  (a thread's convention), the bodies near the click are projected again
  with every line (kept in the drawing cache, [Picks kept between
  picks](#picks-kept-between-picks)); an edge on no line of that
  projection, or on a visible line of it, is taken. A drawing drawn only
  from the cache takes the edge.

- **Round faces seen from the side** (`seen` `axis`): left out of a plain
  click when neither of its two outlines (its radius either side of its
  axis; half of four points along each within a tenth of its radius, as
  the automatic centrelines judge a drawn face) lies on a line the view
  draws while one lies on a hidden or a tangent line of the projection
  with every line. A face on no line of that projection is taken.

- **A straight edge drawn along a round face's axis** (both its ends on
  the axis's line, within 0.05 mm of paper): a click on the axis (within
  half the radius) for `any`, `dimension` or `datum` takes that edge
  rather than the face, whichever is nearer the eye; `round` and `circle`
  take the face.

- **A line the view draws is its straight edge's**: a click for anything
  (`want` `any`, `dimension` or `datum`, the Dimension tool's Auto, a
  linear dimension, a note) that finds a round face seen from the side on
  its outline, nearer the outline than half its radius from its axis,
  takes the straight edge drawn along that outline within 3 mm of paper,
  parallel to the axis: where a rounded tube's corner meets its flat side
  the edge lies on the tube's long line, which is also the round face's
  outline, and alone it gives the tube's length. A click on the face's
  axis keeps the face, and the `radius`, `diameter` and centre mark types
  (`want` `circle`) pick the face on its outline too.

### Picks on drawing views > Edges and faces stored as splines

A drawing reads the edges and faces of the bodies its views show
(`DrawingAnnotationsOps::geometry_kept`, the body geometry `drawing_pick`,
the Dimension tool and `add_drawing_annotation` pick from) as the `edges`
and `faces` queries do ([Faces and edges with
geometry](core.md#faces-and-edges-with-geometry)): an edge stored as a
B-spline or Bezier curve within 1e-6 mm of a line or a circle is that line
or circle, and a face stored as a B-spline, Bezier, revolution or
extrusion surface within 1e-6 mm of a plane or a cylinder is that one
(`face_lists::recognise_listed_edges` and `recognise_listed_faces`, which
ask `Kernel::recognised_edge_geometries` and
`Kernel::recognised_face_geometries` about the stored ones only). A body
folded by `sheet_fold` or a sheet feature stores its flanges' planes, its
bends' cylinders and its holes' rims as splines, and so does the developed
blank of a Flat Pattern view. In such views:

- a hole's rim seen end on, or its wall, gives its diameter, a rounded
  slot's end and a bend's arc seen end on their true radius, and a hole's
  wall seen from the side its diameter, to the Diameter and Radius types
  and to the Dimension tool's Auto;

- two straight flange edges give the angle between them as the view sees
  it, to the Angle type and to Auto;

- linear dimensions are picked on the edges' true lines.

### Picks on drawing views > Silhouettes and extreme points

**Silhouettes.** `drawing_pick` (and a command's picks given as sheet
points) finds, beside each body's edges and faces, the silhouettes of its
curved faces other than cylinders (cones, spheres, tori, free-form faces)
seen along the view's direction, as the geometry kernel works them out
(`Kernel::face_silhouettes`, kept per body version and direction). A
torus seen from the side keeps its tube's arcs either side of its axis
(`side`); a silhouette on an edge's line is that edge. A silhouette that
is a line, or a circle or an arc seen end on (a torus's outer and inner
outlines seen along its axis and a sphere's outline are their circles,
taken from the surface), is picked whole: its pick is the face with
`outline`, a point of it in its body's coordinates, and the answer's
`seen` is `line` or `circle`. Alone it makes what an edge of its kind
makes: an arc a `radius`, a circle a `diameter`, a line its length
(between its extreme points along it). A silhouette of another curve is
picked by its extreme points only. Each time the view is drawn the outline
is found again: of the face's silhouettes seen along the view's direction,
the one nearest that point, so it follows the model; when the face has
none there the annotation is broken, its `error` `the outline of a curved
face it was picked on is gone: the view no longer sees the face turn away
there`.

**Extreme points.** A pick's `extreme` (a direction in its body's
coordinates) makes it the point of what the rest of it names (an edge, a
round face seen from the side or end on, a torus face's side, an outline)
that lies furthest that way as the view sees it: a circle's point facing
that way (an arc's, or its end furthest that way), a line's end (its
middle when it runs square to the direction), a round face's outline on
that side. `drawing_pick` with `want` `any`, `point`, `snap` or neither
(`dimension`) offers as points the extreme points of each silhouette
along the view's x and y, and takes `from`, a sheet point (the Dimension
tool sends its first pick's): then also those of circles seen end on and
round faces seen from the side along the view's x and y, and of each of
these and the silhouettes along the line from `from` (its farthest and
its nearest point), for an aligned dimension. One where a pick's point
already is (an edge's end) is that pick. Its `seen` is `point`; alone it
waits for a second pick (`"alone": false`). A linear dimension from an
edge to an extreme point measures to that point, so a vertical one from a
bend's straight bottom edge to the top of its outline reads its overall
height; the pick follows the model as the rest of it does. `extreme`
takes no `point`, `on_face`, `on_cut` or `drawn`; `outline` is a pick of a
curved face alone (with `point` `center`: a circle outline's centre).
Refused picks: `an outline is a pick of a curved face alone`, `an extreme
point is of an edge, a round face or an outline picked whole`.

### Picks on drawing views > Tangent Near and Tangent Far

**From an edge.** `drawing_pick` takes `from_edge`, the first pick's
straight edge on the sheet (its two ends, sheet mm; the Dimension tool
sends it with `from` when its first pick is a straight edge). Its second
pick (`want` `any`, `point`, `snap` or neither) then also finds the
extreme points along the edge's normal, both ways, of circles and arcs
seen end on, round faces seen from the side and silhouettes: centre ±
radius square to the edge. An arc that does not reach that point gives
its end nearest it (`Seen::extreme`); one where a pick's point already is
(an edge's end) is that pick. A whole circle's such points are rim points:
a plain click takes the circle, a press held still lists them (`choices`)
and the right-click menu takes them (`tangent`, below); an arc's, a round
face's and a silhouette's are taken by a click. They are picks with
`extreme` (a direction in the body's coordinates), so the dimension
follows the model (its radius, its place). Without `from_edge` the
extreme points are those along the view's x and y and along the line
from `from`.

**Named near and far.** A `drawing_pick` answer whose pick is an extreme
point of a circle, an arc or a round face along the far direction from
the first pick, one way or the other, carries `"tangent": "far"` or
`"near"`: from a straight edge (`from_edge`) along its normal, the far way
toward the round's centre; from a point (`from`) along the line from it
through the centre (square to a round face's axis seen from the side).
The application names it so ("Tangent far point of Fillet1") in the hover
and the pick list.

**The right-click menu's choice.** `drawing_pick` with `tangent`
(`center`, `near` or `far`) answers for the circle, the arc or the round
face a click at `at` finds (as `want` `circle`): `center` its centre (a
pick with `point` `center`, as `want` `point` takes it); `near` and `far`
its tangent point nearest or furthest from the other pick, `from_edge`
else `from` as above; with neither, or with `other` a round too, the pick
keeps its side ([Near and far sides of two
rounds](drawing-annotations.md#near-and-far-sides-of-two-rounds)).
Refused: `the other pick lies at the center: the circle has no near or far
side from it`, and `tangent` with `choices` (`a pick's tangent side is
asked of one pick, not of a list`). No round there: `"pick": null`.

### Picks on drawing views > Centre lines and centre pattern circles

**A corner to a centre line.** A click on a line of a centre mark that a
view draws (its automatic centre marks while `center_marks` is on, a
`center_mark` annotation's mark, or a `center_pattern`'s radial line
through one of its circles), within 3 mm of paper and with no edge or
point within reach, picks the centre of that mark's circle or arc
(`"point": "center"` of its edge), for `drawing_pick` (`want` `any` or
`point`, and the Dimension tool's Auto) and for a command's picks given as
sheet points. `drawing_pick` then answers `"seen": "point"`,
`"center_line": true` and `items` with the mark's line first, then the
centre (`{"point"}`). A corner and such a centre make a `linear`
dimension ([Dimensions chosen by their
picks](drawing-annotations.md)),
in either order: placed above or below them `horizontal`, beside them
`vertical`, so that it measures from the corner to the mark's vertical or
horizontal line. A click away from a drawn mark picks nothing there (a
circle without a mark has its rim and centre picks only); a round face
seen from the side is picked on its axis, its centreline. A centre
pattern draws radial lines through its circles, not their centre marks: a
click on a line through a pattern's circle that the pattern does not draw
picks nothing there.

**Clicks.** `drawing_pick` and a command's picks given as sheet points:

- With no `type` (the Dimension tool's Auto, `want` `dimension`), and with
  `type` `radius` or `diameter` (`want` `round`), a click within 3 mm of
  paper of a centre pattern's circle or arc picks it, unless a model edge
  or face is as near (a point within 2 mm comes first for Auto).
  `drawing_pick` answers `"seen": "circle"`, `"pattern_circle": true`, its
  circle or arc in `items`.

- With `type` `angle` (`want` `straight`), a click within 3 mm of a centre
  line the view draws (a centre mark's line, a pattern's radial line where
  it is drawn, a centreline) picks that line, unless a straight edge is as
  near. `drawing_pick` answers `"seen": "line"`, `"center_line": true`,
  the drawn line first in `items`. An edge extension (`want` `line`) and
  a centre mark or pattern (`want` `circle`) pick model edges only.

- With Auto, a click on a centre mark's line or a pattern's radial line
  picks the circle's centre (a corner to a centre line, above).

### Picks on drawing views > The choices of a press held still

Where projected edges and corners of several bodies lie on or close to
one another, a click takes the top-ranked one; the application's pick
list ([app/COMMANDS.md](../../../../app/COMMANDS-3.md#the-dimension-tools-pick-list-mitcad3190))
lets the user take another. `drawing_pick` with `"choices": true` answers
as without it, and adds `choices`: every distinct reference within the
click's reach there that the `type` or `want` takes, each as the answer
gives the click's pick (`view`, `pick`, `seen`, `at`, `items`; `alone` and
`next` when neither `type` nor `want` is given; `outline` when asked;
`center_line`, `pattern_circle`, `seam`, `rim`, `feature`, `undrawn` as
the click's would), with `name`, the body's name as the view shows it (its
occurrence's where it has one). The click's own pick is the first;
`"pick": null` has none. With `choices` the answer has `choices` also when
the click itself takes nothing but something the view leaves out lies
within reach; with nothing there, neither.

### Picks on drawing views > The hovered body's outline

`drawing_pick` takes `"outline": true`: its answer then has `outline`,
`{"body": <the body's name>, "lines": [[[x, y], …], …]}`, the visible
lines the view draws of the picked body (each a list of sheet points; an
arc in steps of at most 10 degrees), so that the application shows which
of bodies that meet at a corner the pick is on. `lines` is empty when the
kernel does not say which body a line is of. Code:
`core/model-api/src/drawing_annotations.rs` (`body_outline`).

### Picks on drawing views > Pick marks as wide as their lines

The `drawing_pick` query's `items` of a line, a circle or an arc carry the
`pen` (a name of the `drawing` query's `pens` table) of the lines the view
draws there: of the projected lines that lie on it, the widest one's, with
the view's chosen line styles ([Line styles in drawing
views](#line-styles-in-drawing-views)); a line along a centre mark
(`center_line`) is `chain` unless it lies on a line of the view. An item
the view draws no line under has no `pen`; a `point` never has one. The
application draws a hover's or a pick's mark that wide at the zoom (at
least a pixel) and 2 pixels more on each side, never narrower than 2
pixels (the hover) or 2.5 (a pick), and see-through so that the line shows
under it; a point keeps its own size. Tests: `line_style_tests.rs`
(`a_picks_mark_carries_the_pen_of_the_lines_it_lies_on`) and
`app/tests/drawing_sheet_view.cpp` (the mark's width at two zooms and its
pixels beside the line).

### Picks on drawing views > The corners a sheet shows

| Query | Fields | Result |
|---|---|---|
| `drawing_corners` | `drawing`, `sheet` (0) | `views`: for each drawn view of the sheet its `view` and `points` (sheet mm), the ends of its edges that a click picks (`"point": "start"` or `"end"`, the same candidates as `drawing_pick`'s; on a section the ends of its cut lines' pieces too; and where the straight line drawn for a circle seen edge on or a round face seen from the side ends in a corner) that lie on a line the view draws as visible and that the view sees (inside a detail's circle, outside a break), each place once; a view the model could not draw is left out |

### Picks on drawing views > Where a Break's clicks snap

The `drawing_pick` query takes `break` (`"horizontal"` or `"vertical"`,
the Break's direction) with `want: "snap"` (`drawing_break_snap.rs`); its
answer is, in this order:

1. On a view in line with its parent along that axis ([Breaks](#breaks)),
   a side of a band the parent takes out within `PICK_REACH` (3 mm of
   paper) of where this view shows that coordinate, or of the parent's
   break line for it (the line is drawn where the band closes, not where
   it lies): the nearest one. The answer's `at` is where this view shows
   the band's own side; `seen` is `"break_side"`, `pick` `{"break_side":
   {"view", "at", "side": "start" | "end"}}`.

2. Else the view's points, as any line's click.

3. Else, while the drawing's Snap to Grid is on, the click's coordinate
   along the direction on the sheet's grid (as `drawing_snap`'s `along`
   puts a break's side, [Snap to Grid](#snap-to-grid)): `seen` `"grid"`,
   `pick` `{"grid": true}`.

The application's Break tool asks with its Direction. While Snap to Grid
is on it asks `drawing_pick` first and takes a band side of the parent
(`seen` `"break_side"`); else it snaps the click to the sheet's grid along
its Direction, ahead of the view's points (`DrawingWorkspace::gridClick`).
Shift or Alt asks nothing: the click stays where it is.

### Picks on drawing views > Picks kept between picks

What a pick works out from a view alone is kept, so that a hover asked
again near the same place projects nothing and measures little:

- **The view's candidates** (`PickCandidates`): `drawing_pick` keeps a
  view's candidates in the drawing cache, by its bodies, spec, place and
  projection: the bodies' geometry, edges, bend lines, round faces, the
  curved faces' silhouettes and their outlines, section cuts and their
  ends; the grid of its visible lines; the parts of its automatic centre
  marks; and the outlines' extreme points along the view's axes (for a
  pick without a first pick, a held press or a quadrant snap). A section's
  cut lines' ends are matched to the points by where they lie.

## Hide one edge of a view

An edge given `shown` alone in `edit_drawing_line` is left out of one view,
or drawn there again, and nothing else of its lines is chosen (the
application's Hide Edge and Show Edge…):

- **The list.** The `drawing` query's view gives `hidden_edges` when it
  leaves out edges one by one, each `body`, `occurrence`, `edge`, `kind`
  (`line`, `circle`, `arc`, `curve`), `size` (a line's length, `40`; a
  circle's diameter, `Ø9`; an arc's radius, `R10`, in the sheet's units;
  null for another curve), `name` (the body's) and `occurrence_name` (its
  component's, null without one). Edges the design or the view has no more
  are left out of it, not of `lines_hidden`. `drawing_pick` with `pick` and
  `"want": "edge"` gives the lines of a hidden one (`items`), to mark it.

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

### Annotations on drawing views > Picks on drawing views

A pick may also be:

- **A point on a face** (`on_face`). A Datum Label click inside a planar
  face's outline, where the view sees the face face on and no edge, point
  or round face is within reach (`drawing_pick`'s `type` `datum`, or its
  `want` `datum`; `seen` `face`), picks the face with the point:
  `{"body", "face", "on_face": [u, v]}`, the point in the face's own
  coordinates (millimetres from its plane's origin along axes chosen from
  the plane's normal, in its body's coordinates), so it keeps its place on
  the face when the model or the view changes. The face nearest the eye
  wins. `on_face` is refused with an edge or a point.

- **An outline of a curved face** (`outline`, a point of it in its body's
  coordinates): a silhouette of a curved face other than a cylinder (a
  cone, a sphere, a torus, a free-form face) seen along the view's
  direction, as the geometry kernel works it out
  (`Kernel::face_silhouettes`, kept per body version and direction). A
  torus seen from the side keeps its tube's arcs either side of its axis
  (`side`); a silhouette on an edge's line is that edge. A silhouette that
  is a line, or a circle or an arc seen end on (a torus's outer and inner
  outlines seen along its axis and a sphere's outline are their circles,
  taken from the surface), is picked whole (`drawing_pick`'s `seen`
  `line` or `circle`); alone it makes what an edge of its kind makes. A
  silhouette of another curve is picked by its extreme points only. On
  every draw the outline is found again: of the face's silhouettes seen
  along the view's direction, the one nearest that point; when the face
  has none there any more the annotation is broken: `the outline of a
  curved face it was picked on is gone: the view no longer sees the face
  turn away there`. `outline` is a pick of a curved face alone (`an
  outline is a pick of a curved face alone`; with `point` `center`: a
  circle outline's centre).

- **Where a detail's circle cuts an edge** (`"point": "detail_start"` or
  `"detail_end"`): where a straight edge, an arc or a circle first enters
  the detail's circle along it from its start, or last leaves it before
  its end, found again on every draw from the edge and the circle, so it
  follows the model and a moved or resized circle. Where that end of the
  edge has come to lie inside the circle the pick is that end, as `start`
  or `end`, and its annotation is not broken. Off a detail (`only a detail
  view's circle cuts an edge`) and on anything but an edge picked alone
  (`where a detail's circle cuts an edge is picked by the edge alone`)
  they are refused; a free-form edge has none (its pick is its chord).
  Only real cuts are offered: `drawing_pick` offers them to a click as
  edges' ends are (a point wins over an edge near it), the pick list
  names them *Detail boundary point of Body1*, and `drawing_corners`
  lists them.

#### Annotations on drawing views > Picks on drawing views > What a click picks

`drawing_pick` and a command's picks given as sheet points use one
picker (`pick_at_from`, `pickable`). The candidates are the bodies' named
edges (`Kernel::edge_geometries`) and round faces
(`Kernel::face_geometries`, cylinders, their ends the body's circles on
their axis), the silhouettes and the cut lines' pieces above, projected
as the view sees them (a circle end on as a circle, from the side as its
diameter, tilted as the ellipse it is drawn as: [Circles seen
tilted](#circles-seen-tilted); a round face from the side as its axis
between its ends), and the lines the view draws ([Picks of drawn
lines](#picks-of-drawn-lines)).
A point (an edge's end, a circle's centre, an extreme point, a crossing a
dimension takes) within 2 mm of paper comes first (a circle or an arc
nearer the click may come before it: "Which comes first" below), else an
edge or a face within 3 mm, of what the type wants: an ordinate a point, a
circle's rim or a round face giving its centre; an angle a straight edge,
a circle or an arc seen edge on, a free-form edge drawn as a straight line or a centre
line the view draws; a radius, a diameter and a centre mark a circle or a
round face; a hole callout a circle or a round face. Picks as near as one
another (within 0.25 mm of paper) are told apart by the view: the one the
projection draws as a visible line first, then the one nearest the eye.

**Snapping points** (`"want": "snap"`, the clicks of Line, Arc, Circle,
Rectangle, Section View's line and Break's sides): the nearest edge end,
straight edge's middle (`"point": "center"` of the edge) or circle's or
arc's centre within 3 mm of paper, any of them whether drawn or not; with
`"quadrants": true` (Line's, Arc's, Circle's and Rectangle's clicks and a
drawn item's end dragged) also the points of the circles and arcs the view
sees end on along the view's x and y (their quadrants; an arc's where its
sweep reaches them), where no edge's end already lies, as picks with
`extreme`; with none of them there, the click's foot on the nearest centre
line within 3 mm: a round face's axis seen from the side, a line of a
centre mark the view draws, and with `quadrants` a centreline
annotation's line, its pick the point along it with `along`
(`center_line: true`, the line first among its `items`; where the line's
pick cannot say so, the centre or the face). A circle or an arc seen end
on that `drawing_pick` gives (any `want`) lists its centre among its
`items` (`{"point"}`). A Break's click (`break`: `"horizontal"` or
`"vertical"`, with `want` `snap`) on a view in line with its parent along
that axis takes first a side of a band the parent takes out, within 3 mm
of paper of where this view shows that coordinate or of the parent's break
line for it (`seen` `"break_side"`, `pick` `{"break_side": {"view", "at",
"side": "start" | "end"}}`), else the view's points, else, while the
drawing's Snap to Grid is on, the click's coordinate along the direction
on the sheet's grid (`seen` `"grid"`, `pick` `{"grid": true}`;
`drawing_break_snap.rs`).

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

### Annotations on drawing views > Hole callouts on drawing views

A drawing annotation of the type `hole_callout` writes a hole's size
information on a leader note, picked on the view instead of a hole table:

- **Its pick** is one circle seen end on, or a round face seen from the
  side, of a hole, picked as a centre mark's is (`drawing_pick` with
  `"type": "hole_callout"` wants a circle or a round face). `at` is where
  its text goes; it is drawn as a note is, the text on a shoulder at the
  end of a leader with an arrow, in the drawing's letters (`height`: its
  own).

### Annotations on drawing views > Centre marks, centrelines and extensions

A centre pattern and an edge extension are refused when they cannot be
drawn when added (a straight edge for a pattern, parallel edges), and
broken when their picks are gone or no longer draw them. Undo steps `Add
centre pattern 7 to Drawing1`, `Add edge extension 8 to Drawing1`.
`drawing_pick`'s `type` picks circles for the first, straight edges for
the second.

### Annotations on drawing views > Lines, arcs, texts, rectangles and hatches

- **References in a view** (`refs`): a line or an arc with a `view` may
  refer to the points of the model its clicks snapped to, one per point
  of `points` (a line's two ends; an arc's centre, start and end), each
  the `pick` a `drawing_pick` with `"want": "snap"` answered for that
  click (an edge's end, a straight edge's middle, a circle's or an arc's
  centre: a pick with `point`, an extreme point, a quadrant, a point along
  a centre line) or `null` where the click snapped to nothing (a pick
  alone does not find a centre line's foot again). Each given pick is
  checked on the view: refused when it is a whole edge or face (`its
  second end refers to a point of the model: …`), when the view does not
  show it, or when the point is not where it lies (an arc's end: not in
  its direction from the centre). The points are kept as drawn. On every
  draw each reference is found again on its view (as an annotation's pick)
  and the item drawn there: a line's ends; an arc about its centre, its
  radius from its start point, its start and end angles from its start
  and end points (`end` gives the direction only). Points without a
  reference keep their view coordinates. A reference that is not found
  (its edge gone, or not seen by the view any more), or references that
  fall together, leave the item drawn at its stored points, its entry
  `broken: true` with `error` and a warning notice in words (`the point its
  second end refers to is no longer in the view; it is drawn where it was
  placed`), and a line of the sheet's `warnings` (`line 4 on view 1: …`).
  A reference may be an end of another line drawn in the view (`"drawn":
  {"kind": "view_line", "line": 9}` with `"point": "start"` or `"end"`):
  the item follows that line. One that leads back to its own item, its own
  line's end or through other lines' references, is refused, nothing
  changed (`its second end would refer back to itself, directly or through
  other lines: refer it to a point of the model`); a file that holds one
  opens, and each line of the loop is drawn at its stored points, broken
  (`its second end refers back to itself, directly or through other lines;
  it is drawn where it was placed`). A line outside the loop that refers to
  one in it follows it where that is drawn.
  Edits keep the references when the pen changes; an item that refers is
  edited where it is drawn: given new `points`, a point left where it was
  keeps its reference and a point moved drops its own, unless `refs` comes
  with the `points` (then those, checked as when added; the application's
  end handles send the dragged point's snap, or `null`, and the others'
  references as kept, in one undo step); a `move` (a drag of the whole
  item) drops them all. `refs` alone, on the sheet, or on a text or a
  hatch is refused. Paths and names of the references follow the design
  as annotations' picks do. Files: a line's `from_ref` and `to_ref`, an
  arc's `center_ref`, `start_ref` and `end_ref`, each left out when none.

**The application.** Line drawn In the View Clicked turns its second end
onto 0°, 45°, 90° and their multiples from its first within 4°, or along
the last straight edge the pointer passed over (a `drawing_pick` with
`"want": "line"` while no point is near) or square to it, the angle beside
the pointer (logged `Drawing point 2 at X,Y (at 90 degrees)`); a point
snap and Snap to Grid win over the angle, Shift (Alt where the desktop
leaves it) places it as clicked. A selected or hovered drawn line or arc
is marked along its own path (`Drawing annotation 3 marked along its path,
handles at …`); selected alone, a drag on an end handle moves that end
alone, snapping as Line's clicks do, logged `Drawing annotation 3 end 1
dragged to …`. See app/COMMANDS.md.

### Drawing annotations' commands and queries > `edit_drawing_annotation`

Code: `edit_drawing_annotation`, `retyped`, `EditAnnotationCommand::kind`
and `view` (`core/model-api/src/drawing_annotations.rs`). Tests:
`core/model-tests/drawing-views/src/reattach_4574_tests.rs` (a dimension's
tolerance, format, line and text offsets kept with a new second pick,
undone in one step; a note's text kept where it stands with its arrow on
another edge; a weld symbol's welds kept; `drawing_pick` of a pick, of one
the view does not find, and its refusals),
`core/model-tests/drawing-views/src/reattach_5246_tests.rs` (a linear
dimension between two points re-attached with Auto to a hole, a diameter,
undone to the linear one in one step, and to a single edge, its length;
the type kept where the picks fit it, a Radius given; a dimension and a
note moved to another view, the note's text where it stands, moving with
its new view; the refusals), `tools/ui-drawing-reattach-test.sh`.

### Drawing annotations' commands and queries > `drawing_pick`

**Prepared ahead.** `drawing_pick` keeps a view's candidates in the
drawing cache (by its bodies, spec, place and projection); a failed
projection is not asked again until what it shows changes (a cancelled one
is). `prepare: true` (no `at`; `view` optional) works out the sheet's
views' picks ahead and answers `{"prepared": n}`; the application asks it
in a job when an annotation tool starts (`drawing_annotations/pick_cache.rs`;
tests `drawing-views/src/pick_reuse_4888_tests.rs`,
`cli.drawing_pick_reuse_reported`).

```json
{"query": "drawing_pick", "drawing": "D1", "view": 1, "at": [150.2, 153.4],
 "want": "snap", "quadrants": true}
```

Code: `PickQuery`, `drawing_pick_json`, `DrawingAnnotationsLocal::pick_choices`
(`core/model-api/src/drawing_annotations.rs`). Tests: the pick tests of
[What a click picks](#what-a-click-picks), `line_style_tests.rs`
(`a_picks_mark_carries_the_pen_of_the_lines_it_lies_on`),
`app/tests/drawing_sheet_view.cpp` (the mark's width at two zooms).

## Linear dimensions aligned to an edge

- `add_drawing_annotation`: `reference` is a pick or a sheet point `[x,
  y]` on the edge (found as `drawing_pick` with `"want": "line"` finds
  it). Refused in words: no straight edge at the point ("no straight
  edge there to set the direction: …"), a curved or end-on edge, an edge
  direction without `reference` ("a dimension parallel or perpendicular
  to an edge needs that edge: …"), `reference` with another direction
  ("only a dimension parallel or perpendicular to an edge keeps a
  reference edge"), and an ordinate along either ("an ordinate dimension
  measures along the view's x or y"). A baseline or chain series with
  them gives each of its dimensions the edge. On a view from an angle
  they are refused as horizontal and vertical ones are.

## Annotations of what is drawn on the sheet

**`drawing_pick` with `"view": 0`** answers on what is drawn on the
sheet (`pick` and `tangent` are refused there):

```json
{"query": "drawing_pick", "drawing": "D1", "sheet": 0, "view": 0,
 "at": [60, 40.4], "want": "dimension"}
```

answers `{"view": 0, "pick": {"item": 1}, "seen": "line", "at": [60, 40],
"items": [...], "drawn": "line", "drawn_item": "line"}`, with `alone`
(and `next`, the words of what comes after) for the Dimension tool's
Auto. A point within reach (an end, a center) is taken before the curve
it is on, where `want` takes points; `"want": "point"` takes a circle's
center by its rim. `drawn` says what was found: `end`, `middle`,
`center`, `line`, `arc` or `circle`. Nothing in reach: `"pick": null`.

**`add_drawing_annotation`** without a `view` (or with `"view": 0`), on a
`sheet`, of the type `dimension`, `linear`, `angle`, `radius`,
`diameter`, `center_mark` or `centerline`, takes drawn picks, or sheet
points `[x, y]` found as `drawing_pick` finds them:

```json
{"cmd": "add_drawing_annotation", "drawing": "D1", "sheet": 0,
 "type": "dimension", "picks": [{"item": 1}], "at": [60, 30]}
```

- `dimension` (Auto): one line, its length (kept as its two ends); one
  arc, its radius; one circle, its diameter; two crossing lines, their
  angle; otherwise the distance between the two picks. `along`
  (`horizontal`, `vertical`, `aligned`) as for a view's dimensions; by
  default the place `at` chooses it.

- `angle` needs two lines that are not parallel; `radius`, `diameter` and
  `center_mark` a circle or an arc (its center pick counts); `centerline`
  two parallel lines or two circles.

- Refused in words: nothing drawn at a point ("nothing drawn on the sheet
  there: …"), a drawn pick together with a view's pick, a point alone,
  picks that make no such annotation.

- The undo label: `Add dimension <id> to <drawing>`.

## Leaders and offsets between a sheet's views

Each point is one of:

- a **design view's pick** (`{"view": 1, "pick": {…}}`, as the
  `drawing_pick` query answers it, a point along a centerline too), or a
  click on it (`{"view": 1, "at": [x, y]}`: the pick nearest it); found
  again through the view's projection whenever it is used, so it
  follows the model and the view;

### Leaders and offsets between a sheet's views > Circles seen tilted

A circle or an arc whose plane is neither square to the line of sight nor
along it (any circle of an isometric view that is not square to it, a
hole in an inclined face) is drawn as an ellipse, or an arc's part of one,
and seen as that ellipse (`Seen::Ellipse`, `SeenEllipse`; a plane within
1e-4 of the line of sight, as a sine, is edge on, `annotate::EDGE_ON`):

- **Marked** by the ellipse: `drawing_pick` answers `"seen": "circle"` and
  one item, `{"polyline": [[x, y], …], "closed", "pen"}`: points of the
  outline whose chords lie within 0.01 mm of paper of it, `closed` true for
  a whole circle (its first point is not repeated) and false for an arc,
  from one end to the other. Its centre is not among the `items`.

### Drawing sketches on a model space view > `drafting_viewport_curve` query

Its answer for a line of a block reference:

- `drafted`: what names it, null with nothing there (then no `seen` and no
  `items`). `seen`: `line`, `arc` or `circle`. `items`: the curve on the
  sheet, as `drawing_pick` marks an edge.

## Picks on the legs of an angled section

`drawing_pick` gives it, and an annotation keeps it. A pick given without it
is the first leg's that shows what it names; where the leg of a kept pick no
longer shows it (the section's line was moved), the first leg that does
stands in. An offset section draws the model once, unturned: its picks have
no `leg`.

## Near and far sides of two rounds

A linear dimension measures between two circles, arcs or round faces to the
near or the far side of each, chosen apart: from the top of one arc to the
top of another, a wall between concentric circles, the overall height of
two holes. A pick of a round picked whole keeps its side in `tangent`:

- **`drawing_pick`** with `tangent` `near` or `far` answers such a pick when
  neither `from_edge` nor `from` is given, or when `other` (the pick made
  already, or for `pick` the one after it) is a round: `seen` the round,
  `tangent` the side, `at` the point clicked, `items` the round without its
  centre.

#### 2D drafting > Snaps and tracking > `drafting_snap`

- `sheet_snaps` (default false; the application sends it on a sheet):
  the point also snaps to what the sheet's views show of the model, as
  the sheet's Line does (`drawing_pick` with `"want": "snap"` and
  `"quadrants": true`), within the aperture: an edge's end (`endpoint`),
  a straight edge's middle (`midpoint`), a circle's or an arc's `center`
  and its `quadrant`s, whichever snaps run, while the object snaps are
  on; with an override the nearest of its kind, though a point of
  another kind is nearer. The nearer of such a point and the space's own object
  snap holds; the answer's `view` is the view it is of. Where no object
  snap holds and the drawing's Snap to Grid is on (`snap_grid`, `grid` of
  `edit_drawing`), the point lands on the sheet's grid (`guide` `grid`),
  before polar tracking and tracking; with ortho it slides along its
  axis onto the grid.
