{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "annotations",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/annotations.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/annotations.json)

Annotations \> \`annotations\`

## Native reference text

Annotations > `annotations`

| Query | Fields | Result |
|---|---|---|
| `annotations` | `measure_hidden` (false: hidden ones are listed unmeasured) | the annotations in the order added, each in its file form with what it measures and how it is drawn (below) |

## Queries

Other queries: `sketch` ([Sketch queries](sketch-geometry.md#sketch-queries)),
[analysis](construction-measure.md), [components](assemblies.md#component-commands-and-queries),
`dxf_info` ([DXF](import-export.md#dxf-into-sketches)), `cache` ([Caches](#caches)),
`tangent_chains` ([Tangent chains](#tangent-chains)), `placement_features`
([Features that insert, move or
join](#features-that-insert-move-or-join)), `discard_history`
([Discard History](#discard-history)), `feature_inputs` ([Feature
inputs](#feature-inputs)), `policy`, `policies`, `sketch_supports`
([Design policy](#design-policy)), `project_policy` ([A project's policy
and presets](#a-projects-policy-and-presets)), `measurements` and
`annotations`
([Measurement objects](construction-measure.md#measurement-objects), [Annotations](drawing-annotations.md#annotations)).

## Notices

- **Annotations.** A broken annotation is a warning: its entry in the
  `annotations` and `drawing` queries has `level` `warning` and a
  `notices` entry about it, its `error` the reason; one laid out
  with a caveat (`warning`) likewise.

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
  `warning` and its `notices`), unless its picks (its plane's pick, a
  frame's dimension's picks) name a feature after the timeline marker (a
  sketch edited rolls the timeline back to it): then it is
  `"rolled_back": true`, with its `error` and without `level` or
  `notices`, rolled back as those features are
  (`Document::annotation_rolled_back`, `MeasurePick::features`: a body's
  maker, the features of a face's, an edge's or a vertex's name, a datum
  feature). With the marker at the end a pick that is gone is broken.

## Drawings in the design

| Command | Fields | Result |
|---|---|---|
| `add_drawing` | `component` (uid or name; the root when left out), `name` (the next free `Drawing<n>`); the first sheet's `size`, `orientation`, `projection`, `title_block`, `units`, `annotations` ([A sheet's setup](#a-sheets-setup)) and `template` (its `size`, `projection`, `standard` and `dimension_color` when they are not given, [Drawing templates and revisions](#drawing-templates-and-revisions)); the drawing's `decimals`, `text_height`, `standard` and `dimension_color` ([Drawing settings](#drawing-settings)); `layout` (instead of an empty sheet: `export_drawing`'s fields without `path` and `format`, laid out as the export lays them out, its views placed by the layout's own projection; the root's drawings only; [Exporting drawings](#exporting-drawings)) | `drawing`, `name`, `component`, `sheets` (how many), `warnings`; undo step `Add Drawing1` |
| `edit_drawing` | `drawing`, `name`, and the drawing's settings ([Drawing settings](#drawing-settings)): `decimals`, `text_height`, `standard`, `center_pattern`, `center_reach`, `letter_gap`, `sections_along_line`, `drag_box`, `extension_gap`, `decimal_separator`, `grid`, `snap_grid`, `label_height`, `paper_units`, `line_widths` with `thin_width`, `thick_width` and `extra_thick_width`, `length_display`, `fraction_precision`, `dimension_color`; a cut sheet takes its `name` only | `drawing`; undo step `Rename Drawing1` (a name alone) or `Edit Drawing1` |
| `delete_drawing` | `drawing` (a drawing or a cut sheet) | `drawing`; undo step `Delete Drawing1` |
| `add_drawing_sheet` | `drawing`, `sheet` (where it goes, from 0; the end when left out), `name` (the next free `Sheet<n>`), and the sheet's `size`, `orientation`, `scale` ([The sheet's own scale](#the-sheets-own-scale)), `projection`, `title_block`, `units`, `annotations` and `template`; what is left out is the last sheet's (its template and its title block's values too; not its views, linked views, text notes and what is drawn on it) | `drawing`, `sheet`; undo step `Add Sheet2 to Drawing1` |
| `delete_drawing_sheet` | `drawing`, `sheet`; refused for a drawing's last sheet | `drawing`, and `deleted`: the views on other sheets that came from the sheet's views and go with them, left out when there are none; undo step `Delete Sheet2 of Drawing1` |
| `add_drawing_view` | `drawing`, `sheet` (0), `type` (`base`, `projected`, `section`, `detail`, `auxiliary`) and the fields of its type ([Views](#views)): a base view's `direction`, `camera`, `subject`, `frame`, `explode`; `parent` of the others; a projected view's `side` and `inherit_breaks`; an auxiliary view's `edge`; a section's `line` or `path` with `cut`, `flip`, `bounded`, `section_type`, `placement` and `hatch` ([Section views](#section-views)); a detail's `center` and `radius` ([Detail views](#detail-views)); `letter`; and for every view `at`, `scale`, `style`, `label`, `center_marks`, `retrieved_dimensions`, `model_annotations`, `thread_symbols` and `on_grid`. Refused on a cut sheet | `drawing`, `sheet`, `view` (its id); undo step `Add view 3 to Drawing1` |
| `edit_drawing_view` | `drawing`, `view`, and what changes ([Views](#views)): `place` or `move`, `scale`, `style`, `label`, `label_offset`, `label_move`, `rotation`, `aligned`, `hidden`; a base view's `direction`, `camera`, `frame`, `subject`, `explode` and `warn_out_of_date`; a projected view's `side` and `inherit_breaks`; `letter`, `letter_move`, `letter_reset`; a section's `hatch`, `flip`, `bounded`, `depth` ([Section Depth](#section-depth)), `section_type`, `placement`, `line`, `path`, `cut`, `arrow_move` and `arrow_reset` ([Section views](#section-views)); a detail's `center` and `radius`; `breaks`, `add_break`, `edit_break` ([Breaks](#breaks)); `local_sections`, `add_local_section`, `edit_local_section`, `local_section_depth`, `remove_local_section` ([Local sections](#local-sections)); a Flat Pattern view's `bend_notes` and `flipped` ([Flat Pattern views](#flat-pattern-views)); `center_marks`, `retrieved_dimensions`, `model_annotations`, `thread_symbols`; `hide_placements`, `show_placements`, `in_views`, `hidden_placements` ([Bodies and components hidden in a view](#bodies-and-components-hidden-in-a-view)). A cut sheet's part takes `place`, `move` and `rotation` only, a linked drawing view `place`, `move`, `scale` and `hidden` only | `drawing`; undo step `Move view 3 of Drawing1` (a move alone) or `Edit view 3 of Drawing1` (other steps are named where their fields are described) |
| `delete_drawing_view` | `drawing`, `view`; on a cut sheet a part; a linked drawing view alone, its design untouched | `drawing`, `deleted`: the view and the views that come from it; undo step `Delete view 3 of Drawing1` |

| Query | Fields | Result |
|---|---|---|
| `drawings` | none | the design's drawings and cut sheets, each `drawing`, `name`, `kind` (`drawing` or `cut_sheet`), `component`, `component_name`, `exported`, `sheets`. A drawing's sheet: `name`, `size`, `views` (how many, its linked drawing views too), `frame` and `title_block` (whether its template draws them), `contents` (its views, each `view`, `type`, `parent`, `letter`, `label`, `hidden` and `annotations` (`annotation`, `type`, `hidden`), a base view of a Display State also `display_state` (its name) and `display_state_gone` (true when the design no longer has it), a model space view (a base view of the drawing's 2D model space) `"model_space": true` and `model_space_number` (the application names it Model Space View with that number, not Base View: [Model space view numbers](#model-space-view-numbers)), its linked drawing views with `"type": "linked"`; a view out of date is marked, [Out-of-date views](#out-of-date-views)), `items` (its own items on no view, each `annotation` and `type`: *The sheets' contents* below) and `out_of_date_views`; a cut sheet's one sheet: `name`, `size` (`600 x 300 mm`) and `views` (its parts) |

### Drawings in the design > A sheet's setup

`add_drawing`, `add_drawing_sheet` and `edit_drawing_sheet`
([its entry](drawing-annotations.md)) take a sheet's setup:

- `annotations`: `{"dimensions", "hole_table", "sketch_dimensions"}`,
  File › Export Drawing's automatic annotations, all off for a new
  drawing (those of its options for one laid out from a `layout`);

### Drawings in the design > The `drawing` query: a drawing

The `drawing` query ([its entry](drawing-annotations.md); `drawing`,
`sheet` (0), `geometry` (true), `title`, `cached` (false)) gives the
drawing's settings ([Drawing settings](#drawing-settings)) and its
`sheets`, each with `name`, `size`, `orientation`, `projection`, `width`,
`height`, `title_block`, `units`, `annotations`, `template` and `views`
(each view's fields: [The `drawing` query: a view](#the-drawing-query-a-view)).
The sheet asked for is drawn: each view's `box` on the sheet (null when
it shows nothing), its `warnings` or `error` ([Views](#views)), the
sheet's `scale` (its first base view's) and `warnings`, and with
`geometry` its `groups` as the export writes them and `pens`:

- a group: `class`, `id`, `items`: `{"line": [a, b], "pen"}`, `{"arc":
  {"center", "radius", "start", "end"}, "pen"}`, `{"polyline": points,
  "closed", "pen"}`, `{"fill": points}`, `{"shade": points, "from", "to",
  "colors"}` (a linear gradient: `colors[0]` at `from`, `colors[1]` at
  `to`, sRGB 0–1, [Shaded drawing views](#shaded-drawing-views)) and
  `{"text", "at", "height", "width", "angle", "anchor"}` (`width`: how
  wide the layout measures the text in sheet millimetres, Helvetica's
  advances as the PDF writes it; the application paints it that wide);

- pens: `thick`, `extra_thick`, `thin`, `hidden`, `hatch`, `chain`,
  `frame`, and for lines and arcs drawn by hand `dashed_thick`,
  `dashed_extra_thick`, `chain_thick`, `chain_extra_thick`
  ([A drawn line's width and pattern](#a-drawn-lines-width-and-pattern));

- `pens`: the writers' widths and dashes of those pens in sheet
  millimetres (`{"thick": {"width": 0.35, "dashes": []}, "extra_thick":
  {"width": 0.7, …}, …}`): the application draws the sheet with them;

- the groups: `view` (`id` `view-front`, … by its direction,
  `view-section`, `view-detail`, else `view-V<id>`), `view-label`,
  `section-line`, `detail-circle`, the automatic annotations' groups,
  `frame`, `title-block`; each view drawn names the `group` of its lines
  (`view-front`), which the application draws scaled while a new scale
  is worked out.

### Drawings in the design > The `drawing` query: a view

Each view of a sheet (`view_json` in `core/model-api/src/drawings.rs`):
`id`, `type`, `parent`, `parent_sheet`
([Views moved to another sheet](#views-moved-to-another-sheet)), `place`,
`scale` and `scale_text`, `own_scale`, `sheet_scale` and `sheet_scale_text`
([Views at the sheet's scale](#views-at-the-sheets-scale)),
`automatic_scale` (what it would be without its own: its parent's, twice
that for a detail, 1:1 for a base view), `style`, `own_style`,
`no_hidden_lines` (why the style's `hidden_lines` draws nothing in it:
`"section"` for a section and a detail of one; null when the style
decides, [Hidden edges in isometric views](#hidden-edges-in-isometric-views)),
`label`, `label_offset`, `letter_offsets`, `arrow_offsets`, `aligned`
(`"x"`, `"y"`, an auxiliary view's line as `[dx, dy]`, or null),
`breaks`, `can_inherit_breaks`, `inherit_breaks`, `inherited_breaks`,
`local_sections`, `center_marks`, `retrieved_dimensions`,
`model_annotations`, `annotations` (their ids), `rotation`, `sketch`
(the ids of what is drawn in it), `lines` (its line styles),
`body_edges` (its hidden and tangent edges per body),
`hidden_placements` and, when it hides any, `hidden_placement_names`
([Bodies and components hidden in a
view](#bodies-and-components-hidden-in-a-view)), `explode`,
`hidden`, `frame`, `thread_symbols`, `show_zone` and, on the sheet drawn,
the `zone` its label names ([A sheet's zones](#a-sheets-zones)); a base
view's `direction` and
`subject`, a projected view's `side`, a section's `letter`, `hatch`,
`span`, `bounded`, `depth`, `cut`, `section_type` and `placement`, an auxiliary
view's `letter`, `toward_eye` and `origin`, a detail's `letter` and
`circle` (`center` and `radius` on the sheet). Each field is described
with its view type ([Views](#views), [Section views](#section-views),
[Detail views](#detail-views), [Local sections](#local-sections),
[Line styles in drawing views](#line-styles-in-drawing-views),
[Hidden and tangent edges per body](#hidden-and-tangent-edges-per-body)).

## Copying and pasting drawing items

| Query | Fields | Result |
| --- | --- | --- |
| `copy_drawing_items` | `drawing`, `sheet`, `views` (ids; may name linked views), `annotations` (ids); either may be left out | `drawing`, `sheet`, `items` (`views`, `linked`, `view_items`, `notes`, `sketch`, `anchor`) |

| Command | Fields | Result |
| --- | --- | --- |
| `paste_drawing_items` | `drawing`, `sheet`, `items` (as `copy_drawing_items` gave them), `at` or `offset` (sheet mm; neither: in place), `from` (the drawing copied from, the copy's `drawing`; left out: this drawing), `other_design` (true: copied from another design; default false) | `drawing`, `sheet`, `views` (the new ids, the linked views' among them), `annotations` (the new ids); undo step `Paste 3 items into Drawing1` |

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

## The model's items in drawing views

| Command | Fields | Result |
|---|---|---|
| `drawing_model_items` | `drawing`, `sheet` (0), `views` (ids; all the sheet's when left out or empty), `sketch_dimensions`, `model_annotations` (each `true` when left out: switched on; `false` leaves it as it is) | `views` (those acted on), `switched` (those that changed); one undo step `Model Items on Sheet1 of Drawing1`, none when nothing changes; refused for a cut sheet, a view the sheet has not, and both `false` |
| `keep_drawing_model_items` | `drawing`, `view`, `names` (the model annotations the view draws; all of them when left out) | `annotations` (the new ids), `kept`; one undo step `Keep Offset1 in Drawing1`, `Keep 3 model annotations in Drawing1` |

### Lines, arcs, texts and centre patterns > Lines, arcs and texts outside the model

`add_drawing_annotation` takes `"type": "line"` (`points`: its two ends),
`"arc"` (`points`: its centre, its start and its end, counter-clockwise
from the start; an end the way the start lies makes a whole circle) and
`"text"` with a `view` (`at`, `text`, `height`), each with a pen (below;
not a text's) and, instead of a view, a `sheet` (0): points are sheet
millimetres. On the sheet they are kept in sheet millimetres (a text on
the sheet is a text note); in a view in its coordinates (model
millimetres in the view's plane), so that they move, scale and turn with
the view; they pick nothing of the model and follow nothing else. Their
ids are the drawing's annotation ids: `edit_drawing_annotation` takes
`points` (as when added), `pen`, `width`, `pattern`, `text`, `height`,
`at` (a text's place) and `move` (a drag on the sheet), undo steps `Add
line 4 to Drawing1`, `Move arc 5 of Drawing1`, `Edit text 6 of
Drawing1`; `delete_drawing_annotation` deletes them, and a view's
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

## Annotations

**Broken and rolled back.** A broken annotation is a warning: its entry
in the `annotations` and `drawing` queries has `level` `warning` and a
`notices` entry about it, its `error` the reason; one laid out with a
caveat (`warning`) likewise. An annotation whose picks name a feature
after the timeline marker (its picks, its plane's pick and, for a frame
under a dimension, that dimension's picks: its `features`) and whose pick
is not there is rolled back with the marker, as those features are (a
sketch edited rolls the timeline back to it): `rolled_back: true`, no
warning; it comes back when the marker does. With the marker at the end
nothing is rolled back (`Document::annotation_rolled_back`).

**The file.** While every annotation has only the fields of the
measurement objects (a dimension's `name`, `kind`, `color`, `visible`,
`a`, `b`) they are written as `measurements`; once one has another
field, all are written as `annotations`. Both are read. `number` and
`shows` are kept with the Notebook's entry of the file, so that a version that
does not know them reads the annotations as before. A file with one
datum letter on two labels is refused on load as an edit would refuse it
(`annotations[1]: datum A is lettered on DatumA and on DatumB`). The
application's Keep stores a `plane` and the places from the view.

### Annotations > `add_annotation`

- **A preview.** `"preview": true` checks and places the annotation as
  it would be added (the same checks, the same refusals, the same view's
  suggestion) and returns it as the [`annotations`](#annotations-1) query
  will list it once added — its `name` (the next free one), `kind`,
  `label`, `drawing` laid out after the annotations there, its texts'
  height with it among them — with `"preview": true`, without storing
  anything: the document and the undo stack stay as they were (one that
  would be broken at once is refused with why). The Make tab's Annotate
  panels draw it, dimmed, before Add, so the preview and the annotation
  added come from the same code
  (`a_preview_is_what_add_annotation_adds_and_changes_nothing` in
  `core/model-tests/analysis/src/annotation_tests.rs`).

### Annotations > `annotations`

The `annotations` query lists them as the [`measurements`
query](construction-measure.md#measurement-objects) does (the file form;
`values`, `value`, `points` … of a dimension, or `error`; a hidden one
unmeasured unless `measure_hidden`), and, where the annotation is not
broken:

- `label`: a dimension's value in words — `main` (the own text before, the
  prefix, the value in the document's length unit — written after the
  value unless millimetres — or degrees, a symmetric tolerance `±0.1` or a
  fit code), `upper` and `lower` stacked after it (deviations `+0.2`
  `-0.1`, a zero as `0`; limits; a fit's deviations with `brackets`; a
  tolerance with the decimals it needs, up to four, both of a stack with
  the same, not the value's), `after`, `tolerance` (the tolerance alone in
  words), `warning`, and `text`, all on one line (`Ø20 H7 (+0.021/0)
  THRU`, `10.1/9.9`); a note's `lines` and `text` (`Deburr / all edges`,
  also when broken); a datum's and a frame's as [Datums and feature
  control frames](#datums-and-feature-control-frames) give them; a hole
  callout's as [Hole callouts and the reference
  look](#hole-callouts-and-the-reference-look) give them;

- `disagrees: true` (only when so): its own text in place of the value is a
  number that the geometry does not measure, as a dimension of a STEP file
  can bring ([Annotations in STEP AP242
  files](import-export.md#annotations-in-step-ap242-files)); `label`'s
  `warning` says both, `the text gives 20.25, the geometry measures 20`;

- `deviations`: `{"upper", "lower"}` of its tolerance (mm or degrees);

- `drawing`, in the design's coordinates: `plane` (`origin`; `x` and `y`,
  the unit axes `text_offset` is along — a length's dimension line and
  across it, the tangent at an angle's arc's middle and its radius there,
  a circle's `across` of its axis and square to it, a note's text and up —
  and `normal`; a right-handed frame), `line_offset` and `text_offset` (the
  ones in use: dragging adds to them), `extension_lines` (from a measured
  point to the dimension line: the application leaves a gap at the point
  and runs past the line), `dimension_lines` (a length's line, run on
  under text moved past an end; a radius from the centre or a diameter
  across, run on to text outside the circle; a note's leader from its
  text to its point, then its landing), `arcs` (`center`, `radius`,
  `from`, `to` unit rays, `normal`), `arrows` (`tip` and the unit
  `direction` it points along: outwards at a length's ends and on a rim,
  along an angle's arc, at a note's point), `center` (a circle's, for its
  centre mark), `text` (`at`: its middle on the line, or a note's start;
  `direction` and `up`, unit vectors in the plane), `text_height` (mm, the
  design's), and a leader's `align`, `terminator` and `under_lines`
  ([Hole callouts and the reference look](#hole-callouts-and-the-reference-look)).
  A length's extension line starts at its measured point, or at its
  bodies' outline on the line's side where its pick is a plane; a length
  with such a pick also has `line_reach`, how it goes on when its line is
  dragged ([A length's line dragged](#a-lengths-line-dragged)). The
  application keeps the text readable within its plane (ISO 129-1), sets
  it `text_height` high in the plane (at least 9 pixels on screen) and
  sizes arrowheads by it;

- `features`: the features its picks name, as `["F2", "F4"]` (always
  there; empty for one on the origin's planes and axes alone): those of
  its picks, of its plane's pick and, for a frame under a dimension, of
  that dimension's picks (`Document::annotation_features`; the same set
  that decides `rolled_back`). Rolled back ones keep it;

- `geometry_hidden: true` (only when so): a body its picks are on is not
  shown in the model view (`Document::annotation_geometry_shown` over
  `Document::shown_bodies`): its light bulb, an occurrence's on its path
  or its component's Bodies folder hides it, or Isolate leaves it out (the
  `instances` query's `visible` and the document's isolation, as the view
  draws the bodies; a machined occurrence's piece counts as the body it
  stands for). Every body must be shown, each at its pick's `occurrence`
  (at any placement when the pick names none): a dimension across two
  bodies needs both, a note on one placement of a component follows that
  placement. A frame under a dimension follows that dimension's picks
  (its own pick is only an anchor). A pick without a body (an origin
  plane, a construction feature's datum) needs nothing. The annotation's
  own `visible` is independent of it.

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
feature"). Drawings bring the model's annotations in by their own light
bulbs (a view's `model_annotations`, [The model's items in drawing
views](drawing-views.md#the-models-items-in-drawing-views)).

## Annotations on drawing views

**Files**: a view's `annotations` (`id`, `type`, `picks`, `along`,
`line_offset`, `text_offset`, `at`, `tip_along`, `format`, `tolerance`,
`text`, `letter`, `frame`, `finish`, `weld`, `edge_break`, `table`,
`height`, `color`, `arrows`, `reach`, `pattern`, `reverse_a`,
`reverse_b`, `terminator`, `text_from_center`, `turn`, `reference`,
`pitch_circle`, `angular_spacing`, `inspection_outline`, `hidden`), its
`sketch` (lines, arcs, texts and hatches drawn in it); a sheet's `notes`
(`id`, `text`, `at`, `height`; a sheet's surface finish symbol `finish`
and no `text`) and `sketch`; each left out when empty, off or at its
default. Ids are unique among a drawing's annotations and notes; a
drawing's datum letters too. A file with a field this version does not
know is refused (`deny_unknown_fields`).

#### Annotations on drawing views > Dimensions > Linear and ordinate dimensions

`series`: `"baseline"` makes a linear dimension from the first pick to
each other one, their lines 7 mm apart; `"chain"` from each to the next,
in a row. Each is its own annotation (`annotations` of the result), in
one undo step `Add 2 dimensions to Drawing1`.

#### Annotations on drawing views > Dimensions > A dimension's value

- **Its words** are the model's annotations' ([`annotations`](#annotations-1)'s
  `label`), in the sheet's length unit and the drawing's decimals unless
  its own `format.decimals` (clearing it takes the drawing's again), and
  the drawing's Decimal Separator ([A drawing's Decimal
  Separator](drawing-views.md#the-decimal-separator)).

### Annotations on drawing views > Lines, arcs, texts, rectangles and hatches

- **A rectangle**: `"type": "rectangle"` with `points` (two opposite
  corners on the sheet), the pen (`pen`, `width`, `pattern`) and `view` or
  `sheet`: four `line`s, ids from the next free on, around from the first
  corner (to the second's x, to the second, to the first's x, back to the
  first), its sides along the sheet's axes (in a turned view too: each
  corner is taken into the view's coordinates), each with the pen, in one
  undo step `Add rectangle <first id> to <drawing>`; the answer has
  `annotation` (the first line's id) and `annotations` (the four). In a
  view `refs` gives one pick or `null` per corner; a corner's pick goes to
  the two lines that meet there (the first line's `from_ref` and the
  last's `to_ref`; the second's `to_ref` and the third's `from_ref`),
  checked as a line's. Refused: corners on one line across or up the
  sheet (`a rectangle has a width and a height`), other than two points,
  `refs` other than two, `refs` on the sheet, and `at`, `text`, `height`,
  `angle` or `spacing`. Each line is then a line as any other.

The `drawing` query lists them among the sheet's `annotations` in their
file form (`type`, `id`, `from` and `to`; `center`, `radius`, `start`,
`end` in radians; `text`, `at`, `height`; `pen`, `width`, `pattern`;
their references) with `view` (null on the sheet), `label` (a text's
lines joined by ` / `, else `line`, `arc` or `hatch`) and `box`; a view
lists their ids under `sketch`. Group: `sketch` (`A<id>`). Files: a
sheet's and a view's `sketch`, left out when empty (a sheet's holds no
hatch). A line or an arc a local section's boundary runs along cannot be
deleted while the local section is there ([Linked sketched local-section
boundaries](drawing-views.md#linked-sketched-boundaries)).
A text note's, a text's and a leader note's `{param:Name}` and property
names are filled in when drawn ([Parameters in drawings'
texts](parameters.md#parameters-in-drawings-texts),
[Properties in drawings' notes and
texts](parameters.md#properties-in-drawings-notes-and-texts)).

### Annotations on drawing views > Colours, letters and hidden annotations

**Hidden annotations.** `edit_drawing_annotation` with `"hidden": true`
hides an annotation on a view (dimensions, centre marks, notes, symbols,
tables, balloons), `false` shows it again. Alone, the undo step is `Hide
dimension 4 of Drawing1`, `Show note 5 of Drawing1`; with other fields it
is the edit's. Hiding or showing recomputes nothing, and an annotation is
hidden without its view being worked out (so one whose view cannot be
drawn hides too). A text note on the sheet and a line, an arc or a text
drawn on the sheet or in a view are not hidden (`a text note has a text,
a place and a height only`, `only an annotation on a view is hidden or
shown again`). Nothing is removed: the annotation keeps its picks and
places; the file writes `"hidden": true` (left out when shown). An
annotation not drawn (its own `hidden`, or its view hidden) is listed
among the sheet's `annotations` with `shown: false` (`hidden`: its own
flag), `broken` false and no `box` or `label`, and is not laid out (no
warning about it); a drawn one has `shown: true`, `hidden: false`. The
export and File › Print draw the sheet as the query does, so they leave
hidden items out ([Hidden views and annotations, and the sheets'
contents](drawing-views.md#hidden-views)).

### Weld symbols on drawing views > `propose_drawing_welds`

| Command | Fields | Result |
|---|---|---|
| `propose_drawing_welds` | `drawing`, `view`, `members` (components of BUILD parts) and/or `picks` (annotation picks on the view, each the member its body is of); every joint the view shows when both are left out; `weld` (what each new proposal gets; a fillet on the arrow side when left out); `from_model` (the model's Weld features instead of BUILD's joints) | `annotations` (the new ids), `updated` (proposals whose edge was found again), `removed` (proposals of joints no longer there), `skipped` (`{"joint", "why"}`); one undo step `Propose weld symbol 3 in Drawing1`, `Propose 4 weld symbols in Drawing1`, `Update the proposed weld symbols of Drawing1`; nothing changed, no step |

## Tables on drawing views

The `drawing` query's entry of a table has `columns` (shown), `available`
(`column`, its shown `header` and its own `default_header`: its type's
own and a parts list's property columns), `sort`, `rows` (how many), a
parts list's `empty_columns` (its shown `part_number` and `description`
columns that have an empty cell, for the panel's hint), a bend table's
`cells` (the rows' texts), `grid` ([A table's columns and
rows](#a-tables-columns-and-rows)), `shown_title` and `default_title`
([A drawing table without a title](#a-drawing-table-without-a-title))
and `label`: a hole table's rows' cells
(`A1 20 15 Ø6.6 THRU -; A2 60 5 Ø6.6 THRU -`, `no holes`), a parts list's
numbers, names and quantities (`1 Pin x1; 2 Plate x2`, `no components`), a
balloon's number. Groups: `hole-table` (its title, cells, tags at their
holes and its origin's cross), `parts-list`, `bend-table`, `balloon`, each
`A<id>`; every export writes them. File › Export Drawing keeps its own
sheet-wide hole table (`annotations`' `hole_table`: every orthographic
view's holes, tagged per view), which is not one of these.

### Drawing annotations' commands and queries > `add_drawing_annotation`

| Command | Fields | Result |
|---|---|---|
| `add_drawing_annotation` | `drawing`, `view` (or `sheet` (0) for what goes on the sheet: a `text` note, a `finish` symbol, a `line`, `arc` or `rectangle`, a `parameter_table`), `type` ([the types](#annotations-on-drawing-views)), `picks` (picks or sheet points), `picked_at`, `along`, `reference` (a linear dimension's edge for `parallel_to_edge` and `perpendicular_to_edge`: a pick or a sheet point on it), `at` (a sheet point: a dimension's line and text there, a leader's text, a symbol, a table's upper left corner), `on_grid`, `series` (`baseline`, `chain`), `format`, `tolerance`, `text`, `height`, `letter`, `frame`, `finish`, `weld`, `edge_break`, `terminator`, `reverse_a`, `reverse_b`, `arrows`, `table`, `parameter_table`, `balloons`, `points`, `refs`, `pen`, `width`, `pattern`, `angle`, `spacing`, `color` | `annotation` (its id), `annotations` (all of a series, a rectangle's four lines), `balloons` (a parts list's); undo step `Add dimension 3 to Drawing1`, `Add note 4 to Drawing1`, `Add 2 dimensions to Drawing1` |

### Drawing annotations' commands and queries > `edit_drawing_annotation`

- **`view` with `picks`**: the picks are on that view of the annotation's
  sheet; another view than its own moves the annotation from its view's
  `annotations` to that view's, in the same step: its id, letter (no new
  claim) and settings kept; a note's text and a balloon's circle stay where
  they stand on the sheet (found on its old view), the others' places
  follow their picks by their offsets as on its own view; its direction's
  turn and its old click (`at`, view mm of the old view) are dropped. A
  balloon's number is then that of its new pick, through the sheet's Bill
  of Materials (its own view's first). Refused for a view the sheet does
  not have (`an annotation is re-attached to a view of its own sheet: the
  sheet has no such view`) and for a table.

### Drawing annotations' commands and queries > `delete_drawing_annotation`

| Command | Fields | Result |
|---|---|---|
| `delete_drawing_annotation` | `drawing`, `annotation` or `annotations` | `deleted`; undo step `Delete annotation 3 of Drawing1` |

### Drawing annotations' commands and queries > `drawing`

The `drawing` query gives the drawing's `sheets`, each with `name`,
`size`, `orientation`, `projection`, `width`, `height`, `title_block`,
`units`, `annotations`, `template` and `views` (each view's fields as the
view commands describe them: [Drawings in the
design](drawing-views.md#drawings-in-the-design) and the sections after
it). The sheet asked for is drawn: each view's `box` on the sheet (null
when it shows nothing), its `warnings`, or `error` (why it is not drawn:
`the body F9.b0 is gone` when nothing of its subject is left, `the
occurrence O3 is gone`, `its parent, view 2, is not drawn`, a kernel
failure) with `broken` and a 30 mm `box` about its place, so that it can
be picked and deleted; the sheet's `scale` (the first base view's) and
`warnings`; `title_fields`, `frame`, `title_box`, `title_block_layout` and
`revision_table_layout` ([`edit_drawing_title_block`](#edit_drawing_title_block)).
The drawing's settings: `decimals`, `text_height`, `standard`,
`decimal_separator`, `paper_units`, `label_height`, `center_pattern`,
`center_reach`, `letter_gap`, `sections_along_line`, `drag_box`, `grid`,
`snap_grid` ([Drawing settings](drawing-views.md#drawing-settings)),
and `extension_gap`, `line_widths`, `thin_width`, `thick_width`,
`extra_thick_width`, `widths`, `length_display`, `fraction_precision`,
`dimension_color` ([Drawing settings that annotations
follow](#drawing-settings-that-annotations-follow)); `revisions` and
`next_revision`; `datum_letters` (the letters of the model's and every
drawing's datum labels, what a frame can refer to).

**Annotations.** The sheet asked for has `annotations`: each view
annotation in its file form with `view`, `broken`, `shown`, `hidden`,
`label` (its words on one line: `40 ±0.1`, `Ø10 H7`, a note's lines
joined by ` / `, a datum's letter, a frame's cells joined by ` | `, a
symbol's or a table's words), `value` (a dimension's, mm or radians),
`measured` (a dimension's value as the sheet writes it without its own
texts; a hole callout's lines), `lines` (a hole callout's), `warning` (a
fit code out of range, a datum referred to that no label has, a parameter
a text names that the design lacks), `box` (on the sheet), or `error`;
then the sheet's text notes and symbols (`"type": "text"`, `text`, `at`,
`box`; `"type": "finish"`) and the lines, arcs, texts and hatches drawn
([Lines, arcs, texts, rectangles and
hatches](#lines-arcs-texts-rectangles-and-hatches)). A table's entry:
[Tables on drawing views](#tables-on-drawing-views). Views list their
annotations' ids and `sketch`. `model_items` lists the model's
annotations a view brings in ([The model's items in drawing
views](drawing-views.md#the-models-items-in-drawing-views)).
With its geometry the query lists the palette `annotation_colors`
([Colours, letters and hidden
annotations](#colours-letters-and-hidden-annotations)).

### Sheets and title blocks > `edit_drawing_sheet`

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_sheet` | `drawing`, `sheet` (0), and the fields to change: `name`, `size`, `orientation`, `scale` ([The sheet's own scale](drawing-views.md#the-sheets-own-scale)), `projection`, `title_block` (`title`, `number`, `author`, `date`, `properties`), `units`, `annotations`, `template` | `drawing`, `sheet`; undo step `Edit Sheet1 of Drawing1` |

The fields are the sheet's as `add_drawing` and `add_drawing_sheet` take
them ([Drawings in the design](drawing-views.md#drawings-in-the-design)):
`size` (`A4` … `A0`, `ANSI_A` … `ANSI_E`, or `{"width", "height"}` in mm,
each side 10 to 10 000 mm: [Drawing templates of one's
own](drawing-views.md#drawing-templates-and-revisions)),
`orientation` (`landscape`, `portrait`), `projection` (`third_angle`,
`first_angle`: a change turns the sheet's views, which are worked out
inside the command), `units` (a length unit symbol; `""` the design's),
`annotations` (`{"dimensions", "hole_table", "sketch_dimensions"}`, File ›
Export Drawing's automatic annotations), `template` (a built-in one's id,
`iso`, `ansi`, `blank`, a template's data as `drawing_templates` or
Import Template… gives it, or `""`/null for the simple title block:
[Drawing templates and
revisions](drawing-views.md#drawing-templates-and-revisions)). The
`title_block`'s `title`, `number` (the drawing number), `author` (`DRAWN
BY`) and `date`; `""` clears a field. Its `properties` are the values of
the template's own properties: an object of names and values, each name
given set, an empty value clearing it, the names not given kept; a name
refused by the template's check (below) is refused. `add_drawing_sheet`
takes the same, a new sheet starting with the last sheet's values.

## Notes on sketch geometry

```json
{"cmd": "add_annotation", "a": {"sketch": "F1", "curve": "c3"},
 "at": [20, 31, 0], "text": "Bar length less both clearances"}
→ {"name": "Note1", "kind": "note"}
{"query": "annotations"}
→ [{"name": "Note1", "kind": "note",
    "a": {"sketch": "F1", "curve": "c3", "along": 0.75},
    "features": ["F1"], "drawing": {"arrows": [{"tip": [20, 30, 0], …}], …}, …}]
```

- **Where the sketch solves it.** The arrow is worked out every time from
  the sketch as its last evaluation solved it (`Document::sketch_entity_curve`,
  `SpatialSketchOutput::entity_curve`), placed by its occurrence: it
  stays on the curve as the sketch's dimensions, their parameters and its
  drags change it. The `annotations` query's cache key holds the solved
  curve, so the note is laid out again when it changes.

## Inspection balloons and tables

| Command | Fields | Result |
|---|---|---|
| `add_inspection_balloons` | `drawing`, `annotations` (ids, on any of the drawing's sheets) | `drawing`, `balloons` (each `annotation`, `item`, `of`, `sheet`): a balloon beside each annotation on its own sheet, numbered on in the order given. One that has a balloon keeps it; refused when all of them have. One undo step |
| `renumber_inspection_balloons` | `drawing` | `drawing`, `renumbered` (how many numbers changed), `removed` (the balloons and fiducials taken away): the balloons whose annotation was deleted go with their fiducials, the others are numbered from 1 without gaps in their order. One undo step; none when nothing changes |
| `add_fiducial` | `drawing`, `sheet` (0), `item` (an inspection item's number), `at`, `view` (optional: the view it moves with) | `drawing`, `annotation` |
| `add_inspection_table` | `drawing`, `sheet` (0), `at` (its upper left corner), `table` (settings, as [every table's](#tables-on-drawing-views)), `own_columns`, `sign_off` (true) | `drawing`, `annotation`; it starts with the format its sheet's template keeps for inspection tables |

### Import and export > Imports over MCP

`name`, `unit_mm`, `wrap` and `annotations` are `import_file`'s, passed on as
they are.
The formats are `import_file`'s ([Files](#files)); the imports of
designs with their history are not among them. The answer holds
`import_file`'s result. Live, the import is one undo step labelled
(agent).

### Import and export > STEP assemblies as components

The query `{"query": "file_structure", "path": "machine.step"}` answers
`{"assembly": true}` for a STEP file with two assembly usages or more
(it reads the file as text, without the kernel), so that an application
can offer the choice first; other files: `false`. It also answers
`annotations`, whether a STEP file has annotations as data
([Annotations in STEP AP242
files](#annotations-in-step-ap242-files)), `wrap`,
whether `import_file` would wrap the file in a component of its own
([Imports into a component of their
own](#imports-into-a-component-of-their-own)), and `content`, whether the
design has content (a feature, a sketch too, or a component; a new
design's empty Component1 is none), for any file: the app asks **Where
to Import** for a design file of another format (`.ipt`, `.iam`, `.f3d`,
`.FCStd`) only then, or when several files come in at once ([Design files
of other formats as
components](#design-files-of-other-formats-as-components)). A STEP file
that cannot be read is an error; a file of another format is not read.

### Annotations in STEP AP242 files > Writing them

`export` with `"schema": "ap242"` writes the annotations the design shows
unless `"annotations": false`; `"hidden_annotations": true` adds those it
hides. Without annotations (none in the design, or `false`) the file is
the one it always was. For another schema or format `"annotations": true`
is refused; an AP214 file of a design that shows annotations says in
`warnings` how many are not in it. `mitcad-cli export … --schema ap242
[--annotations shown|all|none]`; MCP's `model_export` takes `schema`,
`annotations` and `hidden_annotations`; in the application File › Export
has **Include annotations** and **Include hidden annotations**.

### Annotations in STEP AP242 files > Reading them

`import_file` brings the annotations in on the faces and edges of the
imported bodies, in the import's undo step, unless `"annotations":
false`; from MitCad's own files and from other programs'. The query
`file_structure` answers `annotations` true for a STEP file that has some
as data. `mitcad-cli import … [--annotations all|none]`; in the
application the import asks. Design files imported earlier do not change.

- A value that the geometry does not have (compared at the file's
  decimals, else at three) stays as the file gives it, counts in
  `disagree` and is marked as an own text that disagrees is
  ([`annotations`](drawing-annotations.md#annotations-1)); its tolerance is
  written after it. A dimension with two sizes and no value of its own
  keeps the two sizes.

### Visibility and display > View › Show of the whole design

| Command | Fields | Result |
|---|---|---|
| `set_view_show` | the kinds `origins`, `planes`, `axes`, `points`, `curves`, `planar_sketches`, `sketches_3d`, `surface_bodies`, `mesh_bodies`, `joints`, `annotations` and the groups `construction` (planes, axes, points and curves) and `sketches` (planar and 3D) (each optional: true shows that kind, false hides it, left out keeps it; at least one); `occurrence` (optional: an occurrence by its path from the root `O1/O4`, by a path of names, or by its uid or name while it is placed in one place only: the kinds in that occurrence and everything below it; the whole design when left out or empty) | undo step `Hide All Construction` / `Show All Sketches`, with an occurrence `Hide Planes in Arm:1` (several joined by `, `) |

- A hidden kind is left out of the view in every component, linked ones
  included: `origins` the design's origin planes, axes and point and the
  joint origins, `planes` the construction planes, `axes` the construction
  axes and coordinate systems, `points` the construction points, `curves`
  the Intersection Curves and the other curve features drawn with the
  construction geometry, `planar_sketches` and `sketches_3d` the sketches,
  `surface_bodies` and `mesh_bodies` the bodies of those kinds (by the
  kernel's kind, the `bodies` query's `kind`: `sheet` and `mesh`), `joints`
  the frames of joints and as-built joints, `annotations` the design's
  annotations. A hidden surface or mesh body is not `visible` in the
  `instances` query and not `shown`: File › Export's Visible bodies leaves
  it out. No light bulb (`set_feature_visible`, `set_body_visible`,
  `set_occurrence_visible`, `set_origin_visible`) changes: showing the kind
  again shows what the light bulbs show.

- With `occurrence` the kinds are hidden in that occurrence and in every
  occurrence below it, those of linked components too; other occurrences
  of the same components stay as they are. What an occurrence's kinds
  hide adds to what the whole design's hide: showing a kind in an
  occurrence shows nothing the whole design or an occurrence above it
  hides. `annotations` belong to the whole design and are refused with an
  occurrence. An occurrence placed in more than one place (its component
  placed several times) is refused by its uid or name alone: give its path.

### Visibility and display > The eyes of a component's folders

| Command | Fields | Result |
|---|---|---|
| `set_folder_visible` | `component` (an id such as `C1` or a component's name; left out: the root, `C0`), `folder` (`bodies`, `sketches`, `construction`, `origins`, `joints`, or the root's `annotations`), `visible` | undo step `Hide Sketches` / `Show Bodies` / `Hide Construction` / `Hide Annotations` / `Show Origins of Plate` / `Hide Origins of Plate` (the root's without a name) / `Show Joints` / `Hide Joints`; a component that is not there is refused, and `annotations` of another component than the root (`only the root has an Annotations folder`) |

- `annotations`: the root's Annotations folder in the Browser, which holds
  all the design's annotations (the `annotations` query's). Hidden, the
  application draws none of them in the view and none can be picked
  there; each one's own light bulb (`set_measurement_visible`,
  `edit_annotation`'s `visible`) stays as it is and can still be changed,
  and the `annotations` query lists them with their own `visible`. A
  drawing brings in the annotations by their own light bulbs
  (`drawing_model_items`), as a hidden Bodies folder leaves a drawing's
  bodies as they are. Kept in the file as `"display": {"folders": {"C0":
  {"annotations": true}}}`.

- The `document` query's `display` has `"folders": {"C0": {"bodies":
  bool, "sketches": bool, "construction": bool, "annotations": bool,
  "origins": bool, "joints": true}}` (true: shown; `annotations` only in
  the root's; `joints` only while that Joints folder is shown) for each
  component whose folders are not all as by default (left out while
  every component's are).

## Notebook

**The file.** `notebook` holds `pages` (with `links` and `pin`), `folders`,
`places`, `files`, `hidden_pins`, `component_todos`, the `annotations`'
numbers and the next numbers. It is left out while it says no more than the
comments do, so a design from before the Notebook is written as it was. The
comments keep each to-do's text and state too: a version that does not know
pages shows them as comments.
