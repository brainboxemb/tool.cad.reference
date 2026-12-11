{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "annotations",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/annotations.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/annotations.json)

Annotations scoped to the shown bodies and the edited feature

## Native reference text

## Annotations scoped to the shown bodies and the edited feature

GitHub mitcad/Mitcad#891: a note on another body covered the note on the
body in view. Each entry of the `annotations` (and `measurements`) query
now says what the model view scopes it by; nothing stored changes, and
drawings (`model_items`) bring the annotations in as before.

- `features`: the features its picks name, as `["F2", "F4"]` (always
  there; empty for one on the origin's planes and axes alone): those of
  its picks, of its plane's pick and, for a frame under a dimension, of
  that dimension's picks (`Document::annotation_features`; the same set
  that decides `rolled_back`, mitcad#1756). Rolled back ones keep it.
- `geometry_hidden: true` (only when so): a body its picks are on is not
  shown in the model view (`Document::annotation_geometry_shown` over
  `Document::shown_bodies`): its light bulb, an occurrence's on its path
  or its component's Bodies folder hides it, or Isolate leaves it out (the
  `instances` query's `visible` and the document's isolation, as the view
  draws the bodies; a machined occurrence's piece counts as the body it
  stands for). Every body must be shown, each at its pick's
  `occurrence` (at any placement when the pick names none): a dimension
  across two bodies needs both, a note on one placement of a component
  follows that placement. A frame under a dimension follows that
  dimension's picks (its own pick is only an anchor). A pick without a
  body (an origin plane, a construction feature's datum) needs nothing.
  The annotation's own `visible` is independent of it.

```json
{"query": "annotations"}
→ [{"name": "Note1", "kind": "note", "visible": true, "features": ["F2"], …},
   {"name": "Note2", "kind": "note", "visible": true, "features": ["F4"],
    "geometry_hidden": true, …}]
```

The application draws in the model view only the entries without
`geometry_hidden` and, while a feature's edit is open, those whose
`features` hold the edited feature (as they were listed when the edit
began, since the edit rolls them back) and those with no feature
(app/COMMANDS.md, "Annotations scoped to the shown bodies and the edited
feature").

Code: `core/model/src/document/annotations.rs` (`annotation_features`,
`shown_bodies`, `ShownBodies`, `annotation_geometry_shown`),
`core/model-api/src/annotations.rs` (`laid_out`). Tests:
`core/model-tests/analysis/src/annotation_scope_tests.rs` (two bodies
with a note on each, hidden and isolated; a dimension across both with a
frame under it and an annotation on the origin's planes; notes on two
placements of one component, an occurrence hidden and isolated; an
edit's roll-back keeping the notes' features).


## Queries

Other queries: [analysis](#analysis-queries), [components](#component-commands-and-queries),
`dxf_info` ([DXF](#dxf-into-sketches)), `cache` ([Caches](commands-2.md#caches)),
`tangent_chains` ([Tangent chains](commands-2.md#tangent-chains)), `measurements` and
`annotations`
([Measurement objects](commands-2.md#measurement-objects), [Annotations](commands-2.md#annotations)).

## Weld symbols on drawing views

| Command | Fields | Result |
|---|---|---|
| `add_drawing_annotation` with `"type": "weld"` | `drawing`, `view`, `picks` (one: an edge, a corner or a point, or a sheet point the view picks there), `at` (where the reference line starts, sheet mm), `weld` (below; a fillet on the arrow side when left out), `height` | `annotation`; one undo step `Add weld symbol 3 to Drawing1` |
| `edit_drawing_annotation` | `weld` (the whole symbol: what is not given goes), `move`, `at`, `picks`, `height` | `Edit weld symbol 3 of Drawing1`, `Move weld symbol 3 of Drawing1` |
| `propose_drawing_welds` | `drawing`, `view`, `members` (components of BUILD parts) and/or `picks` (annotation picks on the view, each the member its body is of); every joint the view shows when both are left out; `weld` (what each new proposal gets; a fillet on the arrow side when left out) | `annotations` (the new ids), `updated` (proposals whose edge was found again), `removed` (proposals of joints no longer there), `skipped` (`{"joint", "why"}`); one undo step `Propose weld symbol 3 in Drawing1`, `Propose 4 weld symbols in Drawing1`, `Update the proposed weld symbols of Drawing1`; nothing changed, no step |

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

## Duplicating drawing sheets and copying sheet items

| Command or query | Fields | Result |
| --- | --- | --- |
| `duplicate_drawing_sheet` | `drawing`, `sheet` | `drawing`, `sheet` (the copy's place), `name`; undo step `Duplicate Sheet1 of Drawing1` |
| query `copy_drawing_items` | `drawing`, `sheet`, `views`, `annotations` (ids; either may be left out) | `drawing`, `sheet`, `items` |
| `paste_drawing_items` | `drawing`, `sheet`, `items`, `at` or `offset` (sheet mm; neither: in place) | `drawing`, `sheet`, `views`, `annotations` (the new ids); undo step `Paste 3 items into Drawing1` |

## Measurement objects

The `measurements` query (the same as `annotations`) lists them in the
order added: the file form (`name`, `kind`, `color`, `visible`, `a`, `b`,
and the annotations' fields) and, measured at the marker:

- `values`: every value the picks have now, by kind (`{"distance": 40,
  "angle": 0, "offset": 40}`);

- `value`: the one of its own `kind`;

- where its dimension is drawn, in the design's coordinates: `points`
  (`[p, q]`: a length's two ends — the closest points, for `offset` the
  closest point on `a` and its foot on `b`'s plane along the normal, for
  `axis_distance` the `axis_points`, for `center_distance` the two
  centres; a `radius` from the centre to a point of the circle, a
  `diameter` across it) with, for a circle, `center`, `axis` (its unit
  normal) and `radius`; for an `angle` `arc`: `{"center", "from", "to"}`,
  the corner and the unit rays that bound the sector measured (the angle
  between them is the value): where two lines come closest, where two
  planes meet nearest the closest points (the rays in the planes, square
  to where they meet), where a line meets a plane (the line and its shadow
  in the plane); parallel picks have the middle of the closest points and
  no sector;

- or `error` instead of `value` and the geometry: `a pick is not there:
  <why>` (a body or a face that is gone, rolled back or no longer named so)
  or `the picks have no <kind> now`. Such a measurement is broken: it stays
  in the design and is measured again when its picks come back (an undo,
  the marker rolled forward). A broken one is a warning about it (`level`
  `warning` and its `notices`, mitcad#1040), unless its picks (its plane's
  pick, a frame's dimension's picks) name a feature after the timeline
  marker (mitcad#1756: a sketch edited rolls the timeline back to it): then
  it is `"rolled_back": true`, with its `error` and without `level` or
  `notices`, rolled back as those features are
  (`Document::annotation_rolled_back`, `MeasurePick::features`: a body's
  maker, the features of a face's, an edge's or a vertex's name, a datum
  feature). With the marker at the end a pick that is gone is broken.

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

- **The file.** While every annotation has only the fields of the
  measurement objects of mitcad#649 (a dimension's `name`, `kind`,
  `color`, `visible`, `a`, `b`: plain measurements made through the API)
  they are written as `measurements`, which older versions read; once one
  has another field, all are written as `annotations`. Both are read. The
  application's Keep stores a `plane` and the places from the view, so a
  design with dimensions kept from the view needs this version.

The `annotations` query lists them as the `measurements` query does (the
file form; `values`, `value`, `points` … of a dimension, or `error`), and,
where the annotation is not broken:

- `label`: a dimension's value in words — `main` (the own text before, the
  prefix, the value in the document's length unit — written after the
  value unless millimetres — or degrees, a symmetric tolerance `±0.1` or a
  fit code), `upper` and `lower` stacked after it (deviations `+0.2`
  `-0.1`, a zero as `0`; limits; a fit's deviations with `brackets`; a
  tolerance with the decimals it needs, up to four, both of a stack with
  the same, not the value's),
  `after`, `tolerance` (the tolerance alone in words), `warning`, and
  `text`, all on one line (`Ø20 H7 (+0.021/0) THRU`, `10.1/9.9`); a
  note's `lines` and `text` (`Deburr / all edges`, also when broken);

- `deviations`: `{"upper", "lower"}` of its tolerance (mm or degrees);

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

`add_annotation` makes a datum of a `letter` (or `kind: "datum"`), a
frame of a `frame`; `edit_annotation` changes `letter`, `frame` (whole)
and `on` (`null` for a leader again). A datum still named by its letter
(`DatumA`) is renamed with a new letter (`DatumD`); frames referring to a
datum whose letter changes refer to the new letter (the same step; refused
when a frame would then refer to a letter twice: `Frame1: datum C is
referred to twice`); the letters a frame refers to and its `on` are
stored trimmed. A datum or a frame on a leader stands on a face, an
edge, an axis or a plane: a vertex or a datum point is refused (`a
datum label stands on a face, an edge, an axis or a plane, not on a
point`). Common datums (`A-B`, one datum from two features) are not
supported yet: a frame's datum is one label's letter. A datum, a frame
and a note keep their kind (`a frame stays a frame, a dimension a
dimension`); a letter in use is refused (`datum A exists`). Files keep
them as `annotations`; a file with one letter on two labels is refused
on load as an edit would refuse it (`annotations[1]: datum A is
lettered on DatumA and on DatumB`, mitcad#713). A frame under a
dimension whose pick is a vertex, a datum point or a whole body goes
onto a leader with another pick in the same edit (`"on": null, "a": …,
"at": …`): the check takes the new pick.

## Drawings in the design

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

## Annotations on drawing views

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

Files: a view's `annotations` (`id`, `type`, `picks`, `along`,
`line_offset`, `text_offset`, `at`, `format`, `tolerance`, `text`,
`letter`, `frame`, `finish`), `center_marks`, `retrieved_dimensions`; a
sheet's `notes` (`id`, `text`, `at`, `height`); left out when empty or
off. Ids are unique among a drawing's annotations and notes; a drawing's
datum letters too. A component's copy maps its drawings' picks (bodies,
occurrences, the features in edge and face names).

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

## Drawing defaults, sketches, patterns and turned views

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

## Notices

- **Annotations.** A broken annotation is a warning: its entry in the
  `annotations` and `drawing` queries has `level` `warning` and a
  `notices` entry about it, its `error` the reason as before; one laid out
  with a caveat (`warning`) likewise.

## The model's items in drawing views

| Command | Fields | Result |
|---|---|---|
| `drawing_model_items` | `drawing`, `sheet` (0), `views` (ids; all the sheet's when left out or empty), `sketch_dimensions`, `model_annotations` (each `true` when left out: switched on; `false` leaves it as it is) | `views` (those acted on), `switched` (those that changed); one undo step `Model Items on Sheet1 of Drawing1`, none when nothing changes; refused for a cut sheet, a view the sheet has not, and both `false` |
| `keep_drawing_model_items` | `drawing`, `view`, `names` (the model annotations the view draws; all of them when left out) | `annotations` (the new ids), `kept`; one undo step `Keep Offset1 in Drawing1`, `Keep 3 model annotations in Drawing1` |

## The eyes of a component's folders

| Command | Fields | Result |
|---|---|---|
| `set_folder_visible` | `component` (an id such as `C1` or a component's name; left out: the root, `C0`), `folder` (`bodies`, `sketches`, `construction`, `origins` (the component's origin and joint origins, mitcad#3997), or the root's `annotations`, mitcad#2041), `visible` | undo step `Hide Sketches` / `Show Bodies` / `Hide Construction` / `Hide Annotations` / `Show Origins` unless nothing changes; nothing recomputed; a component that is not there is refused, and `annotations` of another component than the root (`only the root has an Annotations folder`) |

- `annotations` (mitcad#2041): the root's Annotations folder in the
  Browser, which holds all the design's annotations (the `annotations`
  query's). Hidden, the application draws none of them in the view and
  none can be picked there; each one's own light bulb
  (`set_measurement_visible`, `edit_annotation`'s `visible`) stays as it
  is and can still be changed, and the `annotations` query lists them
  with their own `visible` as before. A drawing brings in the annotations
  by their own light bulbs (`drawing_model_items`), as a hidden Bodies
  folder leaves a drawing's bodies as they are. Kept in the file as
  `"display": {"folders": {"C0": {"annotations": true}}}`.

- The `document` query's `display` has `"folders": {"C0": {"bodies":
  bool, "sketches": bool, "construction": bool, "annotations": bool,
  "origins": bool}}` (true: shown; `annotations` only in the root's;
  `origins` in every component's, mitcad#3997) for each component with
  a hidden folder (left out while every folder is shown).
