{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "drawing",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/drawing.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/drawing.json)

Drawings in the design

## Native reference text

## Drawings in the design

Drawings kept in the design (mitcad#707, phase 1;
`core/model/src/drawing/def.rs`, `document/drawings.rs`,
`api/drawings.rs`): the root's and each component's Drawings folder.
A drawing is a definition only: its sheets and their views, each with its
place on the sheet, scale, style, label and subject. The lines are
projected from the model whenever the drawing is asked for, so a drawing
follows the model; nothing computed is stored. A drawing of a component
shows that component in its own coordinates and belongs to it: a copy of
the component (Paste New, Insert Component as a copy) brings copies of
its drawings, with their bodies and occurrences mapped, and deleting the
component deletes them. A component a feature made (a new-component
operation, a component from bodies) that is filled into an existing
empty component (`move_made_component`) moves its drawings there (a
name the folder has gets the next free one); an edit that would remove
it (the feature no longer a new-component operation) is refused while
it has drawings (`Component1 has drawings in its Drawings folder;
delete them first, or keep the new-component operation`), as while it
has features or occurrences; deleting the feature keeps it, with its
drawings, as a plain component. Dimensions, centre marks, notes and
symbols on views: *Annotations on drawing views* (phase 2).

Ids: a drawing is `D<n>` (`uid`), named uniquely in its folder
(`Drawing1`); commands take the id or a name only one drawing has. Its
sheets are numbered from 0 in their order; its views have ids from 1,
unique in the drawing. Points on a sheet are millimetres of paper from its
lower left corner.

| Command | Fields | Result |
|---|---|---|
| `add_drawing` | `component` (uid or name; the root when left out), `name` (the next free `Drawing<n>`), the first sheet's `size`, `orientation`, `projection`, `title_block`, `units`, `annotations` (below), `layout` (instead of an empty sheet: `export_drawing`'s fields without `path` and `format`, laid out as the export lays them out; the root's only) | `drawing`, `name`, `component`, `sheets`, `warnings`; undo step `Add Drawing1` |
| `edit_drawing` | `drawing`, `name` | undo step `Rename Drawing1` |
| `delete_drawing` | `drawing` | undo step `Delete Drawing1` |
| `add_drawing_sheet` | `drawing`, `sheet` (where it goes; the end), `name` (`Sheet<n>`), and the sheet's fields; the others are the last sheet's (not its views, linked views, text notes and what is drawn on it, mitcad#742) | `sheet`; undo step `Add Sheet2 to Drawing1` |
| `edit_drawing_sheet` | `drawing`, `sheet` (0), and the fields to change | undo step `Edit Sheet1 of Drawing1` |
| `delete_drawing_sheet` | `drawing`, `sheet`; refused for the last one | undo step `Delete Sheet2 of Drawing1` |
| `add_drawing_view` | `drawing`, `sheet` (0), `type`, and the fields of its type (below) | `view`; undo step `Add view 3 to Drawing1` |
| `edit_drawing_view` | `drawing`, `view`, and what changes (below) | undo step `Move view 3 of Drawing1` (a move alone) or `Edit view 3 of Drawing1` |
| `delete_drawing_view` | `drawing`, `view` | `deleted`: the view and the views that come from it; undo step `Delete view 3 of Drawing1` |

The commands change no geometry and recompute nothing; nothing changed is
no undo step.

**The views' projections in answers** (mitcad#1033). A drawing command
(above, and the annotation, revision and template commands) and the
`drawing` query answer with `projections` when their work asked for any
view's projection: one entry per view, `{"view": 1, "bodies": 1, "ms":
2252.7, "cached": false, "polygonal": false}`: how many bodies the view
shows (a view of the
design: the bodies it recorded, shown in the 3D view when it was placed,
mitcad#1293),
whether the kernel projected them (`cached` false, its milliseconds) or
the projection came from the document's projection cache (`cached` true,
the lookup's milliseconds), and whether the projection was made from a
triangulation (`polygonal`: the quick path, `exact` above, or the
`polygonal` style) instead of the exact edges, for some of its bodies at
least. A move projects nothing: the cache's key is
the bodies' shape versions and placements and the view's direction and
style, never its place on the sheet; a projection made from a
triangulation is kept by the view's scale too (its lines follow it,
mitcad#1671), so a new scale projects such a view again, never an exact
one. The application writes one line of
each to its log (`Drawing projection of view 1: 1 bodies, 2252.7 ms,
projected exactly`, `…, projected from a triangulation`, or `…, from the
cache`).

**Projected once, inside the command** (mitcad#1997). A view added or
edited is projected at the scale it keeps inside its command:
`add_drawing_view`, `edit_drawing_view` (all but a move or a label's
move) and `edit_drawing_sheet` (when its projection method turns views)
work their sheet out before they keep it, so the `drawing` query after
them takes every view from the cache, and the work is the command's job
in the application (its progress after 400 ms, its Cancel). A base view's
scale that fits the sheet (`"fit"`, left out, or `"parent"` on a base
view) comes from the boxes of its bodies seen along it, not from a
projection: the view is projected once, at that scale (only a kernel
without bodies' boxes projects it first to measure it). In a job the
kernel's projection is given up on a Cancel (OCCT's hidden-line removal
looks at no progress, `core/ffi/src/kernel/abandon.rs`) and the command
is refused (`the computation was canceled`), the drawing as it was; the
kernel's time limit (300 s, `MITCAD_KERNEL_TIME_LIMIT`) gives a
projection up too, and the view is then not drawn (its `error`). For
tests the job's delay (`RecomputeMonitor::set_test_delay`; the
application's `MITCAD_TEST_RECOMPUTE_DELAY_MS=add_drawing_view=3000`)
holds each projection that long, ending early on a cancel.

**A view of many bodies** (mitcad#1997). The bodies' boxes that fit a
base view to its sheet (`Kernel::bounding_boxes`), the boxes that split
a view between the exact and the quick path, and the quick path's copies
and triangulations are made body beside body on the kernel's threads,
each as it would be alone, so the lines are those made one body after
another. The automatic centre marks find the visible lines near each
circle through a grid of the lines' boxes instead of measuring every
line for each point. The bodies an occurrence moves are placed beside
each other too (`Kernel::transform_shapes`, mitcad#2021: each the copy
`transform_shape` makes alone), and the hiding pass of the polygonal
hidden-line removal runs on the kernel's threads, each segment tested
only against the faces near it (OCCT port patch 1810), its lines the
same: a view of 884 bodies placed them in 0.2 s instead of 2.7 s and hid
its lines in 0.5 s instead of 7 to 8 s. What stays on one thread is the
removal's setup (`HLRBRep_PolyAlgo::Update`, about 1.3 s there).

**The triangulation follows the view's scale** (mitcad#2014). The quick
path's triangulation keeps its lines within 0.02 mm of the edges on the
sheet (`SHEET_DEVIATION`, by its deviation in model millimetres), and
the angle between two of its chords along a round edge
(`ViewSpec::quick_chord_angle`) is 0.2 radians on a view at full size or
larger, that divided by the scale on a reduced one, up to a twelfth of a
turn from 1:3 on: a round edge stays an arc to the fitting of the lines
(a whole circle five points at least, a quarter of one three chords),
and a reduced view no longer triangulates its round faces that are small
on the sheet more finely than it draws them. A view of 884 bodies at
1:17 went from 67 s of hidden-line removal to about 9 s (writing its
drawing from 78 s to 16 s), its lines the same on the sheet.

**Sheets.** `size`: `A4` (default) … `A0`, `ANSI_A` … `ANSI_E`;
`orientation`: `landscape` (default) or `portrait`; `projection`:
`third_angle` (default) or `first_angle`; `title_block`: `title` (the
component's name, or the design's: the query's `title`, else the root's
name unless it is `Root`), `number` (the drawing number; without one the
block names the bodies drawn), `author` (`DRAWN BY`; without one `MADE
WITH Mitcad`), `date` (today's when drawn); `""` clears a field;
`units`: a length unit symbol (the design's when left out, `""`);
`annotations`: `{"dimensions", "hole_table", "sketch_dimensions"}`,
File › Export Drawing's automatic annotations (all off for a new drawing;
those of its options for one laid out). A drawing of several sheets
numbers them in the title block (`A3 1/2`).

**Views.** Each view has a `place`: where its anchor lies on the sheet,
the component's origin as the view sees it (a detail's centre), so views
that share an axis share a coordinate of their places at the same scale.

| `type` | Fields when added | What it shows |
|---|---|---|
| `base` | `direction` (`front` (default, from -Y), `back`, `top` (+Z), `bottom`, `left`, `right` (+X), `iso` (front, right, above), `iso_top_left`, `iso_bottom_right`, `iso_bottom_left`; `{"toward_eye", "x_axis"}`; or `{"toward_eye", "up"}`: the application's camera), `subject`, `at` (where its box's middle goes; the sheet's middle, moved right clear of the other views; a view placed for itself is moved on while it overlaps another, then the other way, never out of the sheet's area for views, and stays where it would go, overlapping, when there is no room), `scale` (`"fit"` or left out: the largest ISO 5455 scale at which it takes two fifths of the sheet at most each way) | the subject from that direction |
| `projected` | `parent`, `side` (`right`, `left`, `above`, `below`, or a corner `above_right`, …; from `at` when left out), `at` (where its box's middle goes; beside its parent, moved away from it clear of the other views, never back past it: with no room that way it stays beside its parent, overlapping) | an orthographic view seen from that side of its parent (third angle) or from the opposite one (first angle); at a corner, the view from that corner (an isometric view of a standard one) |
| `section` | `parent`, `line` (two sheet points on the parent), `flip` (look the other way), `bounded` (false: the whole plane; true: limited to the line, mitcad#2479), `section_type` (`view`: what lies in the plane and behind it; `cross_section`: only what lies in the plane, mitcad#3892), `placement` (`removed`; `revolved`: a cross-section turned onto its line on the parent, its `at` not used, mitcad#3892), `letter` (the next free: A, B, … without I, O, Q), `hatch` (true), `at` (where its box's middle goes; beside its parent on the side it is seen from in third angle, on the other side in first angle, clear of the other views, moved away from its parent only) | the parent's subject cut by the plane through the line and the parent's direction; what lies on the normal's side (left of the line as drawn, `flip`: right) goes and the view looks at the cut along -normal; the line, its arrows and letters are drawn on the parent |
| `detail` | `parent`, `center` (a sheet point on the parent), `radius` (sheet millimetres on the parent, 10), `letter`, `at` (where its centre goes; right of its parent, clear of the other views, moved away from its parent only) | what the parent shows inside the circle, projected in the detail's own style as its parent looks (a detail of a section cut by the section's plane), at twice the parent's scale unless given; the circle and its letter are drawn on the parent |

Every view also takes `scale` (`"1:2"`, `"2:1"`, a number; a projected
and a section view take their parent's when left out), `style`
(`{"hidden_lines", "tangent_edges", "shaded", "polygonal"}`; a view other
than a base view takes its parent's when left out; an isometric view and
a section show no hidden edges; `shaded` fills the faces under the
lines from the kernel's triangles, each body in its display colour
(a face with an appearance of its own in that one's, a body without an
appearance in the neutral body colour) lit smoothly across curved faces
([Shaded views in colour](commands.md#shaded-drawing-views-in-the-bodies-colours-mitcad2660)); `polygonal` projects a
triangulation, as every view of bodies with free-form faces or many
B-spline edges is projected anyway, `export_drawing`'s `exact` above,
mitcad#962, mitcad#1033) and `label` (written under the
view; a section's `SECTION A-A` and a detail's `DETAIL B (2:1)` when left
out). A base view's `subject`: `{"type": "design"}` (default: every body
of the drawing's component and its occurrences that the 3D view shows
now, recorded as the view's `bodies`, below),
`{"type": "occurrence", "occurrence": "O2/O5"}` (every body of that
occurrence, a path from the drawing's component, and of its
occurrences), `{"type": "bodies", "bodies": [{"body": "F2.b0",
"occurrence": "O2"}]}` (each where the occurrence places it, or wherever
the design places it when `occurrence` is left out), `{"type":
"flat_pattern", "body": "F3.b0", "occurrence": "O2", "bend_notes":
false}` (a sheet-metal body's Flat Pattern, its developed blank with its
bend lines: *Flat Pattern views*, mitcad#2280). Views of other
types show their parent's subject.

**A drawing keeps what was put into it** (mitcad#1293, GitHub #144).
Visibility in the 3D view decides nothing a view draws: a view placed
with the whole component (`design`, the default) records the bodies
shown at that moment, each with its occurrence (none for the
component's own bodies), so that hiding or showing in the 3D view later
does not change it and a component added later does not appear in it;
more comes in only by editing the view (`edit_drawing_view` with
`subject`: the application's Shows list). `edit_drawing_view` with
`"subject": {"type": "design"}` records what the 3D view shows then
(the application's Update from Model; undo step `Update view 1 of
Drawing1` when nothing else changes); with nothing of the component
shown it is refused (`nothing of the design is shown in the 3D view: …`)
and the view keeps its subject. Its projected, section and detail views
follow, as they show their parent's subject. A recorded body or
occurrence that is deleted from the design leaves the view drawing the
rest with a warning naming it (`warnings` of the view, `the occurrence
O3 is gone`, `the body F9.b0 is gone`, and the sheet's `view 1: …`);
only a view with nothing of its subject left is not drawn (`error`).
A design file written before mitcad#1293 has no `subject` on such views
(the whole component, as the 3D view showed it): the first recompute
after it is read pins each of them to the bodies shown then, no undo
step and no change to save (a save writes the list), and the `recompute`
command's answer has one `info` notice per drawing pinned (`Drawing1 now
keeps what its views showed when the design was opened (2 bodies):
hiding, showing or adding components no longer changes them`;
`Document::take_drawing_notes`). The title block's material and mass are
those of the bodies the drawing's views show (its component's shown
bodies while it has no view). File › Export Drawing's layout records
its bodies where the 3D view shows them (wherever the design places
them when nowhere).

`edit_drawing_view` takes `place` (the anchor's new place) or `move`
(`[dx, dy]`, a drag), `scale` (`"parent"`: the parent's again; a base view, which has no
parent, takes the one that fits the sheet, as `"fit"` does), `style`,
`label` (`""`: the default), a base view's `direction` and `subject`, a
projected view's `side`, a section's `letter`, `hatch` and `flip`, a
detail's `center` and `radius` (on the sheet) and `letter`, `breaks` (all
of them, `[]` none) or `add_break`, and `aligned`. A view that moves
takes the views that come from it along. A projected or section view is
kept in line with its parent (`aligned`, true): one beside its parent
keeps its parent's y, one above or below its x (a section the axis its
view shares with the parent's; a view of a detail lines up with the
detail's centre); `"aligned": false` lets it go. A break:
`{"direction": "horizontal" | "vertical", "from": [x, y], "to": [x, y],
"gap": 6}`, two sheet points whose coordinates along the view's x
(horizontal) or y (vertical) bound the band taken out; the two sides
close up to `gap` millimetres of paper with a break line at each. A
break is its own view's: the views in line with it keep their length.

Refused: a parent that is not an earlier view of the sheet, a subject on
a view other than a base view (a laid out section without a parent keeps
its sheet's bodies as its own), a section line of no length, a detail
circle of no size, overlapping breaks, a field the view's type does not
have, `"fit"` for a view other than a base view, an unknown unit, two
drawings of a folder with one name, the last sheet's deletion and a
drawing of a linked component. Turning a view that has sections or
details drawn on it or on a view from it (a base view's `direction`, a
projected view's `side`, a section's `flip`, the sheet's `projection`)
was refused until mitcad#729; they now follow it (*Drawing defaults,
sketches, patterns and turned views*).

The `drawings` query lists the drawings: `drawing`, `name`, `component`,
`component_name`, `exported`, `sheets` (`name`, `size`, `views`: their
count). `exported` numbers the drawings `add_drawing` laid out from a
`layout`, in the order they were made (1, 2, …; 0 for the others): File ›
Export Drawing offers the highest one first and writes it as it is
(mitcad#725). A drawing is never laid out again: what was made on it by
hand stays.

The `drawing` query (`drawing`, `sheet` (0), `geometry` (true), `title`,
`cached` (false)) gives the drawing's `sheets`, each with `name`, `size`, `orientation`,
`projection`, `width`, `height`, `title_block`, `units`, `annotations` and
`views`: `id`, `type`, `parent`, `place`, `scale` and `scale_text`,
`own_scale`, `automatic_scale` (what it would be without its own: its
parent's, twice that for a detail, 1:1 for a base view), `style`,
`own_style`, `no_hidden_lines` (why the style's `hidden_lines` draws
nothing in it: `"isometric"` for an isometric view, `"section"` for a
section, also for a detail of one; null when the style decides;
mitcad#2447), `label`, `aligned` (`"x"`, `"y"` or null), `breaks`, and a
base view's `direction` and `subject`, a projected view's `side`, a
section's `letter`, `hatch`, `span` and `bounded`, a detail's `letter` and `circle`
(`center` and `radius` on the sheet). The sheet asked for is drawn: each
view's `box` on the sheet (null when it shows nothing), a base view's
`warnings` (the recorded bodies and occurrences that are gone, the rest
drawn, mitcad#1293), or `error` (why
it is not drawn: `the body F9.b0 is gone` when nothing of its subject is
left, `the occurrence O3 is gone`,
`its parent, view 2, is not drawn`, a kernel failure) with `broken` and
a 30 mm `box` about its place, so that it can be picked and deleted; the
sheet's `scale` (the first base view's) and `warnings`, and
with `geometry` its `groups` as the export writes them (`class`, `id`,
`items`: `{"line": [a, b], "pen"}`, `{"arc": {"center", "radius",
"start", "end"}, "pen"}`, `{"polyline": points, "closed", "pen"}`,
`{"fill": points}`, `{"shade": points, "from", "to", "colors"}` (a
linear gradient: `colors[0]` at `from`, `colors[1]` at `to`, sRGB 0–1,
mitcad#2660), `{"text", "at",
"height", "angle", "anchor"}`; pens `thick`, `extra_thick`, `thin`,
`hidden`, `hatch`, `chain`, `frame`, and for lines and arcs drawn by
hand `dashed_thick`, `dashed_extra_thick`, `chain_thick`,
`chain_extra_thick`, mitcad#1447) and `pens`, the writers' widths and
dashes of those pens in sheet millimetres (`{"thick": {"width": 0.35,
"dashes": []}, "extra_thick": {"width": 0.7, …}, …}`, mitcad#1112 and
mitcad#1402: the application draws the sheet with them). Groups: `view` (`id` `view-front`, … by its direction,
`view-section`, `view-detail`, else `view-V<id>`), `view-label`,
`section-line`, `detail-circle`, the automatic annotations' groups,
`frame`, `title-block`. Each view drawn names the `group` of its lines
(`view-front`, mitcad#1997: the application draws them scaled while a
new scale is worked out).

With `cached` (mitcad#1997) the sheet is drawn only from the projection
cache: when a view of it would need the kernel (a projection or a shading
the cache does not have: a model change, an undo, a drawing opened), the
answer is the drawing with its `sheets` listed but the one asked for not
drawn (no `box`, `group`, `scale` or `groups`), with `"uncached": true`
and no `projections`; the kernel is not asked. The application asks so
first and draws such a sheet in a job of its own.

How a view is worked out: a base view's subject is found in the drawing's
component at the timeline marker (`Document::instances` below the
component's first placement, moved into its coordinates); the kernel
projects it (`Kernel::project_view`, the drawing family: hidden-line
removal and sections by OCCT); the projection is kept in the document's
projection cache (the 64 used last) by the bodies' shape versions and
placements and the view's spec, so asking again projects only what
changed; the bodies' edges and faces that picks are found among are kept
by a bound of their own (4096 bodies, a body's newer version replacing its
older one), so a sheet of many bodies does not
throw them out on every draw. A detail is projected in its own style and cut to its circle,
and breaks take their bands out (`mitcad_model_drawing::clip`: lines and
polylines cut where they cross, arcs split at the circle or, across a
break, as polylines, cut faces clipped as polygons), all in Rust on the
projected lines. A shaded view's faces are those that face the eye (a
mirroring placement turns their triangles over). The sheet is then drawn
by the export's code (`mitcad_model_drawing::compose::render`); each view tags the
round holes of the bodies it shows, not those inside its breaks, and a
kernel failure finding a body's holes is a warning of the sheet.

Files: `"drawings": [{"uid", "name", "component" (unless the root's),
"exported" (when a layout laid it out), "sheets": [{"name", "size", "orientation", "projection", "title_block",
"units", "annotations", "views": [{"id", "kind": {"type": "base",
"direction"} | {"type": "projected", "parent", "side"} | {"type":
"section", "parent", "origin", "normal", "span", "letter", "hatch"} |
{"type": "detail", "parent", "center", "radius", "letter"}, "place",
"scale", "style", "label", "subject", "breaks", "aligned"}]}]}]`, left
out when there are none and each field at its default left out; the
comparison of versions lists drawings by id with their changed fields
(`sheets[0].views[1].place`). Since mitcad#1293 every base view (and a
laid out section without a parent) is written with its `subject`, a view
placed with the whole component as `{"type": "bodies", "bodies": [{"body",
"occurrence"}, …]}`; a view without one, which only older files have, is
pinned when the design is read and recomputed (above), and older MitCads
read the list as chosen bodies.

Classes: the commands and both queries are the model's (`classes.rs`).
`export_drawing` with `drawing` writes one (*Drawings*); `mitcad-cli
export-drawing <design> <out> --drawing D1 [--sheet N]` too (the sheet
from 1; the options that lay out a new drawing are refused with it).
Tests: `core/model-tests/drawing/src/stored_tests.rs` (directions of projected and section
views; the definition, its checks and file form; views placed,
projected, cut and detailed; moves in line with parents; breaks; the
model changed under a drawing and projections kept; undo, the design
file, the comparison; refusals; a component's drawings copied and
deleted with it, and inserted with a design; a kept drawing exported; a
laid out drawing the same as the export's; the drawings laid out
numbered and one written again as it is, mitcad#725; per-body sheets;
hole tags
per view and under breaks; first-angle placement; a detail of a
section; sections and details on a broken view; the refusal to turn a
view; a view that cannot be drawn; a made component's drawings; a view
that keeps what it showed when placed and an older file's view pinned,
mitcad#1293),
the tests in `core/model-drawing/src/clip.rs`; `tools/ui-drawings-test.sh`,
`tools/ui-windows-drawings-test.ps1` (`app.ui-windows-drawings`);
`tools/cli/drawing-keeps-content-test.cmake` (`cli.drawing_keeps_content`),
`tools/ui-drawing-keeps-content-test.sh`,
`tools/ui-windows-drawing-keeps-content-test.ps1`
(`app.ui-windows-drawing-keeps-content`).


## Exploded views

**Drawings.** A base view of a drawing (`add_drawing_view`,
`edit_drawing_view`: `explode`, a view's name; `""` assembled again)
shows its subject at the explode's places, every step done: each body
moved by its occurrence's offset, and the trail lines as thin phantom
lines (ISO 128 type 05, narrow) cut by a detail's circle and breaks as
the edges are. Its projected, section and detail views show their base
view's explode (giving one of them `explode` is refused). The explode
view must be of the drawing's component. Balloons and the parts list work
on it as on an assembled view. The `drawing` query gives each view's
`explode` (its base view's). An explode view that is gone draws the view
assembled, with a warning.

## Flat Pattern views

- **Its direction is the pattern's.** The view looks square onto the
  developed solid along the pattern's frame where the body is placed:
  the view's x is the frame's x and its y the frame's y (the direction to
  the eye their cross product), so that it is the flat picture the cut
  sheet and the DXF draw, mirrored when the pattern is seen from the back.
  Whatever `direction` `add_drawing_view` is given is replaced by it (it
  is written as a given `{"toward_eye", "x_axis"}`); whenever the sheet is
  drawn it follows the pattern (a moved body, another fixed panel or
  side), and the `drawing` query's `direction` is the one it is drawn
  with. `edit_drawing_view` with a `direction` for it is refused (`a Flat
  Pattern view looks square onto its blank: its orientation follows the
  Flat Pattern`); its `scale`, `rotation`, `label`, breaks, style and line
  styles work as on any base view.

The `drawing` query gives a drawn Flat Pattern view `flat_pattern`:
`body`, `name`, `occurrence` (null for none), `size` (the blank's width
and height in the view, model mm), `bends` (how many bends have lines),
`up` and `down` (how many lines of each), `bend_notes`, and `bend_lines`,
each with its `bend` (`{"feature", "slot"}`), `piece`, `up`, `pen`
(`chain` or `phantom`), `angle` (degrees), `radius`, `line` (its two ends
on the sheet) and `note` (null with the notes off). In the design file
the view's `subject` is kept as given.

## Weld symbols on drawing views

| Command | Fields | Result |
|---|---|---|
| `add_drawing_annotation` with `"type": "weld"` | `drawing`, `view`, `picks` (one: an edge, a corner or a point, or a sheet point the view picks there), `at` (where the reference line starts, sheet mm), `weld` (below; a fillet on the arrow side when left out), `height` | `annotation`; one undo step `Add weld symbol 3 to Drawing1` |
| `edit_drawing_annotation` | `weld` (the whole symbol: what is not given goes), `move`, `at`, `picks`, `height` | `Edit weld symbol 3 of Drawing1`, `Move weld symbol 3 of Drawing1` |
| `propose_drawing_welds` | `drawing`, `view`, `members` (components of BUILD parts) and/or `picks` (annotation picks on the view, each the member its body is of); every joint the view shows when both are left out; `weld` (what each new proposal gets; a fillet on the arrow side when left out) | `annotations` (the new ids), `updated` (proposals whose edge was found again), `removed` (proposals of joints no longer there), `skipped` (`{"joint", "why"}`); one undo step `Propose weld symbol 3 in Drawing1`, `Propose 4 weld symbols in Drawing1`, `Update the proposed weld symbols of Drawing1`; nothing changed, no step |

- Both: a contour beyond the symbol, the finish's letter beyond it, blended
  toes as two small arcs; all around and the field weld's flag at the
  arrow's end of the line, the tail's fork and text at its other end.
  The group's class is `weld-symbol`; every part is a thin line, an arc,
  a filled flag or a text, so the PDF, SVG, DXF and DWG exports and prints
  carry it as drawn. The `drawing` query's `label` writes its welds in
  words: `fillet a5 (arrow side) / all around / 141`.

## The drawing book

A design keeps a **drawing book**: a print set of drawings that already
exist, of the design itself and of the designs it links (its linked
components' files; library parts are not offered), in the book's order,
with a title and an optional cover page. It keeps references, never
copies: each drawing by `source`, the linked design's file as its link
saves it (relative to the design's folder; left out for the design's own
drawing), and `drawing`, its id there, with `name`, its name when it was
chosen. Cut sheets are not offered. It is saved with the design
(`drawing_book`, when anything of it is set).

`{"query": "drawing_book", "base": "<the design file's folder>"}` (`base`
left out: the folder the design was read from):

| Field | Meaning |
|---|---|
| `title`, `cover` | as kept |
| `drawings` | the book's drawings in its order: `source`, `design` (the file's name; empty for the design itself), `drawing`, `name` (its name now, or as kept when it is gone), `sheets` (now; 0 when it is gone), `source_index` (its source in `sources`; null when its design is no longer linked), `problem` when it cannot be printed |
| `problems` | the drawings' problems: `Drawing1 is no longer in b.mitcad`, `Drawing1 of b.mitcad: b.mitcad is no longer linked in this design`, `Drawing1 of a.mitcad: cannot read a.mitcad: …`, `Assembly is no longer in this design` |
| `sources` | what can go into the book: the design itself first (`source` null), then each linked design once, in the order of the components that link it (several components or placements linked to one file are one source): `source` (the first link's path), `design`, `file` (the file it is followed to), `components` (the linked components' names), `drawings` (`drawing`, `name`, `component_name`, `sheets`), `problem` when the file is not followed (outside the project, mitcad#929) or cannot be read |

`{"query": "drawing_book_sheets", "folder": "<folder>", "base": "…",
"title": "<the design's name>"}` writes every sheet of the book's drawings
as an SVG file into `folder` (made when missing), in the book's order and
each drawing's sheets in theirs, drawn as `export_drawing` draws them: the
design's own drawings on a copy of the design (`title`: their title where
they have none of their own), a linked design's on the design read from
its file and evaluated on a kernel of its own (its file's name as that
title). No design changes. Result: `title`, `cover`, `drawings` (as the
`drawing_book` query's, `sheets` the sheets written) and `files` (`file`,
`source`, `design`, `drawing`, `name`, `sheet` from 1). Refused while the
book is empty ("the drawing book has no drawing; choose its drawings
first") or names a drawing that cannot be printed ("the drawing book
cannot be printed: Drawing1 is no longer in b.mitcad").

## A section limited to its line

`add_drawing_view` of a `section` takes `bounded` (false): limited to its
line. Then only what lies on the normal's side **and** within the line's
stretch goes (the prism of that stretch of the plane along the normal, as
deep as the part), and only that stretch of the plane is cut and hatched;
the rest of the part stays whole and is drawn as seen. A flange cut along
a radius from beyond its rim to near its middle shows the upper profile
hatched and the lower half seen from outside, its holes hidden. The mark
on the parent runs along the line as drawn. `edit_drawing_view` takes
`bounded` (true or false) for a section that has its line on a parent
(`view 3 has no line on a parent view to limit its section to`
otherwise); any other view refuses it (`view 1 has no section line`).
The `drawing` query gives a section's `bounded`.

## Parameters in drawings' texts

- **The value**, whenever the sheet is drawn (the `drawing` query, PDF,
  SVG, DXF and DWG exports, Print): a number in its unit as Edit
  Parameters shows it (`120 mm`, an angle's degrees as `15°`, a unitless
  number alone), a text parameter's text (`ACME`). Nothing is stored but
  the reference, so each drawing shows the parameters its own texts name,
  and a change of a parameter changes every sheet that shows it.

- **Kept as written.** The design file, `save_drawing_template` and a
  template's file keep the references; the `drawing` query's entry of a
  note or a text has its `text` as written (what its editor edits) and its
  `label` with the values.

## Cutting a cut sheet with a plasma torch

**The torch's settings** are kept with the cut sheet (`cutting` in the
file; the defaults when left out) and given by the `drawing` query of a
cut sheet as `cutting`: `feed` (mm/min, 2000), `pierce_height` (mm, 3.8),
`pierce_delay` (s, 0.5), `cut_height` (mm, 1.5), `travel_height` (mm,
10), `lead_in` (the longest lead-in, mm, 4), `units` (`millimetres` or
`inches`) and `line_numbers` (false). `add_cut_sheet` takes `cutting`
(each field left out its default); `edit_cut_sheet` takes `cutting` with
the fields that change (the others stay), one undo step `Edit CutSheet1`.
Refused in words: a feed of 0 or over 100000 mm/min, a cut height of 0 or
less, a pierce height below the cut height, a travel height not above the
pierce height or over 1000 mm, a pierce delay outside 0 to 60 s, a lead-in
outside 0 to 100 mm (`The pierce height must not be below the cut
height.`), and an unknown field.

**The cutting paths** (`cut_sheet_cutting` query: `drawing`, `cutting`
and `kerf` to try in place of the cut sheet's, nothing kept, `geometry`
(true)): each part's loops where it lies on the sheet, moved half the kerf
away from the material once (`cut_sheet::kerf_compensated`, as the DXF and
SVG exports move them; outer boundaries out, holes in), each a closed
loop of lines and arcs (mitcad#2570: the parts' lines stay lines and
their arcs and circles stay arcs about their centres, their radii grown
or shrunk by half the kerf; B-splines, polylines and an arc curving into
the part tighter than half the kerf as the lines of their points; where
an arc meets another piece at a corner the path turns about the corner
on an arc of half the kerf outside it, or both end where they cross
inside it; two lines meet mitred), put in order by
`mitcad_cam::sheet_cut::plan`: a loop only after
every loop inside it (a part's holes before its outer boundary; a part
lying in another part's hole, hole and all, before that hole), and of the
loops that may be cut the one nearest the torch, a loop of the part being
cut first. Each is cut with the part on the torch's right (outer
boundaries clockwise, holes counter-clockwise). The torch pierces in the
scrap off the middle of the loop's edge nearest to it (an arc's middle, a
whole circle's point opposite its start), along the edge's
normal, `lead_in` away or half the way to the next path the normal meets
or to the sheet's edge when that is nearer (a small hole is pierced in its
middle), and runs straight onto the loop. Bend lines and engraved and
scored marks are never cut.

The answer: `drawing`, `name`, `ready` (no problem), `problems`
(`{"message", "parts"}`: what keeps the sheet from being cut, in words
without names, ids or coordinates, and the parts it concerns), `process`
(`plasma`), `controller` (`grbl 1.1`), `settings`, `kerf`, `cuts`
(`order` from 1, `part`, `outer`, `pierce`, `start` (where the lead-in
meets the loop), `lead_in` and `length` (mm; an arc's length along it),
`arcs` (how many of its edges are cut as arcs, `G2`/`G3`; a whole circle
two), with `geometry` the `path` from `start` round to `start` in the
direction cut, its arcs as points along them), `pierces`, `holes`,
`cut_length` (the loops and lead-ins, mm), `travel_length` (the moves
with the arc off from the work zero and back, mm), `arc_time` (s: the cuts
at the feed and the pierce delays; the moves across depend on the
machine) and `left_out` (`bend_lines`, `marks`). The problems:

| Problem | When |
|---|---|
| `Two components overlap: move them apart.` | the parts' material overlaps (the layout's warning) |
| `Two components lie closer together than the kerf: leave more room between them.` | the parts' paths, moved half the kerf out, overlap |
| `A component reaches past the edge of the sheet: move it onto the sheet or make the material larger.` | a part leaves the sheet |
| `A component has a hole or notch narrower than the kerf: the torch cannot cut it to size. Make it wider or the kerf smaller.` | a point of a path comes nearer than half the kerf to an edge of its part (its lines and arcs measured exactly) |
| `A component's body is gone: …`, `A component's outline cannot be worked out: …`, `A component has no outline to cut.` | a part that is not worked out |
| `A component has a kerf bend's slits, which a plasma torch cannot cut: …` | a Flat Pattern part with a kerf bend |
| `The cut sheet has no component to cut: …` | no part |
| the settings' refusals | settings out of range |

The `drawing` query takes `cutting_paths` (false): a cut sheet's answer
then has `cutting_paths` (the query's answer without the paths) and,
with `geometry`, a group of class `cut-path` (id `cut-paths`) over the
parts: each move across from the work zero, between loops and back as a
`hidden` line, each lead-in and loop `thin`, each pierce point a circle
of 0.6 mm with its place in the order beside it.

**The program** (`post_cut_sheet`: `drawing`, `path`, `cutting` and
`kerf` in place of the cut sheet's, nothing kept; class file IO, no undo
step): refused while there is a problem (`The cut sheet cannot be cut
yet. Two components overlap: move them apart.`), else written as grbl
1.1's G-code by `sheet_cut::post_grbl_plasma` (`docs/cam.md`, *Sheet
cutting*): lines as `G1`, arcs as `G2` and `G3` with their centres as
`I` and `J` (mitcad#2570). The answer is the query's without the paths,
with `path` and `lines`.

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

## Section hatching per body

**The sheet's choices.** A sheet keeps `hatches` (in the file and in the
`drawing` query's sheet, when it has any): each names a `body` (where
`occurrence` places it) or an `occurrence` alone (every body it places,
also in its subassemblies), with any of `angle` (45 or 135), `spacing`
(paper mm, 0.5 to 20) and `sectioned` (false: drawn whole; true: cut,
also where its library says not). A body's own choice wins over its
occurrence's, a deeper occurrence's over the one it lies in, field by
field; what no choice sets stays the sheet's own. A body with a fixed
pattern keeps it; the others keep clear of it.

| Command | Fields | Result |
| --- | --- | --- |
| `edit_drawing_hatch` | `drawing`, `view` (a view of the sheet; it must show what is named); what: `body` and `occurrence`, or `occurrence` alone, or `at` (a sheet point on the view: the body whose cut face holds it, else whose edge is nearest) with `of` (`body` (default) or `component`: the occurrence that places the picked body); `angle`, `spacing`, `sectioned`, one or more: each given replaces the choice's, `null` gives it back to the sheet; or `reset: true` | `drawing`, `sheet`, `hatch` (the choice as kept; null after a reset or when nothing is left chosen); undo step `Edit hatching on Sheet1 of Drawing1` or `Reset hatching on Sheet1 of Drawing1` |

| Query | Fields | Result |
| --- | --- | --- |
| `drawing_hatch` | `drawing`, `view`, `at` (a sheet point on the view) | `body` and `occurrence` found at the point as the command finds them, `body_choice` and `component_choice` (the sheet's choices for the body and for its occurrence, or null), `library_not_sectioned`, `sectioned` (whether the sheet's sections cut it) |

## Bend Order

- **Drawings**: a Flat Pattern view's bend notes start with the bend's
  number (`1: UP 90° R3`); the `drawing` query lists its `bend_lines` in
  the bend order, each with `number`. A table annotation `bend_table`
  (`add_drawing_annotation` with `at` and an optional `table`, as a hole
  table; no picks) lists the bends of the Flat Pattern its view shows, a
  row per bend in the bend order: the columns `order`, `direction` (`UP`,
  `DOWN`), `angle` (`90°`) and `radius` (in the sheet's units), any of
  them in any order (`columns`), sorted by `order` unless `sort` names
  another, its title `BENDS (mm)` unless `title` is given; tags, origin,
  levels and grouping are refused. A view that shows no Flat Pattern is
  refused (`a bend table lists the bends of a Flat Pattern: this view
  shows no Flat Pattern; …`). Its `drawing` query entry has `columns`,
  `available`, `sort`, `rows` and `cells` (the rows' texts). Code:
  `core/model-api/src/drawing_bend_table.rs`, `drawing_flat.rs`
  (`bend_numbers`), `tables_def.rs` (`BEND_COLUMNS`, `check_bends`).

## Moving a drawing sheet

A drawing's sheets are in an order of the user's: a sheet added later can
be moved to where it belongs. The order is the one the sheet tabs, the
Drawings card's sheet rows, the `drawing` and `drawings` queries, the
title blocks' sheet numbers (`1/3`) and `export_drawing` of all the
sheets (the PDF's pages, the numbered SVG and DXF files) follow.

| Command | Fields | Result |
| --- | --- | --- |
| `move_drawing_sheet` | `drawing`, `sheet` (the sheet moved, from 0), `to` (its place after the move, from 0) | `drawing`, `sheet` (its new place); undo step `Move Sheet3 of Drawing1` |

## Drawing annotation colors

A drawing's dimension (`linear`, `angle`, `radius`, `diameter`,
`ordinate`), `hole_callout`, `center_mark`, `centerline` and
`center_pattern` take a color of their own: `edit_drawing_annotation`'s
`color`, one of `red`, `yellow`, `green`, `cyan`, `blue`, `magenta`,
`gray`; `null` sets it back to Auto (the sheet's ink). It is stored as the
annotation's `color` (left out for Auto, so drawings written before open
as they were) and listed in the `drawing` query's annotation entries. A
color on another annotation, a text note, or a line, arc or text drawn on
the sheet is refused in words ("only a dimension, a hole callout, a center
mark or a centerline has a color of its own"). A color alone (or with
`hidden`) changes nothing else and is one undo step, `Color <kind> <id> of
<drawing>`, without working the view out, so a broken annotation takes
one too; several annotations are colored or reset as one step by running
one edit each and `merge_undo` (the Drawing panel's multiple selection).
The model's annotations a view brings in and the center marks and
centerlines a view draws by itself are always in Auto.

The annotation's group on the sheet carries it: the `drawing` query's
group has `color` (`#rrggbb`) when it has one, the drag preview's group
too, and the query (with its geometry) lists the palette as
`annotation_colors`: `[{"color": "red", "rgb": "#ff0000", "index": 1}, …]`
in the panel's order, `rgb` the true color of the standard color `index`
(1 to 6, gray 8). Every writer starts from that group
(`mitcad_model_drawing::sheet::Group::color`): the SVG writes its lines'
`stroke`, its arrows' `fill` and its texts' `fill` in the color (Auto
writes black lines and texts without a `fill`, as before); the PDF sets
the stroke and fill color (`RG`, `rg`) before the group and black again
after it; the DXF puts its lines, arrow outlines and texts on layers of
their own, `<category>_<COLOR>_<pen's layer>` and `<category>_<COLOR>_TEXT`
with the category from the group's class (`DIMENSION`, `HOLE_CALLOUT`,
`CENTER_MARK` for center marks, centerlines and center patterns), e.g.
`DIMENSION_RED_THIN`, `CENTER_MARK_BLUE_SECTION_LINE`,
`HOLE_CALLOUT_GREEN_TEXT`, each layer of the color's index and the pen's
line type and line weight, the entities by layer; the DWG writes that
drawing, its entities' colors by layer. An annotation in Auto stays on the
pens' layers and `TEXT`.

## Lines and arcs that follow their snaps, and Hatch

The `drawing` query lists a hatch in its file form with `view`, `label`
(`hatch`) and `box`, and each line's and arc's references in its file
form. Files: a line's `from_ref` and `to_ref`, an arc's `center_ref`,
`start_ref` and `end_ref`, each left out when none (a file of before
reads, draws and saves as it was; a file with references is not read by
an older MitCad, `deny_unknown_fields`); a hatch `{"type": "hatch", "id":
7, "at": [x, y], "angle": 45, "spacing": 2.5}` in a view's `sketch`; a
sheet's own `sketch` holds neither.

## Material targets

A Material pick on such a component is the bodies' `set_body_material`
commands as one undo step (the application's `merge_undo`); Undo brings
back every earlier assignment and binding. The component's default stays
as it was. A drawing of the component names the materials of the bodies
its views show in the MATERIAL field and `{material}` (`drawing`'s title
fields), so it follows the pick without retyping; a `Material` property
stays the field's override.

## Export Drawing Pack

**`export_pack_items`**: writes items of one design. The request:
`items` (each with `kind`, `path`, the fields of its kind and `replace`),
`title` (the design's file name: a drawing's title where it has none, as
its single export gives it), `colors` (the 3MF parts' colours by body uid,
the view's, as File › Export… gives them; filtered to the item's
bodies), `schema` (STEP, `ap214` default), `unit` (STEP, `mm` default),
`refinement` (3MF, `medium` default), `units` (DXF; the design's when left
out), `folds` (a Flat Pattern laid flat by triangulation: its fold lines
too; default false). Each item runs the command its single export runs:

| `kind` | Command |
|---|---|
| `step` | `export` with `format: step`, `schema`, `unit` and the item's `bodies` |
| `3mf` | `export` with `format: 3mf`, `refinement`, `colors` and `bodies` |
| `drawing` | `export_drawing` of the kept `drawing` as `pdf` with `title` |
| `face_dxf` | `export_face_dxf` of `body`, `face` and `occurrence`, in `units` |
| `flat_dxf` | `export_flat_pattern_dxf` of `body` with `folds`, in `units` |

## Drawing center line ends, section letters and Drawing settings

**A center mark's and a centerline's ends and pattern.** A `center_mark`
or `centerline` added by hand takes a reach and a pattern of its own:
`edit_drawing_annotation`'s `reach`, an object of signed paper mm, each
end given changing and the others staying: a line's or an arc's `start`
and `end` (a centerline's first and second end by its picks, between
parallel edges along the first edge's direction; a curved slot's arc its
counter-clockwise start and its end, along the arc; a round face's axis
seen from the side from its start), a cross's `left`, `right`, `top` and
`bottom` arms on the sheet's axes it draws them along. Positive runs the
end on beyond where it always ended (the circle's rim or the line's last
pick and 2.5 mm), negative stops it short, 0 is where it always ended.
`linked` (Link Ends, off by default) is stored with them: an end given
while it is on moves the opposite end on its axis (start with end, left
with right, top with bottom) by as much, unless that one is given too.
`reach: null` sets every end back to 0 and Link Ends off. `pattern` sets
its pattern (`continuous`, `dashed`, `chain`, `phantom`, narrow); `null`
is Auto, the drawing's `center_pattern`, else long dash dotted (a small
circle's cross continuous, as always). They are stored as the
annotation's `reach` (its non-zero ends and `linked`) and `pattern`, left
out when unset, so drawings written before draw as they did; the
`drawing` query's annotation entries list them. An edit of the ends lays
the annotation out on its picks first and is refused in words where an
arm would end at or behind its center ("a center mark's arm is shortened
past its center"), a line's ends would meet or pass one another, or an
arc's would ("… past its other end"); every end moves at most 500 mm
either way. A reach or a pattern on another annotation, a pattern of
Auto or a reach on a line or an arc drawn in a view, is refused in words.
The undo step is `Edit <kind> <id> of <drawing>`.

**A section's letters.** A section view's two letters on its parent's
cutting line move each on its own: `edit_drawing_view`'s `letter_move:
{"end": 0|1, "by": [dx, dy]}` (0 the letter at the line's start, 1 at its
end; sheet mm; drags add up) and `letter_reset: 0|1` (Reset Label
Position). Each is stored in the section view as `letter_offsets: [[x, y],
[x, y]]`, its offset from where it stands behind its own arrow (left out
while both are zero), so it follows the line when the parent moves or its
scale changes; Look the Other Way (`flip`) swaps the two, so each stays
with its own arrow, which is then at the line's other end. The line, the
arrows and the other letter stay; the view's own caption (`label_offset`)
is separate. The undo steps are `Move a letter of view <id> of <drawing>`
and `Reset a letter of view <id> of <drawing>`. Anything but a section
view is refused ("only a section view has letters on a cutting line").
The `drawing` query lists each section view's `letter_offsets` and, on
the sheet drawn, its `letter_boxes` (each letter's box on the sheet, the
line's start's first) for a drag. Print and every export draw the same
composed sheet (`compose::section_letters`).

**Drawing settings.** `edit_drawing` takes, besides `decimals`,
`text_height` and `standard`: `center_pattern` (the pattern of the center
marks and centerlines added by hand whose own is Auto; `null` for long
dash dotted), `center_reach` (paper mm, -100 to 100, added to every end
of those center marks and centerlines; `null`: 0), `letter_gap` (how far
a section's letters stand behind their arrows, paper mm, 0 to 100; `null`:
1.5), `sections_along_line` (new section views are made with `bounded`
true when `add_drawing_view` leaves `bounded` out) and `drag_box` (Show
Dimension Drag Box, read by the app). They are stored in the drawing's
`defaults` and listed by the `drawing` query under the same names. A
dimension's own `format.decimals` still wins over the drawing's
`decimals`, and clearing it takes the drawing's again (mitcad#729).

## Local sections of drawing views

The `drawing` query lists each view's `local_sections` (`boundary` in the
view's coordinates, `depth`). In files a view stores them as
`local_sections` (left out when it has none).

## Local section boundaries

The `drawing` query and files list a local section's `shape` (left out
when straight) and a sketched one's `sides` (each `{"line": {"from",
"to"}}`, `{"arc": {"center", "radius", "start", "sweep"}}` with a signed
sweep, or `{"bezier": [p0, p1, p2, p3]}`) in place of its `boundary`.
Turning the view on the sheet turns its sides with it.

## Linked sketched local-section boundaries

Follow-up of mitcad#3589 ("Local section boundaries"). A sketched
boundary picked with `sketch_at` is linked to the lines and arcs drawn in
the view that it runs along: the local section keeps their ids as
`sketch` (in the loop's order, the line clicked on first, run the way it
is drawn) beside its `sides`, in the `drawing` query and in files.

## A drawing dimension's text on several lines

- **The `drawing` query.** A dimension's `label` writes its lines with
  ` / ` between them (`2x Ø.5 / THRU ALL`), as a hole callout's and a
  note's; `measured` is as before. Its `box`, and the box of the group
  that draws it, take every line.

## Out-of-date views

**Its scope** (`scope` of a view in a design file and in the `drawing`
query): `{"type": "component", "hidden": [...], "excluded": [...],
"excluded_occurrences": [...], "warn": false}` for a view of the whole
component (`hidden`: the placements not shown then, each `{body,
occurrence}`; `excluded`: placements cleared in its Shows;
`excluded_occurrences`: occurrences cleared with all they place, bodies
added to them later included; `warn` left out when on), `{"type":
"chosen"}` for a view of chosen bodies, none for a view of an occurrence
or a Flat Pattern and for a view of a design file written before it.

**The `drawing` query**: each view of recorded bodies (a base view, or a
section without a parent) on every sheet adds `scope` (`component`,
`chosen` or null), `warn_out_of_date`, `out_of_date` and

## Renumbering a drawing's sheets

| Command | Fields | Result |
| --- | --- | --- |
| `renumber_drawing_sheets` | `drawing` | `drawing`, `renamed` (how many names changed); undo step `Renumber Sheets of Drawing1` |

## Duplicating drawing sheets and copying sheet items

| Command or query | Fields | Result |
| --- | --- | --- |
| `duplicate_drawing_sheet` | `drawing`, `sheet` | `drawing`, `sheet` (the copy's place), `name`; undo step `Duplicate Sheet1 of Drawing1` |
| query `copy_drawing_items` | `drawing`, `sheet`, `views`, `annotations` (ids; either may be left out) | `drawing`, `sheet`, `items` |
| `paste_drawing_items` | `drawing`, `sheet`, `items`, `at` or `offset` (sheet mm; neither: in place) | `drawing`, `sheet`, `views`, `annotations` (the new ids); undo step `Paste 3 items into Drawing1` |

### Drawing views oriented in their component, and linked drawing views > Orient In: a base view's frame

The `drawing` query gives each view's effective `frame` (`"component"`
or `"assembly"`; a projected, section or detail view its base view's).

### Drawing views oriented in their component, and linked drawing views > Linked drawing views

`add_linked_drawing_view` (file IO: reads the linked design's file):

- `drawing`, `sheet` (default 0): this design's drawing and sheet.

Refused when the design is not linked here ("… is not a design linked in
this design: insert it as a linked component first"), on a cut sheet, or
when its drawing or view is not there. One undo step. Result: `drawing`,
`sheet`, `view` (its id among the sheet's views).

The `drawing` query lists it among its sheet's views with `type`
`"linked"`, `component`, `source`, `file` (the file it is followed to),
`source_drawing`, `source_view`, `label`, `place`, `own_scale`,
`hidden`, and on the drawn sheet `scale`, `scale_text`, `source_name`
(its drawing's name now), `source_kind`, `source_label`,
`source_sheet` (the sheet of its drawing that holds it), `box` and
`group` (`L<id>`: the id of every group it draws on the sheet), its
design's `warnings` about it. One that cannot be drawn (its design is no
longer linked or its file is not there, its drawing or view is gone, it
cannot be worked out) keeps its place with `error`, `broken` and a box
there to pick and delete it; the sheet's `warnings` say why. The
`drawings` query lists it in its sheet's `contents` as `type`
`"linked"`. With `cached` it is drawn from the projection cache only
(kept by the file's text, the drawing, the view and the scale).

## Linked faces followed by their names in the design, Update Link's preview and Re-attach

**Update Link's preview.** `update_link` takes `"hold_if_breaking": true`:
an update that would leave items broken is then not made, and the answer
says `"held": true` with them in `broken`, found as the update itself
finds them; the design and its undo history stay as they were. Either way
the answer lists `broken`: each `{"kind", "name"}`, `kind` one of
`joint`, `as_built_joint`, `constraint`, `motion_link`, `feature` (with
`feature`, its uid), `annotation` (the model's) or `drawing_annotation`
(with `drawing`, `sheet`, `annotation` (its number) and `type`).

## Shop drawings of the wooden parts

| Command | Fields | Result |
| --- | --- | --- |
| `add_shop_drawings` | `bodies` (body uids; left out: every BUILD panel's bodies, every body a `wood_joint` joins and every body whose material is a wood or a wood-based panel, in that order, each once), `name` (the drawing's; `add_drawing`'s next free `Drawing<n>`) | `drawing`, `name`, `sheets` `[{sheet, body, name, views, notes}]`; undo step `Shop Drawings <name>` |

## Edge break symbols on drawing views

| Command | Fields | Result |
|---|---|---|
| `add_drawing_annotation` with `"type": "edge_break"` | `drawing`, `view`, `picks` (one: an edge, a corner or a point, or a sheet point the view picks there), `at` (where the reference line starts, sheet mm), `edge_break` (below; an undercut's sign alone, `-`, when left out), `height` | `annotation`; one undo step `Add edge break symbol 3 to Drawing1` |
| `edit_drawing_annotation` | `edge_break` (the whole requirement: what is not given goes), `move`, `at`, `picks`, `height` | `Edit edge break symbol 3 of Drawing1`, `Move edge break symbol 3 of Drawing1` |

**How it is drawn** (`mitcad_model_drawing::edge_break`): the arrow on
the pick's point nearest where it was clicked, its line to the reference
line's start (`text_offset` from the arrow, paper mm; 10, 8 when not
moved), the reference line running away from the arrow. On it the
symbol of ISO 13715's basic indication: a line 0.3 letter heights above
the reference line, an upright line from its left end (2 letter heights
high, 3.3 with two limits), the reference line running on 0.5 letter
heights beyond it at the leader's end. In its corner (the standard's area
a1), 0.4 letter heights right of the upright line: the sign alone, one
limit after its sign (`+1`, `-0.5`), equal sizes of `either` once
(`±0.05`), else the upper limit over the lower, each with its sign
(`-0.1` over `-0.5`, `+0.3` over `-0.1`). Sizes are written with up to
four decimals, no trailing zeros, and a hyphen-minus for the minus (the
sheet fonts of every export have it). The group's class is
`edge-break-symbol`; every part is a thin line, the filled arrowhead or a
text, so the PDF, SVG, DXF and DWG exports and prints carry it as drawn.
The `drawing` query's `label` writes it in words: `undercut -0.1 /
-0.5`, `passing or undercut ±0.05`.

## A local section's depth picked on a view across it

The `drawing` query and files list a local section's `depth_from`
(`view`, `pick`; left out without one). Pasting a view with the view its
depth was picked on gives the copy the copied view.

## Pasting drawing items into another drawing or design

| Command or query | New fields | Result |
| --- | --- | --- |
| query `copy_drawing_items` | `views` may name linked views (mitcad#3661) | `items.linked`: the linked views copied |
| `paste_drawing_items` | `from` (the drawing copied from, the copy's `drawing`; left out: this drawing), `other_design` (true: copied from another design; default false) | as before; `views` lists the linked views' new ids too |

Into another drawing of the same design (`from` names a drawing other
than `drawing`, or one no longer there) the model references (bodies,
occurrences, edges, faces, linked components) still hold, but view ids
are the drawing's own: a projected, section or detail view pastes only
with its parent view copied with it, and annotations and lines of a view
(`view_items`) only with their view, else the paste is refused in words
("copy them together to paste it into another drawing") even where the
target has a view of the same id; the copies take the target's fresh
view and annotation ids, section and detail letters and datum letters
as within one drawing.

## Offset and angled sections, section lines drawn again, arrows moved

- **`drawing` query:** each section view has `cut` (`straight`, `offset`,
  `angled`), `arrow_offsets`, and in the sheet's layout `cut_line`:
  `kind`, `corners` (the cut's corners on the sheet; a straight one's two
  ends as drawn), `ends` (where each arrow stands) and `outward` (each end
  leg's direction away from the view on the sheet).

## Cross-sections beside section views

- The `drawing` query's section views carry `section_type` and
  `placement` (their names above).

## A drawing's Decimal Separator

`edit_drawing` takes `decimal_separator`, `point` or `comma` (Drawing
settings › Decimal Separator): the numbers the drawing writes, with a
decimal point (`12.5`) or a decimal comma (`12,5`). It is one of the
drawing's defaults (`DrawingDefaults::decimal_separator`), saved with the
drawing as `"decimal_separator": "comma"` and left out at `point`, so a
drawing saved before reads with a point; one undo step (`Edit <drawing>`).
Another value is refused. The `drawing` query answers it as
`decimal_separator` (`point` when the drawing has none).

With `comma`, every number the drawing writes itself takes a comma, on the
sheet (`drawing` query: the groups' texts, the annotations' `label`, the
`title_fields`), in print and in `export_drawing` (PDF, SVG, DXF, DWG):

- dimension values and their tolerances (symmetric, deviations, limits, a
  fit's deviations), angles, a feature control frame's zone, the model's
  annotations a view brings in, the sketch dimensions a view retrieves,
  hole callouts (`value_text`, `Units::length`);

- the cells MitCad works out in its tables: a parts list's number
  properties (a mass, an area, a volume) and its material values, a hole
  table's sizes and positions, a bend table's angles and radii; a table
  sorted by such a column orders `2,5` before `12,5` (`compare_cells`);

- a detail view's default label's scale, a Flat Pattern's bend notes;

- the values filled into notes, texts in views and on the sheet, and
  title block fields: `{param:Name}` numbers, a mass worked out or stored
  as a number, `{scale}`, a property whose value is a number.

## Drawings

| Field | Default | What |
|---|---|---|
| `path` | | the file; its extension (`.pdf`, `.svg`, `.dxf`, `.dwg`) gives the format |
| `format` | by the extension | `pdf`, `svg`, `dxf` or `dwg` |
| `bodies` | the shown bodies | uids or names; each where the design shows it (every placement of a component's body) |
| `sheet` | `A4` | `A4` … `A0` (ISO 216), `ANSI_A` … `ANSI_E` |
| `orientation` | `landscape` | or `portrait` |
| `scale` | `fit` | `fit`: the largest ISO 5455 scale (50:1 … 1:1000) at which the views fit; or `"1:2"`, `"2:1"`, a number (paper per model length) |
| `projection` | `third_angle` | or `first_angle` (ISO 5456-2) |
| `views` | `["front","top","right"]` | any of `front` (from -Y), `top` (from +Z), `right` (from +X), `iso` (from the front, right and above); Z is up |
| `section` | none | a section view: `{"analysis": "<Section Analysis>"}` (where it cuts) or `{"origin": [x,y,z], "normal": [x,y,z]}`; what lies on the normal's side goes, the view looks against the normal |
| `hidden_lines` | false | hidden edges dashed (not in the isometric and section views) |
| `tangent_edges` | false | edges between faces that meet smoothly, thin |
| `dimensions` | true | the width and height of each orthographic view, and one callout per hole size (`4x Ø6.6 THRU`, `CBORE Ø11 DEPTH 6.8`, a tapped hole by its thread; a thread along part of the wall with its own depth and the drill's size and depth on the line below, `M6x1 10` then `Ø4.92 15`, mitcad#3310) |
| `sketch_dimensions` | false | the distances, lengths, radii and diameters of the sketches whose plane faces a view square on, in that view |
| `hole_table` | true | the holes each view shows end on, tagged per view (`A1`, `A2`, … `B1`), with X and Y from the view's lower left corner, size, depth and thread |
| `units` | the design's length unit | the unit of the values (`mm`, `in`, …), and of a DXF file's coordinates: the sheet in that unit of paper (mitcad#1408, [DXF units](commands.md#the-length-unit-of-dxf-exports-mitcad1408)); with `drawing` only the DXF file's unit (each sheet's own, else the design's, when left out) |
| `title` | `Untitled` | the design's name in the title block |
| `date` | today (UTC) | the date in the title block |
| `per_body` | false | a sheet per body: pages of one PDF, or SVG, DXF and DWG files `<name>-2.svg`, … |
| `exact` | true | exact edges; false: from a triangulation (quicker on large bodies; also the fallback when the exact projection fails, and for mesh bodies). Views of bodies with free-form faces (not planes, cylinders, cones, spheres or tori), or with many edges on B-splines against many faces (mitcad#1033), or with many pairs of edges on B-splines whose lines lie on each other in the view (mitcad#2871: a railing seen along its posts, the handrail's notch edges on the posts' circles), come from a triangulation either way, their edges as lines and arcs where they follow them, polylines elsewhere (mitcad#962: exact edges took half a minute a view on modelled threads): within 0.02 mm of the edges on the sheet at the view's scale (0.1 mm in the model at 1:5), and never farther than 1.5 times a 2000th of the bodies' size (mitcad#1671). Only those bodies, and the bodies whose outline in the view overlaps theirs, take the triangulation: the others keep the exact edges when they are not slow on their own |
| `drawing` | none | a drawing kept in the design (`D1` or its name, *Drawings in the design*), written as it is: its sheets, views and title blocks; the fields above are then its own and refused, except `title` (where its sheets have none) and `units` (a DXF file's unit) |
| `sheet` | all | with `drawing`: one sheet's index (0 the first) |

Without `drawing` the export lays out a temporary drawing from the fields
above (`api/drawing.rs`, `auto_drawing`: each view a base view in the
grid below, the section a section view without a parent) and draws it as
a kept one is drawn, so the two give the same file; `add_drawing` with
`layout` keeps such a drawing in the design (File › Export Drawing).

The answer: `path`, `format`, `files`, `sheets`, `pages` (of a PDF; 1
otherwise), `sheet`, `orientation`, `scale` (`"1:1"`, of the first sheet)
and `scales`, `views` (per sheet), `bodies` and `body_names` (each body
drawn once), `placements` (mitcad#2147: the placements drawn over the
sheets written, each body once per occurrence path that places it: a
component placed 100 times adds its bodies once to `bodies` and 100 times
to `placements`; a laid-out drawing draws each body at every placement
the 3D view shows, a hidden occurrence's left out), `dimensions`,
`holes`, `hole_table_rows`, `units` (of the values), `file_units` (DXF:
the first file's length unit), `polygonal` (a view came from a
triangulation) and `warnings` (a view that shows nothing, views that do not
fit at the given scale, rows the table had no room for, holes that could not
be found). Refused: an unknown format, unit, view or sheet, no views, a
listed body that is not at the marker, an unknown Section Analysis, no
bodies to draw. File IO (`classes.rs`); MCP's `model_export` writes one
with `format: "pdf"` or `"svg"` (or `"dxf"` with `drawing`), the options in
`drawing` (`docs/mcp.md`); `mitcad-cli export-drawing` runs it. Tests:
`geometry.drawing` (the views, section and holes of a counterbored block),
`core/model-tests/drawing/src/drawing_tests.rs` and `core/model-tests/drawing/src/dwg_tests.rs`, `core/model-drawing/src/convention_tests.rs` (the line set, details smaller than the pen, threads), `core.dwg` (the DWG writer), `cli.export_drawing`, `app.ui-windows-drawing`.

## Annotations

Dimensions and leader notes kept in the design (mitcad#702,
`core/model/src/document/annotations.rs`, `api/annotations.rs`,
`iso286.rs`), grown from the [measurement objects](#measurement-objects):
every measurement object is an annotation and the measurement commands are
short forms of these. ISO 129 style and millimetres. An annotation is a
dimension (`kind` one of the measurement kinds) or a leader note (`kind`
`note`); it has the measurement's `name`, `color`, `visible` and picks, and:

- **A preview** (mitcad#1097). `add_annotation` with `"preview": true`
  checks and places the annotation as it would be added (the same
  checks, the same refusals, the same view's suggestion) and returns it
  as the `annotations` query will list it once added — its `name` (the
  next free one), `kind`, `label`, `drawing` laid out after the
  annotations there, its texts' height with it among them — with
  `"preview": true`, without storing anything: the document and the
  undo stack stay as they were (one that would be broken at once is
  refused with why). The Make tab's Annotate panels draw it,
  dimmed, before Add, so the preview and the annotation added come from
  the same code (`core/model-tests/analysis/src/annotation_tests.rs`,
  `a_preview_is_what_add_annotation_adds_and_changes_nothing`).

The `annotations` query lists them as the `measurements` query does (the
file form; `values`, `value`, `points` … of a dimension, or `error`), and,
where the annotation is not broken:

- `drawing`, in the design's coordinates: `plane` (`origin`; `x` and `y`,
  the unit axes `text_offset` is along — a length's dimension line and
  across it, the tangent at an angle's arc's middle and its radius there,
  a circle's `across` of its axis and square to it, a note's text and up —
  and `normal`; a right-handed frame), `line_offset` and `text_offset` (the
  ones in use: dragging adds to them), `extension_lines` (from a measured point
  to the dimension line: the application leaves a gap at the point and
  runs past the line), `dimension_lines` (a length's line, run on under
  text moved past an end; a radius from the centre or a diameter across,
  run on to text outside the circle; a note's leader from its text to its
  point), `arcs` (`center`, `radius`, `from`, `to` unit rays, `normal`),
  `arrows` (`tip` and the unit `direction` it points along: outwards at a
  length's ends and on a rim, along an angle's arc, at a note's point),
  `center` (a circle's, for its centre mark), `text` (`at`: its middle
  on the line, or a note's start; `direction` and `up`, unit vectors in
  the plane) and `text_height` (mm, the design's, mitcad#894). A length's
  extension line starts at its measured point, or at its bodies' outline
  on the line's side where its pick is a plane. The application keeps the
  text readable within its plane (ISO 129-1), sets it `text_height` high
  in the plane (at least 9 pixels on screen) and sizes arrowheads by it.

### Annotations > Datums and feature control frames

- **`frame`**, a feature control frame (ISO 1101), default name
  `Frame<n>`: `frame` is `{"characteristic", "value", "diameter",
  "modifier", "datums"}` — the characteristic (`straightness`,
  `flatness`, `circularity`, `cylindricity`, `line_profile`,
  `surface_profile`, `parallelism`, `perpendicularity`, `angularity`,
  `position`, `concentricity`, `symmetry`, `circular_runout`,
  `total_runout`), the zone's width in mm (more than 0), `diameter: true`
  for a cylindrical zone (Ø; straightness, the orientations, position and
  concentricity only), a material condition `"M"` or `"L"` (Ⓜ, Ⓛ;
  straightness, the orientations, position, concentricity and symmetry
  only) and up to three datum letters in order of precedence, each once:
  none for a form tolerance (straightness, flatness, circularity,
  cylindricity), at least one for an orientation, concentricity,
  symmetry and runout, either way for the profiles and position. Its
  leader ends in an arrow on its pick; with `on` (a dimension's name) it
  has no leader and stands under that dimension's text: its drawing is
  that text's place and frame with `"attached": "<name>"` (the
  application sets the frame just under the dimension line), it is not
  drawn (no `drawing`) while that dimension is hidden, it follows the
  dimension's new name when the dimension is renamed (the same undo step),
  it becomes a leader to its own pick again (no `on`) when the dimension
  is deleted (the same step), as it does when a file or the document
  names no dimension of that name in `on`. Under a dimension its drawing
  and errors are that dimension's alone; its own pick (the dimension's
  first when it was put there) is only an anchor and is not checked, so
  it may be a vertex, a datum point or a whole body. A datum label or a
  frame on its leader whose pick is a point (one left so by a deleted
  dimension) is broken with the reason. `on` naming a note, a
  datum, a frame (itself too) or nothing is refused (`DatumA is no
  dimension`, `there is no dimension Width to stand under`). The label is
  `{"text": "⟂ | Ø0.05 Ⓜ | A | B", "frame": ["⟂", "Ø0.05 Ⓜ", "A", "B"],
  "tolerance": "Ø0.05 Ⓜ"}` — the cells of the
  frame: the ISO 1101 symbol (⏤ ⏥ ○ ⌭ ⌒ ⌓ ∥ ⟂ ∠ ⌖ ◎ ⌯ ↗ ⌰), the tolerance
  in the document's unit (none written), each datum — with a `warning`
  (`no datum label C`) for a letter no datum label has.

## Annotations on drawing views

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

## Tables on drawing views

The `drawing` query's entry of a table has `columns` (shown), `available`
(`column` and `header`: its type's own and a parts list's property
columns shown), `sort`, `rows` (how many), a parts list's
`empty_columns` (its shown `part_number` and `description` columns
that have an empty cell, for the panel's hint, mitcad#2138) and `label`: a hole table's
rows' cells (`A1 20 15 Ø6.6 THRU -; A2 60 5 Ø6.6 THRU -`, `no holes`),
a parts list's numbers, names and quantities (`1 Pin x1; 2 Plate x2`,
`no components`), a balloon's number. Groups: `hole-table` (its title,
cells, tags at their holes and its origin's cross), `parts-list`,
`balloon`, each `A<id>`; the export writes them (PDF, SVG, DXF). File ›
Export Drawing keeps its own sheet-wide hole table (`annotations`'
`hole_table`: every orthographic view's holes, tagged per view), which
is not one of these.

## Drawing templates and revisions

A template file: `{"format": "mitcad-drawing-template", "id", "name",
"size" (the sheet a drawing made with it starts with), "projection" (its
projection method, `first_angle` or `third_angle`; ISO first, ANSI
third), "margins": [left,
bottom, right, top], "title_block": {"width", "height", "lines": [[x0,
y0, x1, y1], …], "fields": [{"label", "text", "at": [x, y], "size": [w,
h], "height"}], "projection_symbol": [x, y]}, "revision_table": {"rows":
4}}`, lengths in mm from the block's lower left corner; the id is the
file's name. A field's label is written small in its cell's upper left
corner, its text at the bottom, made smaller down to 2 mm and then cut
when it is too wide. Names in braces in a text are filled in from the
design whenever the sheet is drawn, so the block follows the design:

| Name | Value |
|---|---|
| `title` | the sheet's title (`title_block.title`), else the component's property `Title` (the root's is the design's summary, `Summary/Title`, mitcad#1088), else the component's or the design's name (the `drawing` query's `title`) |
| `name` | the component's or the design's name |
| `drawing` | the drawing's name |
| `number` | the sheet's drawing number, else the component's part number |
| `part_number`, `description` | the component's properties `Part number`, `Description`; a description without one is `Summary/Comments`, the component's, else the design's (mitcad#1088) |
| `material` | the component's property `Material`, else the materials of the bodies it shows, each once: a body without its own takes the nearest default up its path from the component, then the component's and those above it where it is first placed, then the root's (mitcad#758) |
| `mass` | the component's property `Mass` (stored or its library's, not the one worked out; mitcad#722), else the bodies the component shows, each where it is placed: their volumes (kept by shape version) times their materials' densities, in the design's mass unit |
| `author` | the sheet's (`title_block.author`), else the property `Author`, else the design's summary's `Summary/Author` (mitcad#1088) |
| `date` | the sheet's, else today's |
| `scale` | the sheet's first base view's |
| `sheet`, `sheet_number`, `sheets` | `1/2`, `1`, `2` |
| `size`, `units`, `projection` | `A3` (`ANSI B`), the length unit, `THIRD ANGLE` |
| `revision` | the latest revision's letter, `-` before the first |
| `param:Name` | the design's parameter `Name` (mitcad#2483: `120 mm`, `15°`, a text parameter's text), the reference itself when the design has none ("Parameters in drawings' texts") |
| any other | a property of the drawing's component, `Key` or `Set/Key` (empty without one) |

Commands and the query:

| Command | Fields | Result |
|---|---|---|
| `add_drawing`, `add_drawing_sheet`, `edit_drawing_sheet` | `template`: a built-in one's id (`iso`, `ansi`, `blank`), a template's data as `drawing_templates` lists it (a user's or a project's), or `""`/null for the simple title block; `add_drawing` takes the template's `size` and `projection` unless they are given (not a `layout`'s projection: its views are placed by it; mitcad#725); a new sheet takes the last sheet's template | as before |
| `add_drawing_revision` | `drawing`, `description` (needed), `letter` (the one after the latest: A, B, … without I, O, Q, then AA), `date` (today's), `author` | `revision`; undo step `Add revision A to Drawing1` |
| `edit_drawing_revision` | `drawing`, `revision` (its letter), and what changes: `letter`, `description`, `date` (`""`: today's, as for a new one, mitcad#722), `author` (`""` clears) | undo step `Edit revision A of Drawing1` |
| `delete_drawing_revision` | `drawing`, `revision` | undo step `Delete revision A of Drawing1` |
| `save_drawing_template` | `drawing`, `sheet` (0), `library` (`user` or `project`), `name`, `id` (from the name: `Company A3` → `company-a3`), `project` (the project's folder) | `path`, `id`, `choice` (`project:company-a3`); writes the sheet's template with its size and projection method, replacing one of the id; no undo step |

The `drawing` query gives each sheet's `template` (`id`, `name`,
`library`, `choice`; null for the simple block), the drawn sheet's
`title_fields` (each `label` with its `text` as drawn; the simple
block's TITLE, DRAWING NO. or BODY, DATE and DRAWN BY), and the
drawing's `revisions` (`letter`, `description`, `date`, `author`) and
`next_revision`. A template's sheet draws `frame`, `title-block` (its
lines, labels, values and the projection symbol) and, once the drawing
has a revision, `revision-table` (REV, DESCRIPTION, DATE, BY: its
`rows` latest revisions above the block, the latest on top); the views'
area is the template's frame above its block and the revision table's
whole room (its `rows` and its header, 5 mm each), kept clear from the
start so that the first revision overlaps no view placed in the area
(mitcad#722; the export's hole table keeps clear of it too). Exports
(PDF, SVG, DXF) write them as drawn.

## Drawing defaults, sketches, patterns and turned views

**The drawing's decimals and letters.** `add_drawing` and
`edit_drawing` take `decimals` (0 to 6) and `text_height` (paper mm,
more than 0 and at most 100); `edit_drawing` takes `null` for none (undo
step `Edit Drawing1`; `Rename Drawing1` for a name alone). They are what
every dimension and annotation of the drawing takes unless it has its
own: a dimension's value its `format`'s `decimals` (else the drawing's,
else as many as it needs, up to three), and the retrieved sketch
dimensions the drawing's; an annotation's letters (dimensions, leaders,
datum labels, frames, finish symbols, balloons, tables, whose cells and
rows grow with them) its own `height`, else the drawing's, else 3.5 mm;
a text note's and a text's likewise. `add_drawing_annotation` and
`edit_drawing_annotation` take `height` for every annotation now
(`null`: the drawing's again; before, a text note's only). The
`drawing` query gives the drawing's `decimals` and `text_height` (null
when none). File: the drawing's `defaults` (`decimals`, `text_height`),
an annotation's `height`; left out when none.

**Lines, arcs and texts outside the model.** `add_drawing_annotation`
takes `"type": "line"` (`points`: its two ends), `"arc"` (`points`: its
centre, its start and its end, counter-clockwise from the start; an end
the way the start lies makes a whole circle) and `"text"` with a `view`
(`at`, `text`, `height`), each with `pen` (`thin` (default), `thick`,
`extra_thick` (0.7 mm, ISO 128's extra wide line, mitcad#1402), `hidden`,
`chain`; not a text's) and, instead of a view, a `sheet` (0):
points are sheet millimetres. On the sheet they are kept in sheet
millimetres (a text on the sheet is a text note); in a view in its
coordinates (model millimetres in the view's plane), so that they move,
scale and turn with the view; they pick nothing of the model and follow
nothing else. Their ids are the drawing's annotation ids:
`edit_drawing_annotation` takes `points` (as when added), `pen`, `text`,
`height`, `at` (a text's place) and `move` (a drag on the sheet), undo
steps `Add line 4 to Drawing1`, `Move arc 5 of Drawing1`, `Edit text 6
of Drawing1`; `delete_drawing_annotation` deletes them, and a view's
deletion takes its own along. The `drawing` query lists them among the
sheet's `annotations` in their file form (`type`, `id`, `from` and `to`;
`center`, `radius`, `start`, `end` in radians; `text`, `at`, `height`;
`pen`) with `view` (null on the sheet), `label` (a text's lines joined by
` / `, else `line` or `arc`) and `box`; a view lists their ids under
`sketch`. Group: `sketch` (`A<id>`). Files: a sheet's and a view's
`sketch`, left out when empty. Refused: other annotations' fields on
them, a line of no length, an arc of no size or turning backwards, a
text without its text or place, a pen for a text, `points` or `pen` for
other annotations, a text in a sheet's `sketch` in a file.

**A drawn line's width and pattern (mitcad#1447).** A line's or an arc's
pen is a `width` (`thin` (default, 0.18 mm), `thick` (0.35 mm),
`extra_thick` (0.7 mm)) and a `pattern` (`continuous` (default),
`dashed` (3 mm dashes, 1 mm gaps), `chain` (long dash dotted, 12, 1.5,
0.5, 1.5 mm)), any width with any pattern; the dashes are the same at
every width. `add_drawing_annotation` and `edit_drawing_annotation` take
both (an edit changes the one given and keeps the other), and still take
`pen`: `thin`, `thick` and `extra_thick` are that width and continuous,
`hidden` thin and dashed, `chain` thin and chain; given with `width` or
`pattern`, `pen` sets both first and those change their part. Refused
where `pen` is (a text, other annotations: "no points or pen"), and an
unknown width or pattern. The `drawing` query gives every line and arc
its `width` and `pattern` beside its file form. Files: a pen one of the
five names says exactly is written as before, as `pen` (left out when
thin and continuous), so that a file of those pens is the same as before
and older versions read it; the four other combinations are written as
`width` and `pattern` (older versions do not read a file that has one). Old files'
`pen` is read as above: nothing an existing drawing draws changes. The
sheet draws a combination with its width's line width and its pattern's
dashes (the drawing query's pens `thin`, `thick`, `extra_thick`,
`hidden`, `chain` as before, and `dashed_thick`, `dashed_extra_thick`,
`chain_thick`, `chain_extra_thick`), and so do the PDF and SVG files; DXF
and DWG put each new combination on a layer of its own (`HIDDEN_THICK`,
`HIDDEN_EXTRA_THICK`, `SECTION_LINE_THICK`, `SECTION_LINE_EXTRA_THICK`;
`export_drawing`'s layers). Model edges, hatching, section lines and the frame keep their
fixed pens.

**A view turned on the sheet.** `edit_drawing_view` takes `rotation`:
how far the view is turned on the sheet, degrees counter-clockwise
(normalised to -180 to 180), about the middle of its box, which stays
where it is (refused for a detail, which turns with its parent: `a
detail turns with its parent`). Its x axis turns the other way about
its direction to the eye (`DrawingSheet::axes`); a view from it takes
its parent's axes as turned, so a projected view looks from its side of
the turned view, and a projected view turned on its own no longer keeps
in line with its parent. An isometric view stays pictorial however it
is turned. The `drawing` query gives each view's `rotation`; files its
`rotation` (left out when 0). The view's group keeps its direction's id
(`view-front`).

## Cut sheets

| Command | Fields | Result |
|---|---|---|
| `add_cut_sheet` | `component` (uid or name; the root when left out), `name` (the next free `CutSheet<n>`), `width`, `height` (the material, mm; 600 × 300), `bodies` (parts to start with, below), `count` (1) | `drawing`, `name`, `component`, `parts` (their ids), `warnings`; undo step `Add CutSheet1` |
| `edit_cut_sheet` | `drawing`, `name`, `width`, `height` | undo step `Rename CutSheet1` or `Edit CutSheet1` |
| `add_cut_sheet_parts` | `drawing`, `bodies`, `face` (a planar face of the one body given; its largest when left out), `count` (1 to 1000), `at` (where the first one's middle goes; each in a free place of the sheet when left out, in rows from the top left 5 mm apart, beside the sheet when none is left) | `parts`, `warnings`; undo step `Add part 3 to CutSheet1` or `Add 4 parts to CutSheet1` |
| `edit_cut_sheet_part` | `drawing`, `part`, `place` or `move` (`[dx, dy]`), `rotation` (degrees) or `turn` (degrees more: 90 a quarter turn left, -90 right), `face` (null: the largest) | undo step `Move part 3 of CutSheet1`, `Turn part 3 of CutSheet1` or `Edit part 3 of CutSheet1` |
| `delete_cut_sheet_parts` | `drawing`, `parts` (ids) | `deleted`; undo step `Delete part 3 of CutSheet1` or `Delete 2 parts of CutSheet1` |
| `export_cut_sheet` | `drawing`, `path`, `format` (`dxf` or `svg`; from the extension when left out), `labels` (false), `units` (a DXF file's length unit; the design's when left out, [DXF units](commands.md#the-length-unit-of-dxf-exports-mitcad1408)) | `path`, `format`, `parts` (written), `outer`, `inner` (loops written), `labels`, `width`, `height`, `units` (a DXF file's unit; null for SVG), `warnings` |

The generic drawing commands work on a cut sheet's parts as on views:
`edit_drawing_view` with `place`, `move` or `rotation` (any other field
is refused), `delete_drawing_view`, `edit_drawing` (its name),
`delete_drawing`; `add_drawing_view` is refused. `export_drawing` with
the cut sheet as `drawing` writes it as `export_cut_sheet` does, without
labels.

The `cut_sheet` query (`drawing`, `geometry` (true)) gives `drawing`,
`name`, `component`, `component_name`, `kind`, `width`, `height`,
`warnings`, `counts` (each body, occurrence and face once: `body`, `name`,
`face`, `occurrence`, `count`, `parts`) and `parts`: `id`, `body`,
`body_name`, `occurrence`, `face` (the face it is seen along), `own_face`
(chosen rather than the largest), `faces` (the body's planar faces with
their `area`, mm²), `place`, `rotation`, `size` (its outline's box
before it is turned), `box` (on the sheet; a 30 mm box about its place
when it is not worked out), `outer` and `inner` (its loops), `missing`,
`error`, `off_sheet`, `overlaps` (the parts it overlaps), and with
`geometry` its `loops` on the sheet: `{"outer", "pieces"}`, the pieces
end to end with the material on their left (outer boundaries
counter-clockwise, inner loops clockwise): `{"line": [a, b]}`, `{"arc":
{"center", "radius", "start", "sweep"}}` (radians; a positive sweep
counter-clockwise, a whole circle ±2 pi), `{"polyline": points}`,
`{"spline": {"degree", "knots", "poles", "weights"}}` (from the piece's
start to its end; `weights` empty when not rational). A part also
gives `splines`: the B-splines of its outline on the sheet, as the
pieces' `spline`.

The `drawing` query of a cut sheet draws it for the application: its
`kind` (`cut_sheet`), one sheet of the material's `width` and `height`
whose `views` are the parts (`type` `part`, `id`, `place`, `rotation`,
`label` (the body's name), `box`, `broken` and `error` when it is not
worked out, and the query's fields of a part), its `warnings`, and with
`geometry` its `groups`: a `view` group `part-<id>` of each part's
outline (pen `thick`) and a `view-label` group of its name.

## Annotations' look: text height, Auto colour and placement

**Text height.** The annotations' texts are one height in model units
(mm), in their planes, so that they grow and shrink with the model like
their lines: the design's setting, or, left unset, the automatic one —
of the ISO 3098 series 2.5, 3.5, 5, 7 and 10 mm the largest at most a
fiftieth of the size of what is annotated (the diagonal of the box of the
bodies the shown annotations' picks are on), at least 2.5 mm; 3.5 mm when
no body is known (datums only). Each annotation's `drawing` has it as
`text_height`. The application keeps a text at least about 9 pixels high
on screen when zoomed out.

## Hole callouts and the reference look

Its `drawing` is a note's: the leader from the text to the arrow on the
hole's edge, at the end of the round face picked towards the side its
plane faces (the view's when added), at the point of the rim nearest
`at`. A broken pick or a hole feature that does not build breaks it with
the reason, as other annotations. A feature control frame can stand under
it (`on`, as under a dimension: its position frame on the same leader).

**What the drawing gives the look.** Each leader's `drawing` has `align`,
`start` or `end`: its text starts at the leader's end, or ends there when
it lies on the arrow's side along the text; a frame under a hole callout
has the callout's `align` and `under_lines` (the callout's lines it stands
below). A note's and a frame's leader on a face ends in a dot
(`"terminator": "dot"`), on an edge or outline in an arrow; a datum
label's in its triangle (`"datum"`). A length's extension line from a
planar face picked starts at that face's own outline (the corners of its
box, `MeasuredPicks::outlines`), on the line's side, never at the edge of
the bodies' box in mid-air; from an edge or a vertex at its point. The
places left to the defaults are in text heights, which follow the design's
text height, and keep the annotations out of the part as a drawing does:
a length's line 6 text heights past its bodies (2.5 more for each
parallel one), on the side towards the eye of the view it was added in; a length
between two planes picked has its ends slid within both faces to their
common edge on that side and to their far edge along its plane's normal
(the plane faces the eye: away from it), so that its extension lines run
from the faces' corners to a line outside the part; a view's ties between
planes facing it alike go to the one most along its up (a horizontal
plane). A leader's text (a note's, a frame's, a callout's) goes the
shortest way out of the part in its plane on an oblique leader, never
along the text nor straight up: of the directions up and out to its own
side (45 degrees, then steeper), up and out to the other side, and down
and out (in that order of preference), the one that leaves the bodies'
extent soonest without crossing a leader or a text laid out before it
in a parallel plane, 2 text heights past the extent, after a landing of
1.5 text heights level with the text's first line (the leader's
`dimension_lines`: the leader to the point, then the landing; the other
lines hang below), and moves on up past the leaders' texts laid out
before it (their size estimated from their words) and on past the
lengths' dimension lines laid out before it as seen in its plane;
without a body four along and three across from its point. A leader's
text moved (`text_offset`) nearer its point along the text than its
landing is long takes a landing of at most half that way back, so that
the leader meets it at an obtuse bend, and none right above its point
(mitcad#1168); the application draws the landing in proportion to its
text as drawn (longer where the text is held to its least height on
screen). A datum
label on a face stands on a stem 3 text heights long square to that
face (its normal in the label's plane), its square centred past the
stem's end (`"align": "middle"`, no landing); on a planar face its
triangle stands on the face's outline where the stem leaves the face
(the convex outline of the face's box corners seen in the label's
plane), its base along that outline and the stem square to it in the
plane. A round face's circle (a radius, a diameter) is drawn at the
face's end towards the default isometric view's eye. A radius, and a
diameter without a plane, lie in the circle's plane, the text out from
the bodies' middle, one and a half radii and at least three text heights
past its rim, a diameter on a leader from outside with its one arrow on
the rim and no centre mark. A diameter added in a view takes the view's
plane as a note does (its `plane`, the view's horizontal its `x`):
there it is a leader from outside to the rim's point that lies out from
the bodies' middle, its arrow on the rim, its text level on a landing
(`align` as a note's), laid out as a note's; a frame under it stands
below its text as under a hole callout; an
angle's arc is five out without its picks' reach. A view no longer
freezes pixel sizes when an annotation is added. The automatic text
height takes the size of the design (its root's bodies with the annotated
ones).

## Notices

- **Annotations.** A broken annotation is a warning: its entry in the
  `annotations` and `drawing` queries has `level` `warning` and a
  `notices` entry about it, its `error` the reason as before; one laid out
  with a caveat (`warning`) likewise.

## Material and process notes

A pick whose body is gone makes it broken (`a pick is not there: …`), as
any annotation. Its `drawing` is a note's; on a face its leader ends in a
dot.

## Corners and centre lines on drawing views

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

## The model's items in drawing views

**A view's `model_annotations`** (`add_drawing_view`, `edit_drawing_view`;
off when left out; the `drawing` query's views and the file list it,
left out when off): the model's shown annotations whose plane the view
sees square on, each laid out by the drawing's engine (the same as the
drawing's own annotations: its paper text height, its defaults, the
drawing's decimals where the annotation has none) with the model's value,
format, tolerance, letter, frame and words, worked out whenever the sheet
is drawn, so they follow the model:

- a length (`distance`, `offset`, `axis_distance`, `center_distance`) a
  linear dimension between its measured ends, horizontal or vertical
  where they lie level or plumb in the view, else aligned; a radius and a
  diameter of their circle (end on, or from the side for a diameter on a
  leader); an angle between its rays;

- a note, a material or process note and a hole callout a note on a
  leader to the arrow's point with the model's lines; a datum label a
  datum label of its letter; a feature control frame a frame (one that
  stands under a dimension on a leader to that dimension's first point);

- a hole callout (and a frame under it) where the view sees its hole end
  on, whatever its own plane.

The `drawing` query's sheet asked for lists them as `model_items`:
`{"view", "name", "kind"` (the model's), `"type"` (the drawing's type
that draws it), `"label"` (its words on one line), `"box"}`. Group
`model-annotation`, its `id` `M:` and the annotation's name (`M:Offset1`;
not an annotation of the drawing's, which are `A<id>`).

| Command | Fields | Result |
|---|---|---|
| `drawing_model_items` | `drawing`, `sheet` (0), `views` (ids; all the sheet's when left out or empty), `sketch_dimensions`, `model_annotations` (each `true` when left out: switched on; `false` leaves it as it is) | `views` (those acted on), `switched` (those that changed); one undo step `Model Items on Sheet1 of Drawing1`, none when nothing changes; refused for a cut sheet, a view the sheet has not, and both `false` |
| `keep_drawing_model_items` | `drawing`, `view`, `names` (the model annotations the view draws; all of them when left out) | `annotations` (the new ids), `kept`; one undo step `Keep Offset1 in Drawing1`, `Keep 3 model annotations in Drawing1` |

## Line styles in drawing views

**The long dash double dotted pattern.** Every pattern takes `phantom`
now (ISO 128 type 05, the phantom line: 12, 1.5, 0.5, 1.5, 0.5, 1.5 mm),
the lines and arcs drawn by hand too (`add_drawing_annotation`,
`edit_drawing_annotation`; *Drawing defaults, sketches, patterns and
turned views*), written as `width` and `pattern` in files. Pens of the
`drawing` query: `phantom`, `phantom_thick`, `phantom_extra_thick`.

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

## Drawing templates of one's own: sizes, images and the title block

**Custom sheet sizes.** Wherever a sheet size is given (a sheet's `size`
in `add_drawing`, `add_drawing_sheet`, `edit_drawing_sheet`, a template's
`size`, `export_drawing`'s `sheet`, the design file) it is a name (`A4`
… `A0`, `ANSI_A` … `ANSI_E`) or `{"width": 500, "height": 300}` in mm,
each side 10 to 10 000 mm. Such a sheet lies as given: its `orientation`
turns nothing. A template of such a size brings it to a new drawing as a
named one does, and `save_drawing_template` keeps it. The `drawing`
query's sheet `size` is the name, or `custom` with the sheet's `width`
and `height`; the `drawings` query, the title block's `{size}` and the
simple block's SHEET cell name it `500 x 300 mm`. Exports are written at
that size (the PDF's page, the SVG's `width` and `height`, the DWG's
paper). Refused: a side out of range (`a sheet of its own size is 10 to
10000 mm each way`), an object with other fields than `width` and
`height`, an unknown name.

**Images in the title block.** A template's `title_block.images`: `[{"at":
[x, y], "size": [w, h], "data": "<base64>"}]`, mm from the block's lower
left corner, the file a PNG, JPEG or SVG image of 4 MB at most (known by
its bytes: the PNG and JPEG signatures, an SVG's root element). The
sheet's copy of the template keeps them, so a drawing carries its logo
wherever its design goes. An image is drawn whole in its box, its
proportions kept (a PNG's and a JPEG's pixels, an SVG's `viewBox`, else
its `width` and `height`), in the box's middle, under the block's lines
and texts. The `drawing` query's `title-block` group has it as `{"image":
"<base64>", "format": "png", "at": [x, y], "size": [w, h]}` (the fitted
box on the sheet); the exports: SVG an `<image>` with the file as a data
URL; PDF a PNG decoded (any colour type, bit depth and interlacing) as an
image with its transparency as a soft mask, a JPEG as it is, each file
once per document; an SVG image (mitcad#1627) in PDF, DXF and DWG as
its paths, read with usvg (CSS, `use`, transforms and shapes resolved):
in a PDF as vector paths fitted in its box as the sheet draws it, its
fills and strokes in their colours (a gradient as its mean colour),
opacities as transparency, strokes' widths, caps, joins and dashes, clip
paths; in DXF and DWG as lines (curves flattened within 0.01 mm) on a
layer per colour and line weight, `IMAGE_<colour index>_<weight>` (the
nearest colour index of the colour on white paper, 7 for black), a fill
as its path's closed outline, a stroke on the weight nearest its width.
An SVG image's text (mitcad#1637) goes in as the outlines of its glyphs,
filled and stroked as its paths: laid out by usvg in the first font of
its `font-family` the computer has (the system's fonts, read once per
run, and the bundled Droid Sans, embedded in the model as sketch text
embeds it in the geometry), else in Droid Sans, which is also every
generic family (`sans-serif`, `serif`, `monospace`, `cursive`,
`fantasy`) and the font of text that names none, so that such text has
the same outlines on every machine; a character the font lacks from
another font of the computer that has it.
A PNG or JPEG image in DXF and DWG (which hold no raster image), and an
SVG file usvg cannot read in any of the three, is its outline. The
export's `warnings` say what is left out or drawn otherwise (`a DXF file
holds no raster images: the title block's PNG and JPEG images are written
as their outlines`, `an SVG image of the title block cannot be read: the
PDF file has its outline`, for text in fonts the computer does not have
`the title block's SVG images name fonts this computer does not have
(Corporate Sans): the PDF file draws their text in Droid Sans` (each
`font-family` list as the file names it, several with `; ` between), for
characters no font of the computer has `the text of the title block's SVG
images has characters no font on this computer has: the DWG file cannot
draw them`, and for pictures inside an SVG image `the pictures inside the
title block's SVG images are left out of the DXF file`). Masks and
filters of an SVG image are not applied, and DXF and DWG draw its paths
without its clip paths.
Refused:
an image of no box, one that is no image, larger than 4 MB or no base64.
Template files may be 16 MB.

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_title_block` | `drawing`, `sheet` (0), `title_block`: the whole block as a template has it (`width`, `height`, `lines`, `fields`, `images`, `projection_symbol`); `show_frame`, `show_title_block` (as they are when left out; mitcad#2325) | `drawing`, `sheet`; undo step `Edit title block of Sheet1 of Drawing1`; nothing changed is no undo step |

It replaces the title block of the sheet's copy of its template; a sheet
of the simple title block gets a copy of the ISO template (`id`
`custom`, `name` `Custom`, without its size and projection method)
around the block given, which `save_drawing_template` can then save.
Refused as a template is (a field without a cell, an image that is
none) and when the block with the revision table's room does not fit in
the sheet's frame. The `drawing` query's drawn sheet gives what the
editor edits: `frame` (its corners), `title_box` (the block's corners on
the sheet) and `title_block_layout` (the block; the ISO template's for
the simple block).

- `show_title_block: false` leaves out the `title-block` group, its
  fields (the `drawing` query's `title_fields` is empty) and the
  `revision-table`; `check` and `fits` skip the block's size and whether
  the block with the revision table's room fits in the frame. The
  template keeps its `title_block` layout (needed as before; Blank's is an
  empty 180 x 36 mm block), which the title block editor starts from when
  the block is put back. The sheet's own title, drawing number, author
  and date stay in the design (the sheet's `title_block`) and show again
  with a template that has a block.

- The `drawing` query's sheet `template` gives `show_frame` and
  `show_title_block`; `drawing_templates` lists them in a template's
  data when false.

## Curved outlines and extreme points on drawing views; labels moved

**A view's label moved.** A section's label (`SECTION A-A`), a detail's
(`DETAIL B (2:1)`) and any view's own `label` is drawn under the middle of
the view's box, moved by the view's `label_offset` (sheet mm), which
`edit_drawing_view` sets: `label_move` (a drag: added to it) or
`label_offset` (where it goes; `[0, 0]` puts it back under the view; undo
step `Move the label of view 2 of Drawing1` when nothing else changes).
The offset is from the label's own place, so it moves with the view. The
`drawing` query lists each view's `label_offset` (null when it was not
moved) and, on the sheet asked for, its `label_box` (on the sheet, where
the application starts a drag). Files: a view's `label_offset`, left out
when none.

### Sheet process profiles > Cut sheets: kerf compensation and nesting

`add_cut_sheet` and `edit_cut_sheet` take `kerf` (mm, 0 to 10; 0 or left
out: none); the `drawing` query of a cut sheet gives it. `export_cut_sheet`
moves each loop's path half the kerf away from the material, outer loops
out and holes in (`cut_sheet::kerf_compensated`: each piece moved along
its normals, a line as a line and an arc as an arc about its centre
(mitcad#2570), other curves as the lines of their points; where two lines
meet the corner is mitred, a mitre longer than four times the offset
bevelled; where an arc meets another piece the path turns about the
corner outside it or both end where they cross inside it), so the beam
leaves each part at its size.

### Sheet process profiles > Flat Pack

`add_flat_pack` turns a box solid into the six plates of a laser-cut
box: the `flat_pack` feature (`features/flat_pack.rs`) and a cut sheet with its
plates nested (`add_cut_sheet` with `nest`), one undo step "Flat Pack";
refused, it leaves nothing (mitcad#2527).
The answer has the feature's `uid`, its `bodies`, the cut sheet's
`drawing` and its `warnings`. `width`, `height` and `kerf` are the cut
sheet's.

## Drawings: the dimensioning standard

- **Commands.** `add_drawing` takes `standard` (`iso`, `asme`); left out,
  the template's (`template`), else `iso`. `edit_drawing` takes `standard`
  (undo step `Edit Drawing1`): every dimension of the drawing follows. The
  `drawing` query gives `standard`. File: the drawing's
  `defaults.standard`, left out for `iso`, so drawings and files of before
  open as ISO and are written as they were.

## ASME callouts and short dimensions

The same groups serve the drawing editor and every export (PDF, SVG, DXF,
DWG). Code: `core/model-drawing/src/compose.rs` (`fits_in_line`,
`arrows_outside`, `dimension_arrows`, `elbowed`, `elbow_line`,
`ASME_SHOULDER`), `annotate.rs` (`round`, `unidirectional_text`,
`ValueText::lines`, `ValueText::write_beside`, `end_on_shift`). Tests:
`core/model-drawing/src/annotate_asme_leader_tests.rs` (radius and
diameter, one and three lines, either side, a drag across the centre, an
arc's drag; short vertical dimensions with and without room for the
value in line, the elbow on either side and below, ISO unchanged, a
retrieved sketch dimension), `annotate_asme_tests.rs`, and
`core/model-tests/drawing-views/src/asme_leader_tests.rs` (through the
JSON api: placed, dragged across the centre, a two-line diameter and a
short vertical dimension on either side, the `drawing` query's texts at
the places the PDF export writes them, the picks kept).

## ASME values past a line's end dragged from where they are

Code: `core/model-drawing/src/annotate.rs` (`moved`, `linear_feet`,
`asme_drawn_along`), `core/model-api/src/drawing_annotations.rs`
(`value_words`, `edit_drawing_annotation`), `drawing_spacing.rs`. Tests:
`core/model-drawing/src/annotate_asme_drag_tests.rs` (a drag of 0 mm and
of 5 mm past the end, either end and an aligned line, a value that fits,
ISO unchanged) and
`core/model-tests/drawing-views/src/asme_leader_tests.rs`
(`an_asme_value_past_its_line_s_end_is_dragged_from_where_it_is`: the
`drawing` query's text at the place the PDF export writes it, before and
after each drag).

## A drawing's own hole callouts

A drawing annotation of the type `hole_callout` (`add_drawing_annotation`
on a view, as the other leaders) writes a hole's size information on a
leader note, picked on the view instead of a hole table:

- **The `drawing` query** gives its entry the hole's lines as they are
  now, `lines`, and on one line each (split at `\n`) `measured`, what
  `replace` takes the place of (the panel's placeholder and Measured
  row); `label` is what the sheet writes, its lines joined by ` / `.

Code: `core/model/src/drawing/annotate_def.rs` (`AnnotationType::HoleCallout`
and its checks), `core/model-drawing/src/annotate.rs` (its layout and
`hole_callout_text`), `core/model-api/src/drawing_annotations.rs`
(`hole_callout_lines_of`, the `drawing` query's entry, the keep).
Tests: `core/model-drawing/src/annotate.rs` (`hole_callout_tests`: the
exact lines of a simple, a counterbored, a countersunk and a tapped hole
with texts before, after and in place of them, line breaks at their
inner ends), `core/model-drawing/src/annotate_callout_tests.rs` (the
arrow on the line to the centre placed left of, above and right of a
hole, dragged round it, snapped, a callout written before, a round face
seen from the side), `core/model-api/src/annotations.rs` (a format
edit keeping the line break),
`core/model-tests/drawing-views/src/hole_callout_tests.rs` (a counterbored
hole's lines following its diameter and depth, own texts kept, replace
and back, a tapped hole, a round face of no hole, a refused pick, the
file, undo, a kept model callout),
`core/model-tests/drawing/src/hole_callout_export_tests.rs` (PDF, SVG,
DXF and DWG), `app/tests/drawing_tools.cpp` and the UI test
`tools/ui-scripts/drawing-hole-callout.mitcad-ui` (Linux, Windows, macOS).
