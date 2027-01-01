{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drawing",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drawing.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drawing.json)

Drawing annotations' commands and queries \> \`drawing\`

## Upstream example (not replay-verified)

```json
{
  "drawing": "D1",
  "geometry": false,
  "query": "drawing",
  "sheet": 0
}
```

## Native reference text

Drawing annotations' commands and queries > `drawing`

| Query | Fields | Result |
|---|---|---|
| `drawing` | `drawing`, `sheet` (0), `geometry` (true), `title`, `cached` (false), `known_shading`, `shade_limit`, `cutting_paths` (false) | the drawing's settings and `sheets`; the sheet asked for drawn: its views' boxes, its annotations, `scale`, `warnings` and, with `geometry`, its `groups` and `pens` |

## Notices

- **Annotations.** A broken annotation is a warning: its entry in the
  `annotations` and `drawing` queries has `level` `warning` and a
  `notices` entry about it, its `error` the reason; one laid out
  with a caveat (`warning`) likewise.

### Design policy > Presets of new and closed designs

A new design's preset (`DesignPreset`, `core/model/src/policy.rs`; the
ids `hybrid`, `assembly`, `part` and `drawing`, the last one
[Drawing Only](#drawing-only-designs)) sets its first layout and policies
(`DocState::new_design_with_preset`, `core/model/src/document/policy.rs`;
the same for `Document::new_design_from_preset`, the bridge's
`new_design_document_from_preset` and a project's `new_design` with
`preset`):

- **Hybrid** (also every new design made without a preset): the root and
  an empty, active `Component1`, both with the general defaults.

- **Assembly**: the root alone, active, with the Assembly policy.

- **Component**: the root alone, active, with the
  Component policy (`Policy::PART`), no component definition and no
  occurrence. The first sketches, features and bodies are the root's own,
  and the root takes no components: `create_component` and other new
  components there are refused with the policy's reason. Its file stores
  the root's policy only (`root_policy`). Like any new design it is
  empty for an import (`has_content` false: a STEP file comes in
  unwrapped). A design of the other Component layout of older designs (a
  Hybrid root and `Component1` with the Component policy, active) opens
  as saved: its active owner, contents and policies do not change.

### Design policy > A project's policy and presets

**A stored name a built-in preset took later**: an own
preset saved before a built-in preset got its name (`Drawing` and
`Drawing Only`, since the built-in `drawing`) is not refused
with the whole list when it is read back as stored: it is kept as
`<name> (own)` (`<name> (own 2)` and on when that is taken), with its
settings, and the rest of the list as it was
(`project_policy::stored_presets_from_json`). The user's own presets as
the application saved them go through the bridge's
`read_own_design_presets`, which answers `{"renamed": [{"from", "to"}]}`
so that the application saves them under the new names and says it once;
a project's marker is read the same way
(`ProjectPolicy::from_stored_json`): its `default` and `allowed` naming
the old name name the new one, and `project_settings`' `problems` says
`in the design policy, the own preset Drawing is now named Drawing (own):
Drawing is the name of a built-in preset` until the policy is saved again
(`set_project_policy` takes it so too). A name given now
(`set_own_design_presets`, `set_project_settings`) is still refused.

## Drawing Only designs

**The preset and the policy.** The preset's id is `drawing` (label
*Drawing Only*), beside `hybrid`, `assembly` and `part`, wherever a
preset is named: `DesignPreset::DrawingOnly`, a new design
(`new_design_document_from_preset`, `new_design_document_with`, a
project's `new_design`), `set_policy` and the `policy` query's `preset`,
the `presets` the `policy` query lists, a project's design policy
(`default`, `allowed`) and `project_policy::BUILT_IN`. A new design of it
is the root alone, active, with `Policy::DRAWING_ONLY`: the nine settings
false and `drawing_only` true. `drawing_only` is a field of the policy
outside the nine settings, as `movement` is: the file and an own preset
write it only while it is true; the `policy` query, the `policies` query
and the `components` query give it always (`policy.drawing_only`), and
`set_policy`'s `policy` takes it (`{"drawing_only": true}`). An owner with
it allows no `sketches`, `features` or `components` whatever those say
(`Policy::allows`): every sketch and feature placed in it is a violation,
construction planes, axes and points and assembly features too (under
`features`), and every component placed in it (under `components`). What
a linked Drawing Only design brings with its link (its base feature, its
sketches and construction geometry read with it) belongs to the link. The
refusal says it in words: "… holds drawings only (its policy): it takes
no sketches, features, construction geometry or components. Add model
geometry in the design the drawings are for, or change …'s policy."

**Views of the assembly.** The design's sheets show views of the
drawings of the designs that use it, as linked drawing views
([Linked drawing views](drawing-views.md#linked-drawing-views)) marked
`containing`: `linked_drawing_views` with `file` (this design's own file)
lists, after the linked designs, each design of its project (outside a
project, of its folder and the folders below it) that has a linked
component followed to that file, each once, by its path relative to this
design's folder (`source`), with `design` (its file's name), `file`,
`components` (its components that link this design), `containing: true`
and its `drawings`. Two assemblies that use the design are two sources
with their own paths. `add_linked_drawing_view` takes `containing: true`
with such a `source`: the view is kept with `containing` and no
`component`, found by its path alone within the project
(`Document::using_design_file`), read only and drawn from the file as it
is now, without a link back to it; a file that is gone keeps the view's
place with `error` ("… is not there") until it is back. The design is
worked out for the view without drawing its own linked views, so a
schematic and its assembly showing each other's views do not draw each
other again. The `drawing` query lists the view with `containing: true`.

### Parameters and properties in drawings > Parameters in drawings' texts

- **The value**, whenever the sheet is drawn (the `drawing` query, PDF,
  SVG, DXF and DWG exports, Print): a number in its unit as Edit
  Parameters shows it (`120 mm`, an angle's degrees as `15°`, a unitless
  number alone), a text parameter's text (`ACME`); an area or volume
  parameter with the design's decimals of physical quantities, in a title
  block field, a note and a text alike, and a number grouped
  by three while the design's Thousands separator is on, as a property's
  reference fills it in ([Property value formats](#property-value-formats)). Nothing
  is stored but the reference, so each drawing shows the parameters its
  own texts name, and a change of a parameter changes every sheet that
  shows it.

- **Kept as written.** The design file, `save_drawing_template` and a
  template's file keep the references; the `drawing` query's entry of a
  note or a text has its `text` as written (what its editor edits) and its
  `label` with the values.

### Parameters and properties in drawings > Properties in drawings' notes and texts

A drawing's text note on the sheet, its text in a view and its leader
note fill in, besides their parameter references, the property names a
title block field takes, whenever the sheet is drawn (the `drawing`
query, PDF, SVG, DXF and DWG exports, Print):

- **The names.** Any other name in braces, `{Key}` or `{Set/Key}`, is a
  property of the text's component as a title block field reads it
  (`Document::component_property_for_title`): the computed values
  (`{Mass}`, `{Volume}`, `{Area}`, `{Length}`, `{Thickness}`, `{Kind}`; a
  component's `{Mass}`, `{Volume}` and `{Area}` the totals with its
  sub-components), stored and library properties, a value that refers to
  others filled in ([Values that refer to other
  values](#values-that-refer-to-other-values)). A mass, area or volume
  with the design's decimals of physical quantities and the drawing's
  decimal separator: the same text a title block field `{Mass}` of the
  same component shows. Each name is worked out once per text.

- **The sheet's values.** The other names a title block field takes are
  filled in too, with the same text as the sheet's title block field
  shows (`DrawingTemplatesLocal::title_lookup`, which the fields read as
  well): the template's own properties (`{Checked By}`: the sheet's value
  from Sheet…, else the template's default) and any value the sheet
  keeps, and the names the block fills in by itself (`{title}`, `{name}`,
  `{drawing}`, `{number}`, `{part_number}`, `{part_name}`, `{sheet_part_number}`,
  `{description}`, `{author}`,
  `{date}`, `{scale}`, `{sheet}`, `{sheet_number}`, `{sheets}`, `{size}`,
  `{units}`, `{projection}`, `{revision}`, `{release}`, `{material}`,
  `{mass}`; the table of [Drawing templates and
  revisions](drawing-views.md#drawing-templates-and-revisions)). For a
  text about the drawing's component (on the sheet, or in a view of the
  whole design) the order is the field's: a fixed name, else the sheet's
  value, else the template's default, else the component's property. A
  text about another component (a view of one occurrence) takes that
  component's property first, then the field's order with that component
  in place of the drawing's; its `{material}` and `{mass}` do not fall
  back to the bodies the whole sheet shows, and the drawing's component's
  properties are not its.

- **Empty values.** A name whose value is empty (a property stored with
  an empty value, a template property without a default nor a value, a
  sheet's `{number}` without one) shows empty, as the field does; the
  first value that is not empty along the field's order wins.

- **Whose.** A text note on the sheet: the drawing's component (the root
  for a drawing of the design), as the title block's fields. A text in a
  view and a leader note on it: what the view shows. A view of the whole
  design or component (`Subject::Design`): the drawing's component; of
  one occurrence: that occurrence's component; of chosen bodies or a Flat
  Pattern: the component of the deepest occurrence holding every body
  the view draws (one body's own component; bodies of several components
  side by side: the drawing's component). A view of chosen bodies that
  cannot be drawn fills in no component's names, only the sheet's.

- **Kept as written.** A name that names nothing, or a computed value
  with nothing to show (a `Mass` while a body has no material), stays as
  written, braces and all, without a warning: braces that are no
  reference are a note's own words. Empty braces (`{}`), `{param:}` and a
  brace not closed stay as they are. The entry's `text` keeps the text as
  written, its `label` and the drawn text have the values; nothing is
  stored.

- **The parameters.** `{param:Name}` references, their values, the
  missing parameters' warnings and their renaming are those of
  [Parameters in drawings' texts](#parameters-in-drawings-texts); the
  title block's own fields (`{title}`, `{mass}`: a stored `Mass`, else the
  bodies the views show) keep their meaning.

#### Feature definitions > Threads on drawings > A thread's lines as a dimension's pick

Code: `core/model-api/src/drawing_annotations/thread_picks.rs` (`resolve`,
`nearest`, `threaded`, `designation`), `Drawn::Thread` and its checks in
`core/model/src/drawing/annotate_def.rs`, `value_text_as` in
`core/model-api/src/annotations.rs`, `ThreadInput::pen_source` in
`core/model-drawing/src/convention.rs`, `pickWords` in
`app/drawings/DrawingWorkspace.cpp`. Tests:
`core/model-tests/drawing-views/src/thread_dimension_tests.rs` (mock
kernel: Auto on a shaft's M10x1.5 root line from the side and on its root
circle end on, on a bore's M40x3 root line, the face itself, the Diameter
type, a new size and the thread removed, the custom thread and its
`M40`), the convention test
`a_threads_crests_take_the_edges_and_the_bodys_pen_and_its_roots_stay_thin`,
`a_taper_threads_dimension_measures_its_major_diameter_at_the_gauge_plane`
(mock kernel, an R 1/8), and `cli.drawing_thread_dimension` (real kernel:
an M40x3 in a bore at its minor diameter, 25 long from the bore's opening
and ending inside it, in a section through the axis whose part a line
style draws extra wide, and end on: the section's roots, Auto on a root
and end on, the end line's pen in the `drawing` query (which the sheet and
File › Print draw), in the PDF (its line width) and in the DXF (its
layer); the same thread in a bore of 36, not drawn, with the warning).

#### Feature definitions > Threads on drawings > A thread whose face does not fit it

A cosmetic thread whose face does not fit it (an M40x3 in a bore of 36:
its minor diameter 36.752, 0.376 mm off the bore's lines, more than the
tolerance) is not drawn, and the view says why (`drawing` query: the
view's `warnings`, and the sheet's `warnings` as `view 1: …`): `thread
M40x3 not drawn: the hole's Ø36 does not match the thread's minor
diameter Ø36.75`, an external thread's `the shaft's Ø9.5 does not match
the thread's major diameter Ø10`, the diameters in the sheet's units as
its dimensions write them (three decimals in mm where two would read the
same). Only for a cosmetic thread that the view draws nothing of, and
only on evidence that its face does not fit it
(`convention::with_threads_noted`, a `ThreadMiss`): seen from the side
(or at a slant), lines of its body straight along its axis, of one
diameter off its crest and its root by more than the tolerance, from one
thread's depth beyond its crest on the material's side to its root,
running over at least half its length; seen end on, circles of its body
about its axis there going half the way round or more. No warning for a
thread the view does not draw for another reason: hidden in a view
without hidden edges (no lines), behind a section's plane, a
cross-section (no thread conventions), a Flat Pattern, another body's
lines, a taper pipe thread, a modelled thread; a detail whose circle or a
break that leaves none of those lines gives none either. A bore that fits
(a custom 40x3.7 thread, whose minor diameter is about 35.995, or an
M40x3 on a bore of 36.752) draws the thread and warns of nothing. The
application shows the view's warnings in the view's panel and the
sheet's in the message band, as for the other view warnings.

### Commands > add_flat_pack

Turns a box solid into the six plates of a laser-cut box: the
[flat_pack](#flat_pack) feature and a cut sheet with its plates nested
(`add_cut_sheet` with `nest`), one undo step "Flat Pack". `body` and
`thickness` are needed; `inside`, `finger_width` and `clearance` are the
feature's; `width`, `height` and `kerf` (0 to 10 mm) are the cut sheet's, as
[`add_cut_sheet`](manufacturing.md#cut-sheets) takes them (the plates have no
Sheet Rules, so without `kerf` the cut sheet says that it needs one).
The answer has the feature's `uid`, its `bodies`, the cut sheet's `drawing`
and its `warnings`. A refused Flat Pack leaves nothing. In the application,
Flat Pack is offered for laser sheet only ([sheet_process](#sheet_process)).

### Commands > nest_cut_sheet

Nests every part of the cut sheet `drawing` with [Nest
Parts](manufacturing.md#a-nests-layout)' engine (`add_cut_sheet` with
`"nest": true` does the same): the parts largest first, by their true
outlines, each on the first sheet where it fits at its lowest, then leftmost
place, also inside the holes of others.

| Field | |
|---|---|
| `drawing` | the cut sheet |
| `gap` | the room between the parts, mm or an expression, not negative; left out as it was nested last, 5 mm the first time |
| `edge` | the room from the sheet's edges; left out the same as a `gap` given, else as it was nested last |
| `sheets` | the most sheets there are, at least 1; left out: as many as needed. An offcut is not counted |

The answer: `drawing`, `sheets` (this one first, then the further ones, each
`{"drawing", "name", "parts", "used"}`: how many parts it has and how much of
it they cover, 0 to 1) and all their `warnings`. One undo step, "Nest the
components of CutSheet1". What the layout was nested with is kept, and `cut_sheet`
says when it is [out of date](manufacturing.md#a-cut-sheets-lengths). A layout
saved in a design stays as it is until it is nested again.

### Insert Sheet Parts > sheet_swept_flange

**The Flat Pattern** keeps the area of the formed neutral surface where the
path turns, and the profile's developed length beside straight edges. The
latter is exact. A flange that turns cannot be laid flat without stretching,
so `flat_pattern` (and a drawing's flat view in `drawing`) then has

## Saw plans: plan_saw_cuts, saw_plan and search_saw_savings

`plan_saw_cuts` without `drawing` makes a plan, of every visible sheet part
when `parts` is left out; with it, the fields given are changed and the plan
is computed again, with `drawing` alone from the design as it is now.

### Exploded views > Exploded views in drawings and export

- **Drawings.** A base view of a drawing (`add_drawing_view`,
  `edit_drawing_view`: `explode`, a view's name; `""` assembled again)
  shows its subject at the explode's places, every step done: each body
  moved by its occurrence's offset, and the trail lines as thin phantom
  lines (ISO 128 type 05, narrow) cut by a detail's circle and breaks as
  the edges are. Its projected, section and detail views show their base
  view's explode (giving one of them `explode` is refused). The explode
  view must be of the drawing's component. Balloons and the parts list
  work on it as on an assembled view. The `drawing` query gives each
  view's `explode` (its base view's). An explode view that is gone draws
  the view assembled, with a warning.

## Update Link's preview and Re-attach

**Update Link's preview.** `update_link` with `"hold_if_breaking": true`
does not make an update that would leave items broken: the answer says
`"held": true` with them in `broken`, found as the update itself finds
them; the design and its undo history stay as they were. Either way the
answer lists `broken`: each `{"kind", "name"}`, `kind` one of `joint`,
`as_built_joint`, `constraint`, `motion_link`, `feature` (with `feature`,
its uid), `annotation` (the model's) or `drawing_annotation` (with
`drawing`, `sheet`, `annotation` (its number) and `type`). An item whose
geometry may be on another body of the linked design now has `"reason":
"owner_changed"` ([Picks on a linked body whose id
changed](#picks-on-a-linked-body-whose-id-changed)); without it the geometry
is gone. An update asked to hold that breaks nothing is made.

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

On a cut sheet ([Cut sheets](manufacturing.md#cut-sheets)) the generic
commands work on its parts as on views: `edit_drawing_view` with `place`,
`move` or `rotation` (any other field is refused), `delete_drawing_view`,
`edit_drawing` (its name) and `delete_drawing`; `add_drawing_view` is
refused. `export_drawing` with the cut sheet as `drawing` writes it as
`export_cut_sheet` does, without labels.

| Query | Fields | Result |
|---|---|---|
| `drawings` | none | the design's drawings and cut sheets, each `drawing`, `name`, `kind` (`drawing` or `cut_sheet`), `component`, `component_name`, `exported`, `sheets`. A drawing's sheet: `name`, `size`, `views` (how many, its linked drawing views too), `frame` and `title_block` (whether its template draws them), `contents` (its views, each `view`, `type`, `parent`, `letter`, `label`, `hidden` and `annotations` (`annotation`, `type`, `hidden`), a base view of a Display State also `display_state` (its name) and `display_state_gone` (true when the design no longer has it), a model space view (a base view of the drawing's 2D model space) `"model_space": true` and `model_space_number` (the application names it Model Space View with that number, not Base View: [Model space view numbers](#model-space-view-numbers)), its linked drawing views with `"type": "linked"`; a view out of date is marked, [Out-of-date views](#out-of-date-views)), `items` (its own items on no view, each `annotation` and `type`: *The sheets' contents* below) and `out_of_date_views`; a cut sheet's one sheet: `name`, `size` (`600 x 300 mm`) and `views` (its parts) |

### Drawings in the design > A sheet's setup

`add_drawing`, `add_drawing_sheet` and `edit_drawing_sheet`
([its entry](drawing-annotations.md)) take a sheet's setup:

- `title_block`: `title` (the component's name, or the design's: the
  `drawing` query's `title`, else the root's name unless it is `Root`),
  `number` (the drawing number; without one the simple block names the
  bodies drawn), `author` (`DRAWN BY`; without one `MADE WITH Mitcad`),
  `date` (today's when drawn) and `properties` (the sheet's values of its
  template's own properties, *Title block fields* in [drawing-annotations.md](drawing-annotations.md));
  a field left out stays, `""` clears it;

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

### Drawings in the design > A drawing in the design file

Classes: the commands and the `drawings` and `drawing` queries are the
model's (`classes.rs`). `export_drawing` with `drawing` writes a kept
drawing, and so does `mitcad-cli export-drawing` with `--drawing`
([Exporting drawings](#exporting-drawings)).

## Drawing settings

`edit_drawing` sets the drawing's settings (Drawing settings in the
application; `add_drawing` takes `decimals`, `text_height`, `standard` and
`dimension_color`). They are kept in the drawing's `defaults` in the file, each
left out while unset, so that a drawing without them draws as their
defaults say; the `drawing` query gives each under its name (null while
unset, where a default is named). Every change is one undo step
(`Edit Drawing1`).

| Setting | Values | What |
|---|---|---|
| `decimals` | 0 to 6; `null` none | the decimals of every dimension without its own `format.decimals` (that one wins; clearing it takes the drawing's again), and of the retrieved sketch dimensions; without either, as many as a value needs, up to three |
| `text_height` | paper mm, more than 0 and at most 100; `null` none | the letters' height of every annotation without its own `height` (dimensions, leaders, datum labels, frames, finish symbols, balloons, tables, whose cells and rows grow with them; text notes and texts); without either 3.5 mm |
| `standard` | `iso` (the default), `asme` | the dimensioning standard ([below](#the-dimensioning-standard)) |
| `center_pattern` | `continuous`, `dashed`, `chain`, `phantom`; `null` | the pattern of the centre marks and centrelines added by hand whose own is Auto; `null`: long dash dotted ([Centre marks' and centrelines' ends](#centre-marks-and-centrelines-ends-and-pattern)) |
| `center_reach` | paper mm, -100 to 100; `null`: 0 | added to every end of those centre marks and centrelines |
| `letter_gap` | paper mm, 0 to 100; `null`: 1.5 | how far a section's letters stand behind their arrows ([Labels and letters of views](#labels-and-letters-of-views)) |
| `sections_along_line` | bool | new section views are made with `bounded` true when `add_drawing_view` leaves `bounded` out ([Section views](#section-views)) |
| `drag_box` | bool | Show Dimension Drag Box, read by the application: a dimension dragged shows its whole box as well as itself |
| `extension_gap` | paper mm, 0 to 10; `null`: 1 | Extension Line Gap (*Extension Line Gap* in [drawing-annotations.md](drawing-annotations.md)); outside the range refused (`an extension line's gap is 0 to 10 mm`) |
| `decimal_separator` | `point` (the default), `comma` | Decimal Separator ([below](#the-decimal-separator)) |
| `grid`, `snap_grid` | paper mm, 0.1 to 100 (`null`: 5); bool | the sheet's grid and Snap to Grid ([Snap to Grid](#snap-to-grid)) |
| `label_height` | paper mm, 1.8 to 20; `null`: 5 | View Label Height ([Labels and letters of views](#labels-and-letters-of-views)) |
| `paper_units` | a length unit; `null` or `""` none | Paper Units ([below](#paper-units)) |
| `line_widths` | `iso_128` (0.18, 0.35, 0.7 mm; the default), `asme_y14_2` (ASME Y14.2's thin 0.3 and thick 0.6 mm; the standard has no extra-thick width, so MitCad's own 1.2 mm, twice the thick line), `custom` with `thin_width`, `thick_width`, `extra_thick_width` (paper mm, 0.05 to 2, refused in words outside; `null` ISO 128's; kept while another set is chosen) | Line Widths: the widths of every narrow, wide and extra wide line of the drawing; hatching (0.13) and the frame (0.5) keep theirs, and `standard` does not change them. The `drawing` query answers `line_widths`, the three Custom widths and `widths` (the three it draws with). What follows them: *Line Widths* in [drawing-annotations.md](drawing-annotations.md) |
| `length_display`, `fraction_precision` | `decimal` (the default), `fractional_inches`, `feet_inches`; 2, 4, 8, 16, 32 or 64 (`null` and left out: 64; another refused: `a fraction precision is 1/2, 1/4, 1/8, 1/16, 1/32 or 1/64 inch`) | Length Display and Fraction Precision: how every sheet whose units are `in` or `ft` writes lengths (`drawing::Units::for_drawing`; a metric sheet stays decimal); the `drawing` query answers both (`fraction_precision` always a number). What follows them: *Fractional inches* in [drawing-annotations.md](drawing-annotations.md) |
| `alternate_units` | `fractional_inches`, `feet_inches`, `mm`, `cm`, `m`, `in`, `ft`; `null`: off (the default) | Alternate Units: the length of every dimension (linear, aligned, ordinate, radius, diameter, those retrieved from sketches too) written a second time in this unit, `25.4 mm / 1 in`, a fraction at the drawing's Fraction Precision; a dimension's own `format.alternate_units` wins, `off` for none. Not for angles, a Replace Value text, Limits or a thread's designation. How it is written: *A dimension's value* in [drawing-annotations.md](drawing-annotations.md#a-dimensions-value) |
| `dimension_color` | `red`, `yellow`, `green`, `cyan`, `blue`, `magenta`, `gray`; `null` none | New Dimension Color: the `color` a dimension (`linear`, `angle`, `radius`, `diameter`, `ordinate`) added without its own is stored with; dimensions there keep theirs, and every other annotation, a hole callout too, stays Auto. `null`: new dimensions are Auto. *New dimensions' colour* in [drawing-annotations.md](drawing-annotations.md#colours-letters-and-hidden-annotations) |

### Drawing settings > The dimensioning standard

A drawing's dimensions are written to ISO 129-1 (`iso`, the default) or
ASME Y14.5 (`asme`); the model's 3D annotations keep ISO 129-1.
`add_drawing` takes `standard`; left out, the template's (the built-in
ANSI template's is `asme`, ISO's `iso`; [Drawing templates and revisions](#drawing-templates-and-revisions)),
else `iso`. `edit_drawing` takes `standard`: every dimension of the
drawing follows. The `drawing` query gives `standard`; the file the
drawing's `defaults.standard`, left out for `iso`, so a file without it
opens as ISO. A template's optional `standard` is what a drawing made
with it starts with, as its `projection`; `save_drawing_template` keeps
the drawing's.

### Drawing settings > The decimal separator

`decimal_separator` (Drawing settings › Decimal Separator): the numbers
the drawing writes, with a decimal point (`12.5`, `point`) or a decimal
comma (`12,5`, `comma`). It is kept as `DrawingDefaults::decimal_separator`,
saved as `"decimal_separator": "comma"` and left out at `point`, so a
drawing without it reads with a point. Another value is refused. The
`drawing` query answers it as `decimal_separator` (`point` when the
drawing has none).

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

- the scale in a view's default label (a detail's, or a view's that is not
  at the sheet's; also in the views' `label` of the `drawing` query, and a
  detail's in that of the `drawings` query), a Flat Pattern's bend notes;

- an edge break symbol's limits (`±0,05`, `+0,3` over `-0,1`) and a weld
  symbol's sizes, lengths and gaps (`a4,5`, `s8,5`, `2×12,5 (37,5)`, by
  AWS A2.4 `10 (8,5)`); a weld's tail text stays as typed;

- the values filled into notes, texts in views and on the sheet, and
  title block fields: `{param:Name}` numbers, a mass worked out or stored
  as a number, `{scale}`, a property whose value is a number.

### Drawing settings > Paper units

`paper_units`: the length unit (`mm`, `cm`, `m`, `um`, `in`, `ft`, `mil`
or another symbol of the length table, as a sheet's `units`) the
application shows and takes its Drawing settings' paper lengths in
(`text_height`, `center_reach`, `letter_gap`, `label_height`,
`extension_gap`, `grid`), on every sheet of the drawing. `null` or `""`
takes it away: the application then follows the shown sheet's `units`,
the design's length unit when that has none. An unknown unit is refused
(`unknown length unit “furlong”`). It is kept as
`DrawingDefaults::paper_units` and answered by the `drawing` query as
`paper_units` (null while unset).

### Drawing settings > Labels and letters of views

**View Label Height.** `label_height`: the letters' height of every
view's label (a section's `SECTION A-A`, a detail's `DETAIL B (2:1)`, any
other view's) and of the letters its section lines and detail circles
write, paper mm, 1.8 to 20; `null` takes the default, 5 mm. A value out
of range is refused: `a view label's letters are 1.8 to 20 mm high`. The
`drawing` query gives `label_height` (`null` while unset).

- The `drawing` query's `label_box` and `letter_boxes`, which a drag
  moves, are as high as the letters; prints and every export (PDF, SVG,
  DXF, DWG) draw the sheet's groups, so they show the same heights.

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
and `Reset a letter of view <id> of <drawing>`. A detail's one letter and
an auxiliary view's are `end` 0 ([Snap to Grid](#snap-to-grid),
[Auxiliary views](#auxiliary-views)); any other view is refused (`only a
section, a detail or an auxiliary view has a letter to move`), and `end` 1
on a detail or an auxiliary view (`a detail has one letter, the first`). A
file is refused whose view keeps letter offsets and is not a section, a
detail or an auxiliary view (`only a section view has letters on a cutting
line`), or whose detail or auxiliary view has a second offset (`a detail
has one letter`, `an auxiliary view has one letter`). The `drawing` query
lists each section view's `letter_offsets` and, on the sheet drawn, its
`letter_boxes` (each letter's box on the sheet, the line's start's first)
for a drag. Print and every export draw the same composed sheet
(`compose::section_letters`).

## Sheets

A drawing's sheets are in an order of the user's, numbered from 0. The
order is the one the sheet tabs, the Drawings card's sheet rows, the
`drawing` and `drawings` queries, the title blocks' sheet numbers (`1/3`)
and `export_drawing` of all the sheets (the PDF's pages, the numbered SVG
and DXF files) follow. A sheet is added with `add_drawing_sheet`, changed
with `edit_drawing_sheet` and deleted with `delete_drawing_sheet`
([Drawings in the design](#drawings-in-the-design)); these commands move,
rename and copy whole sheets:

| Command | Fields | Result |
| --- | --- | --- |
| `move_drawing_sheet` | `drawing`, `sheet` (the sheet moved, from 0), `to` (its place after the move, from 0) | `drawing`, `sheet` (its new place); undo step `Move Sheet3 of Drawing1` |
| `renumber_drawing_sheets` | `drawing` | `drawing`, `renamed` (how many names changed); undo step `Renumber Sheets of Drawing1` |
| `duplicate_drawing_sheet` | `drawing`, `sheet` | `drawing`, `sheet` (the copy's place), `name`; undo step `Duplicate Sheet1 of Drawing1` |

```json
{"cmd": "move_drawing_sheet", "drawing": "D1", "sheet": 2, "to": 0}
{"cmd": "renumber_drawing_sheets", "drawing": "D1"}
{"cmd": "duplicate_drawing_sheet", "drawing": "D1", "sheet": 0}
```

### Sheets > Sheet sizes

Wherever a sheet size is given (a sheet's `size` in `add_drawing`,
`add_drawing_sheet`, `edit_drawing_sheet`, a template's `size`,
`export_drawing`'s `sheet`, the design file) it is a name (`A4` … `A0`,
`ANSI_A` … `ANSI_E`) or a size of its own, `{"width": 500, "height": 300}`
in mm, each side 10 to 10 000 mm. A sheet of its own size lies as given:
its `orientation` turns nothing. A template of such a size brings it to a
new drawing as a named one does, and `save_drawing_template` keeps it. The
`drawing` query's sheet `size` is the name, or `custom` with the sheet's
`width` and `height`; the `drawings` query, the title block's `{size}` and
the simple block's SHEET cell name it `500 x 300 mm`. Exports are written
at that size (the PDF's page, the SVG's `width` and `height`, the DWG's
paper). Refused: a side out of range (`a sheet of its own size is 10 to
10000 mm each way`), an object with other fields than `width` and
`height`, an unknown name.

## Drawing templates and revisions

A template file: `{"format": "mitcad-drawing-template", "id", "name",
"size" (the sheet a drawing made with it starts with, a name or a size of
its own, [Sheet sizes](#sheet-sizes)), "projection" (its projection
method, `first_angle` or `third_angle`; ISO first, ANSI third), "standard"
(`iso` or `asme`), "dimension_color" (the New Dimension Color a drawing
made with it starts with, [Drawing settings](#drawing-settings); left out
for none, as in the built-in and the imported templates), "margins":
[left, bottom, right, top], "show_frame", "show_title_block" (both true
when left out, below), "zones" (false when left out, [A sheet's
zones](#a-sheets-zones)), "title_block": {"width", "height", "lines": [[x0,
y0, x1, y1], …] (a line of a Width, Pattern or Pattern Scale of its own
an object, [Title block lines' Width and
Pattern](#title-block-lines-width-and-pattern)), "fields": [{"label", "text", "at": [x, y], "size": [w,
h], "height"}], "images" (below), "projection_symbol": [x, y]},
"revision_table": {"rows": 4}}`, lengths in mm from the block's lower left
corner; the id is the file's name. A template file may be 16 MB. A
field's label is written small in its cell's upper left corner, its text
at the bottom, made smaller down to 2 mm and then cut when it is too
wide. Names in braces in a text are filled in from the design whenever
the sheet is drawn, so the block follows the design:

| Name | Value |
|---|---|
| `title` | the sheet's title (`title_block.title`), else the component's property `Title` (the root's is the design's summary, `Summary/Title`), else the component's or the design's name (the `drawing` query's `title`) |
| `name` | the component's or the design's name |
| `drawing` | the drawing's name |
| `number` | the sheet's drawing number, else the component's part number |
| `part_number`, `description` | the component's properties `Part number`, `Description`; a description without one is `Summary/Comments`, the component's, else the design's |
| `part_name`, `sheet_part_number` | the name and the property `Part number` of the component the sheet's views show ([The component a sheet shows](#the-component-a-sheet-shows)); a property so named goes first |
| `material` | the component's property `Material`, else the materials of the bodies it shows, each once: a body without its own takes the nearest default up its path from the component, then the component's and those above it where it is first placed, then the root's |
| `mass` | the component's property `Mass` (stored or its library's, not the one worked out), else the bodies the component shows, each where it is placed: their volumes (kept by shape version) times their materials' densities, in the design's mass unit |
| `author` | the sheet's (`title_block.author`), else the property `Author`, else the design's summary's `Summary/Author` |
| `date` | the sheet's, else today's |
| `scale` | the sheet's first base view's |
| `sheet`, `sheet_number`, `sheets` | `1/2`, `1`, `2` |
| `size`, `units`, `projection` | `A3` (`ANSI B`; a size of its own `500 x 300 mm`), the length unit, `THIRD ANGLE` |
| `revision` | the latest revision's letter, `-` before the first |
| `param:Name` | the design's parameter `Name` (`120 mm`, `15°`, a text parameter's text), the reference itself when the design has none ([Parameters in drawings' texts](parameters.md)) |
| any other | a property of the drawing's component, `Key` or `Set/Key` (empty without one) |

#### Drawing templates and revisions > The component a sheet shows

| Command | Fields | Result |
|---|---|---|
| `add_drawing_revision` | `drawing`, `description` (needed), `letter` (the one after the latest: A, B, … without I, O, Q, then AA), `date` (`YYYY-MM-DD`; today's), `author`; `revision` is refused | `revision`; undo step `Add revision A to Drawing1` |
| `edit_drawing_revision` | `drawing`, `revision` (its letter), and what changes: `letter`, `description`, `date` (`""`: today's, as for a new one), `author` (`""` clears) | undo step `Edit revision A of Drawing1` |
| `delete_drawing_revision` | `drawing`, `revision` | undo step `Delete revision A of Drawing1` |
| `save_drawing_template` | `drawing`, `sheet` (0), `library` (`user` or `project`), `name`, `id` (from the name: `Company A3` → `company-a3`), `project` (the project's folder) | `path`, `id`, `choice` (`project:company-a3`); writes the sheet's template with its size and projection method and the drawing's `standard` and `dimension_color`, replacing one of the id; no undo step |

The `drawing` query gives each sheet's `template` (`id`, `name`,
`library`, `choice`, `show_frame`, `show_title_block`, `zones`; null for
the simple block), the drawn sheet's `title_fields` (each `label` with its `text` as
drawn; the simple block's TITLE, DRAWING NO. or BODY, DATE and DRAWN BY;
empty without a title block), `frame` (its corners), `title_box` (the
block's corners on the sheet) and `title_block_layout` (the block; the ISO
template's for the simple block), and the drawing's `revisions`
(`letter`, `description`, `date`, `author`) and `next_revision`. A
template's sheet draws `frame`, `title-block` (its images, lines, labels,
values and the projection symbol) and, once the drawing has a revision,
`revision-table` (REV, DESCRIPTION, DATE, BY by default: its `rows`
latest revisions above the block, the latest on top). The views' area is
within the template's frame, above its block and the revision table's
whole room (its `rows` and its header, 5 mm each), kept clear from the
start so that the first revision overlaps no view placed in the area
(the export's hole table keeps clear of it too). A table with `"place":
"frame_top_right"` is drawn in the frame's upper right corner instead
([The revision table's
place](drawing-annotations.md#the-revision-tables-place)). Exports (PDF,
SVG, DXF, DWG) write them as drawn.

### Drawing templates and revisions > Templates without frame or title block

- `show_title_block: false` leaves out the `title-block` group, its
  fields (the `drawing` query's `title_fields` is empty) and the
  `revision-table`; the template's checks skip the block's size and
  whether the block with the revision table's room fits in the frame. The
  template keeps its `title_block` layout (still required; Blank's is an
  empty 180 x 36 mm block), which the title block editor starts from when
  the block is put back. The sheet's own title, drawing number, author
  and date stay in the design (the sheet's `title_block`) and show again
  with a template that has a block.

### Drawing templates and revisions > Images in the title block

A template's `title_block.images`: `[{"at": [x, y], "size": [w, h],
"data": "<base64>"}]`, mm from the block's lower left corner, the file a
PNG, JPEG or SVG image of 4 MB at most (known by its bytes: the PNG and
JPEG signatures, an SVG's root element). The sheet's copy of the template
keeps them, so a drawing carries its logo wherever its design goes. An
image is drawn whole in its box, its proportions kept (a PNG's and a
JPEG's pixels, an SVG's `viewBox`, else its `width` and `height`), in the
box's middle, under the block's lines and texts. The `drawing` query's
`title-block` group has it as `{"image": "<base64>", "format": "png",
"at": [x, y], "size": [w, h]}` (the fitted box on the sheet).

## Copying and pasting drawing items

| Query | Fields | Result |
| --- | --- | --- |
| `copy_drawing_items` | `drawing`, `sheet`, `views` (ids; may name linked views), `annotations` (ids); either may be left out | `drawing`, `sheet`, `items` (`views`, `linked`, `view_items`, `notes`, `sketch`, `anchor`) |

| Command | Fields | Result |
| --- | --- | --- |
| `paste_drawing_items` | `drawing`, `sheet`, `items` (as `copy_drawing_items` gave them), `at` or `offset` (sheet mm; neither: in place), `from` (the drawing copied from, the copy's `drawing`; left out: this drawing), `other_design` (true: copied from another design; default false) | `drawing`, `sheet`, `views` (the new ids, the linked views' among them), `annotations` (the new ids); undo step `Paste 3 items into Drawing1` |

**Into another drawing of the same design** (`from` names a drawing other
than `drawing`, or one that is gone) the model references (bodies,
occurrences, edges, faces, linked components) still hold, but view ids
are the drawing's own: a projected, section or detail view pastes only
with its parent view copied with it, and annotations and lines of a view
(`view_items`) only with their view, else the paste is refused in words
("copy them together to paste it into another drawing") even where the
target has a view of the same id; the copies take the target's fresh view
and annotation ids, section and detail letters and datum letters as
within one drawing.

## The drawing book

A design keeps a **drawing book**: a print set of drawings that already
exist, of the design itself and of the designs it links (its linked
components' files; library parts are not offered), in the book's order,
with a title and an optional cover page. It keeps references, never
copies: each drawing by `source`, the linked design's file as its link
saves it (relative to the design's folder; left out or null for the
design's own drawing), and `drawing`, its id there (`D3`), with `name`,
its name when it was chosen. Cut sheets are not offered. It is saved with
the design (`drawing_book`, when anything of it is set).

`{"query": "drawing_book", "base": "<the design file's folder>"}` (`base`
left out: the folder the design was read from):

| Field | Meaning |
|---|---|
| `title`, `cover` | as kept |
| `drawings` | the book's drawings in its order: `source`, `design` (the file's name; empty for the design itself), `drawing`, `name` (its current name, or as kept when it is gone), `sheets` (its current count; 0 when it is gone), `source_index` (its source in `sources`; null when its design is not linked any more), `problem` when it cannot be printed |
| `problems` | the drawings' problems: `Drawing1 is no longer in b.mitcad`, `Drawing1 of b.mitcad: b.mitcad is no longer linked in this design`, `Drawing1 of a.mitcad: cannot read a.mitcad: …`, `Assembly is no longer in this design` |
| `sources` | what can go into the book: the design itself first (`source` null), then each linked design once, in the order of the components that link it (several components or placements linked to one file are one source): `source` (the first link's path), `design`, `file` (the file it is followed to), `components` (the linked components' names), `drawings` (`drawing`, `name`, `component_name`, `sheets`), `problem` when the file is not followed (outside the project) or cannot be read |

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

## Shop drawings

| Command | Fields | Result |
| --- | --- | --- |
| `add_shop_drawings` | `bodies` (body uids; left out: every BUILD panel's bodies, every body a `wood_joint` joins and every body whose material is a wood or a wood-based panel (a Casework's panels too), in that order, each once), `name` (the drawing's; `add_drawing`'s next free `Drawing<n>`) | `drawing`, `name`, `sheets` `[{sheet, body, name, views, notes}]`; undo step `Shop Drawings <name>` |

## Views

**The view types** (`add_drawing_view`'s `type`, with `drawing`, `sheet`
(0) and the fields of its type):

| `type` | Fields when added | What it shows |
|---|---|---|
| `base` | `direction` (`front` (default, from -Y), `back`, `top` (+Z), `bottom`, `left`, `right` (+X), `iso` (front, right, above), `iso_top_left`, `iso_bottom_right`, `iso_bottom_left`; `{"toward_eye", "x_axis"}`; or `{"toward_eye", "up"}`: the application's camera), `subject`, `frame`, `camera`, `explode`, `at` (where its box's middle goes; the sheet's middle, moved right clear of the other views; a view placed for itself is moved on while it overlaps another, then the other way, never out of the sheet's area for views, and stays where it would go, overlapping, when there is no room), `scale` (`"fit"` or left out: the largest ISO 5455 scale at which it takes two fifths of the sheet at most each way) | the subject from that direction ([Base views](#base-views)) |
| `projected` | `parent`, `side` (`right`, `left`, `above`, `below`, or a corner `above_right`, …; from `at` when left out), `at` (where its box's middle goes; beside its parent, moved away from it clear of the other views, never back past it: with no room that way it stays beside its parent, overlapping), `inherit_breaks` | an orthographic view seen from that side of its parent (third angle) or from the opposite one (first angle); at a corner, the view from that corner (an isometric view of a standard one) ([Projected views](#projected-views)) |
| `auxiliary` | `parent`, `edge`, `at`, `flip`, `letter` | the parent looked at square to a straight edge picked on it, along the parent's plane ([Auxiliary views](#auxiliary-views)) |
| `section` | `parent`, `line` (two sheet points on the parent), `flip` (look the other way), `bounded` (false: the whole plane; true: limited to the line), `depth` (a section view's, model millimetres: only what lies within it behind the cut is shown; everything when left out, [Section Depth](#section-depth)), `section_type` (`view`: what lies in the plane and behind it; `cross_section`: only what lies in the plane), `placement` (`removed`; `revolved`: a cross-section turned onto its line on the parent, its `at` not used), `letter` (the next free: A, B, … without I, O, Q), `hatch` (true), `at` (where its box's middle goes; beside its parent on the side it is seen from in third angle, on the other side in first angle, clear of the other views, moved away from its parent only) | the parent's subject cut by the plane through the line and the parent's direction; what lies on the normal's side (left of the line as drawn, `flip`: right) goes and the view looks at the cut along -normal; the line, its arrows and letters are drawn on the parent ([Section views](#section-views)) |
| `detail` | `parent`, `center` (a sheet point on the parent), `radius` (sheet millimetres on the parent, 10), `letter`, `at` (where its centre goes; right of its parent, clear of the other views, moved away from its parent only) | what the parent shows inside the circle, projected in the detail's own style as its parent looks (a detail of a section cut by the section's plane), at twice the parent's scale unless given; the circle and its letter are drawn on the parent ([Detail views](#detail-views)) |

### Views > Orient In: a base view's frame

The `drawing` query gives each view's effective `frame` (`"component"`
or `"assembly"`; a projected, section or detail view its base view's).

### Views > Auxiliary views

- The `drawing` query lists it with `type` `auxiliary`, `letter`,
  `toward_eye`, `origin`, `label` (`VIEW A` unless its own), and
  `aligned`: `"x"` or `"y"` when its line runs along a sheet axis, else
  the line's direction on the sheet `[dx, dy]` from the parent towards
  the view; null when it is not kept in line. Its viewing arrow on the
  parent: one `letter_boxes` box and `letter_at`, and `cut_line`
  `{"kind": "view_arrow", "corners": [], "ends": [tip], "outward": [way
  out]}`. `letter_move` / `letter_reset` with end 0 move its letter;
  `arrow_move` / `arrow_reset` with end 0 move its arrow along its line of
  sight (end 1 is refused: it has one of each). The sheet draws the arrow
  (thin, its tip `ARROW_REACH` off the edge) and its letter in the group
  class `view-arrow`, and in PDF, SVG, DXF and DWG.

### Views > Linked drawing views

`add_linked_drawing_view` (file IO: reads the linked design's file):

- `drawing`, `sheet` (default 0): this design's drawing and sheet.

Refused when the design is not linked here ("… is not a design linked in
this design: insert it as a linked component first"), on a cut sheet, or
when its drawing or view is not there. One undo step. Result: `drawing`,
`sheet`, `view` (its id among the sheet's views).

The `drawing` query lists it among its sheet's views with `type`
`"linked"`, `component`, `source`, `file` (the file it is followed to),
`source_drawing`, `source_view`, `label`, `place`, `own_scale`,
`hidden`, and on the drawn sheet `scale`, `scale_text` (its architectural
notation when it has one; at its own drawing's scale that view's
notation, if any), `source_name` (its drawing's name), `source_kind`,
`source_model_space` (true when that view is a model space view, with
its `source_model_space_number`),
`source_label`, `source_sheet` (the sheet of its drawing that holds it),
`box` and `group` (`L<id>`: the id of every group it draws on the sheet),
its design's `warnings` about it. One that cannot be drawn (its design is
not linked any more or its file is not there, its drawing or view is
gone, it cannot be worked out) keeps its place with `error`, `broken` and
a box there to pick and delete it; the sheet's `warnings` say why. The
`drawings` query lists it in its sheet's `contents` as `type`
`"linked"`. With `cached` it is drawn from the projection cache only
(kept by the file's text, the drawing, the view and the scale).

### Views > Breaks

- The `drawing` query's views give `can_inherit_breaks`, `inherit_breaks`
  and `inherited_breaks` (the parent's bands it draws, in its
  coordinates); `breaks` is its own.

### Views > Views turned on the sheet

`edit_drawing_view` takes `rotation`: how far the view is turned on the
sheet, degrees counter-clockwise (normalised to -180 to 180), about the
middle of its box, which stays where it is. Refused for a detail, which
turns with its parent (`a detail turns with its parent: turn its
parent`; a design file with a turned detail: `a detail turns with its
parent`). Its x axis turns the other way about its direction to the eye
(`DrawingSheet::axes`); a view from it takes its parent's axes as
turned, so a projected view looks from its side of the turned view, and
a projected view turned on its own is not kept in line with its parent.
An isometric view stays pictorial however it is turned. A model space view
turns by quarter turns only, about its frame's middle, with the 2D
drafting it shows and its frame
([the model space on a sheet](drafting.md#2d-drafting-the-model-space-on-a-sheet)).
The `drawing`
query gives each view's `rotation`; files its `rotation` (left out when
0). The view's group keeps its direction's id (`view-front`).

### Views > Out-of-date views

**Its scope** (`scope` of a view in a design file and in the `drawing`
query): `{"type": "component", "hidden": [...], "excluded": [...],
"excluded_occurrences": [...], "warn": false}` for a view of the whole
component (`hidden`: the placements not shown then, each `{body,
occurrence}`; `excluded`: placements cleared in its Shows;
`excluded_occurrences`: occurrences cleared with all they place, bodies
added to them later included; `warn` left out when on), `{"type":
"chosen"}` for a view of chosen bodies, none for a view of an occurrence
or a Flat Pattern and for a view of a design file without it.

**The `drawing` query**: each view of recorded bodies (a base view, or a
section without a parent) on every sheet adds `scope` (`component`,
`chosen` or null), `warn_out_of_date`, `out_of_date` and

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

**The sheets' contents.** The `drawings` query gives each sheet of a
drawing (not a cut sheet) `frame` and `title_block` (whether its
template draws them: true for the simple title block, the template's
`show_frame` and `show_title_block` otherwise; the title block editor's
Frame and Title block options set them, `edit_drawing_title_block`) and
`contents`: its views in their order (a parent before the views from
it), each `{"view", "type", "parent", "letter", "label", "hidden",
"annotations": [{"annotation", "type", "hidden"}]}`, worked out from the
definition alone (nothing is projected). `views` is the count. `items`
are the sheet's own items, on no view, in the order they
were made, each `{"annotation", "type"}` with the `drawing` query's type:
its text notes (`text`), surface finish symbols (`finish`), custom tables
(`custom_table`) and parameter tables (`parameter_table`); what is drawn on it (`line`, `arc`, `text`,
`hatch`), a circle an `arc` with `"circle": true`, a rectangle one item
`"type": "rectangle"` whose `sides` are the numbers of its four lines and
whose `annotation` is the first of them, as long as it has all four; and
the dimensions, center marks, centerlines, notes and balloons of what is
drawn (`linear`, `radius`, `center_mark`, …). A view's row has `items` of
its own, what is drawn in the view (`line`, `arc`, `rectangle`, `text`,
`hatch`; a hatch is always drawn in a view), as the sheet's. None of them
can be hidden alone. Leaders between views and inspection items are not
listed.

## Flat Pattern views

- **Its direction is the pattern's.** The view looks square onto the
  developed solid along the pattern's frame where the body is placed:
  the view's x is the frame's x and its y the frame's y (the direction to
  the eye their cross product), so that it is the flat picture the cut
  sheet and the DXF draw, mirrored when the pattern is seen from the
  back. With an `occurrence` the view is oriented in the body's own
  component ([`frame`](#orient-in-a-base-views-frame) `component` when
  left out): its coordinates are that component's, so that `flipped`,
  another Seen From and a moved or turned occurrence leave the blank where
  the component's own drawing would have it. With `frame` `assembly`, as a
  design file's views without the field, they are the drawing's
  component's, and the blank shifts on the sheet as the occurrence moves.
  Whatever `direction` `add_drawing_view` is given is replaced by it
  (it is written as a given `{"toward_eye", "x_axis"}`); whenever the
  sheet is drawn it follows the pattern (a moved body, another fixed
  panel or side), and the `drawing` query's `direction` is the one it is
  drawn with. `edit_drawing_view` with a `direction` for it is refused
  (`a Flat Pattern view looks square onto its blank: its orientation
  follows the Flat Pattern`); its `scale`, `rotation`, `label`, breaks,
  style and line styles work as on any base view.

The `drawing` query gives a drawn Flat Pattern view `flat_pattern`:
`body`, `name`, `occurrence` (null for none), `size` (the blank's width
and height in the view, model mm), `bends` (how many bends have lines),
`up` and `down` (how many lines of each), `bend_notes`, `flipped`,
`seen_from` (`front` or `back`: the side the view shows), and
`bend_lines`, each with its `bend` (`{"feature", "slot"}`), `piece`,
`up`, `pen` (`chain` or `phantom`), `angle` (degrees), `radius`, `line`
(its two ends on the sheet) and `note` (null with the notes off), and
`tears` (each Tear's one cut line: `line` on the sheet and `length`;
[Tears](manufacturing.md)).
In the design file the view's `subject` is kept as given.

### Flat Pattern views > Flip: the other side of the blank

- The flipped blank is the Flat Pattern the body has seen from that side
  (`Document::developed_flat_pattern_seen`, the model's own side
  evaluation, `FlatPatternDef::reference_side` swapped for this view
  alone): the same fixed face and x axis setting, that side's frame (its
  x axis reversed, the eye on the other side), its outline, holes and
  cut-outs, and every bend's direction the other way. The view looks
  along that frame (its stored direction is set with the edit and is the
  frame's whenever the sheet is drawn), its bend lines take the other
  pen, their notes and a Bend Table on the view say UP and DOWN the other
  way; each bend keeps its id, number in the bend order, angle and
  radius. A pick of a bend line (`ViewPick::bend`) keeps its bend. The
  `drawing` query, the sheet and an exported drawing take the same
  evaluation.

### Section views > The cutting line

The `drawing` query gives each section view `cut` (`straight`, `offset`,
`angled`), `arrow_offsets`, and in the sheet's layout `cut_line`: `kind`,
`corners` (the cut's corners on the sheet; a straight one's two ends as
drawn), `ends` (where each arrow stands), `outward` (each end leg's
direction away from the view on the sheet) and `depth_lines` (where its
depth ends, [Section Depth](#section-depth)).

### Section views > A section limited to its line

`edit_drawing_view` takes `bounded` (true or false) for a section that has
its line on a parent (`view 3 has no line on a parent view to limit its
section to` otherwise); any other view refuses it (`view 1 has no section
line`). The `drawing` query gives a section's `bounded`. A section without
a parent (an export's) cannot be limited.

### Section views > Cross-sections

- The `drawing` query's section views carry `section_type` and
  `placement`.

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
| `drawing_hatch` | `drawing`, `view`, `at` (a sheet point on the view) | `body` and `occurrence` found at the point as `edit_drawing_hatch` finds them, `body_choice` and `component_choice` (the sheet's choices for the body and for its occurrence, or null), `library_not_sectioned`, `sectioned` (whether the sheet's sections cut it) |

### Local sections > Adding and editing local sections

The `drawing` query lists each view's `local_sections` (`boundary` in the
view's coordinates, `depth`, and `shape`, `sides`, `sketch` and
`depth_from` as below). In files a view stores them as `local_sections`
(left out when it has none).

### Local sections > Boundaries

The `drawing` query and files list a local section's `shape` (left out
when straight) and a sketched one's `sides` (each `{"line": {"from",
"to"}}`, `{"arc": {"center", "radius", "start", "sweep"}}` with a signed
sweep, or `{"bezier": [p0, p1, p2, p3]}`) in place of its `boundary`.
Turning the view on the sheet turns its sides with it.

### Local sections > Linked sketched boundaries

A sketched boundary is linked to the lines and arcs drawn in the view that
it runs along: the local section keeps their ids as `sketch` (in the
loop's order, the line clicked on first, run the way it is drawn) beside
its `sides`, in the `drawing` query and in files.

### Local sections > A local section's picked depth

The `drawing` query and files list a local section's `depth_from`
(`view`, `pick`; left out without one). Pasting a view with the view its
depth was picked on gives the copy the copied view.

### How views are projected > The projection cache in answers

A drawing command (the drawing, sheet and view commands, and the
annotation, revision and template commands) and the `drawing` query
answer with `projections` when their work asked for any view's
projection: one entry per view, `{"view": 1, "bodies": 1, "ms": 2252.7,
"cached": false, "polygonal": false}`: how many bodies the view shows (a
view of the design: the bodies it recorded when it was placed), whether
the kernel projected them (`cached` false, its milliseconds) or the
projection came from the projection cache (`cached` true, the lookup's
milliseconds), and whether the projection was made from a triangulation
for some of its bodies at least (`polygonal`: the quick path, `exact`
false, or the `polygonal` style) instead of the exact edges. The
application writes one line of each to its log (`Drawing projection of
view 1: 1 bodies, 2252.7 ms, projected exactly`, `…, projected from a
triangulation`, or `…, from the cache`).

### How views are projected > Projected once, inside the command

A view added or edited is projected at the scale it keeps inside its
command: `add_drawing_view`, `edit_drawing_view` (all but a move or a
label's move) and `edit_drawing_sheet` (when its projection method turns
views) work their sheet out before they keep it, so the `drawing` query
after them takes every view from the cache, and the work is the command's
job in the application (its progress after 400 ms, its Cancel). A base
view's scale that fits the sheet (`"fit"`, left out, or `"parent"` on a
base view) comes from the boxes of its bodies seen along it, not from a
projection: the view is projected once, at that scale (only a kernel
without bodies' boxes projects it first to measure it). In a job the
kernel's projection is given up on a Cancel (OCCT's hidden-line removal
looks at no progress, `core/ffi-kernel/src/kernel/abandon.rs`) and the command is
refused (`the computation was canceled`), the drawing as it was; the
kernel's time limit (300 s, `MITCAD_KERNEL_TIME_LIMIT`) gives a projection
up too, and the view is then not drawn (its `error`). For tests the job's
delay (`RecomputeMonitor::set_test_delay`; the application's
`MITCAD_TEST_RECOMPUTE_DELAY_MS=add_drawing_view=3000`) holds each
projection that long, ending early on a cancel.

### How views are projected > Drawn from the cache only

The `drawing` query with `cached` draws the sheet only from the projection
cache: when a view of it would need the kernel (a projection or a shading
the cache does not have: a model change, an undo, a drawing opened), the
answer is the drawing with its `sheets` listed but the one asked for not
drawn (no `box`, `group`, `scale` or `groups`), with `"uncached": true`
and no `projections`; the kernel is not asked. The application asks so
first and draws such a sheet in a job of its own.

### Lines of a view > Pens

Lines follow ISO 128's 0.35 series, from one table (`Pen::width` in
`core/model-drawing/src/sheet.rs`) for the PDF and SVG writers and the
application's sheet: visible edges 0.35 mm; dimensions, leaders, tangent
edges and a thread's roots 0.18 mm; hidden edges 0.18 mm dashed, as ISO
128 draws hidden outlines narrow; hatching 0.13 mm; the frame 0.5 mm; the
cutting plane 0.18 mm long dash dotted with its arrows and letter. A
drawing's Line Widths (`edit_drawing`'s `line_widths`,
[Drawing settings](#drawing-settings)) set other widths for the width
classes. The `drawing` query's `pens` give the writers' widths and dashes
in sheet millimetres; the application draws the sheet with them.

### Lines of a view > Hidden edges in isometric views

An isometric view's Hidden Edges is its own, never its parent's, and it
starts off:

- `add_drawing_view` and `edit_drawing_view` with a `style` whose
  `hidden_lines` is true on an isometric view mark the view
  (`isometric_hidden_lines: true` in the design file, written only then);
  only a marked isometric view draws hidden edges. The `drawing` query's
  `style` of an unmarked isometric view has `hidden_lines` off.

### Lines of a view > Hidden and tangent edges per body

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_body_edges` | `drawing`, `view`; what: `body` (`F6.b0`) with the `occurrence` path that places it, or an `occurrence` alone (every body it places); `hidden`, `tangent`: true draws them, false not, null follows the view again, a field left out stays as it is; or `reset: true` (Use View Style: the choice removed, an occurrence's with those of the bodies and occurrences within it) | `drawing`, `view`, `body_edges` (the view's choices as kept); undo step `Edit hidden and tangent edges in view 1 of Drawing1` or `Use view style in view 1 of Drawing1`; nothing changed, no step |

- **Kept** in the view in the design file; the `drawing` query gives them
  as the view's `body_edges`.

## Line styles in drawing views

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_line` | `drawing`, `view`; what: `body`, `occurrence`, `edge` (as a pick names them: an edge of a body by its topological name, a body alone, or an `occurrence` alone: every body it and its occurrences place), or `at` (a sheet point on the view: the edge a click there picks, `drawing_pick`'s `"want": "edge"`) with `of` (`edge` (default), `body`, `component`: the occurrence that places the picked body); `width` (`thin`, `thick`, `extra_thick`) and `pattern` (`continuous`, `dashed`, `chain`, `phantom`), `shown` (false: its lines left out of the view) and `color` (`auto`, `red`, `yellow`, `green`, `cyan`, `blue`, `magenta`, `gray`), one or more (a new choice starts as its lines are drawn: as its body's or occurrence's choice, else wide, continuous, the sheet's ink and shown; an existing one keeps what is not given); or `reset: true` (of a body or an occurrence it also draws again the lines of its edges left out); instead of `at` or the names, `edges`: several edges, each `{"body", "occurrence", "edge"}`, given the same choice | `drawing`, `view`, `line` (the choice as kept, null after a reset), with `edges` `lines` (each one's); one undo step `Edit line in view 1 of Drawing1` or `Reset line in view 1 of Drawing1` (`Edit lines …`, `Reset lines …` with `edges`; `Hide edge …`, `Show edge …` when edges are given `shown` alone: [Hide one edge of a view](#hide-one-edge-of-a-view)); a reset of what has no choice changes nothing |

**The long dash double dotted pattern.** Every pattern choice takes
`phantom` (ISO 128 type 05, the phantom line: 12, 1.5, 0.5, 1.5, 0.5,
1.5 mm), the lines and arcs drawn by hand too (`add_drawing_annotation`,
`edit_drawing_annotation`;
[Lines, arcs, texts and centre patterns](#lines-arcs-texts-and-centre-patterns)),
written as `width` and `pattern` in files. Pens of the `drawing` query:
`phantom`, `phantom_thick`, `phantom_extra_thick`.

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

### Shaded drawing views > The nearest face in front

| Query | Fields | Result |
|---|---|---|
| `drawing_shading_check` | `drawing`, `sheet` (0), `view` (every shaded view of the sheet when left out), `samples` (1 to 4000, 400: sample points along the longer side of each view's faces) | `views` (each `view`, `triangles`, `polygons`, `samples`, `hidden_shown`, `unpainted`, `worst`), `errors` (by view: why a view chosen could not be drawn) |

### Shaded drawing views > Shaded views without their edges

- **What goes.** Off, the view's sharp edges, outlines (hole rims, the
  silhouettes of round faces), tangent edges, hidden edges and thread
  roots are left off the sheet: the `drawing` query's view group, the PDF,
  the SVG and the print (which prints the SVG) show the shaded faces
  alone. What the drawing adds over the view stays: a section's hatching,
  a local section's boundary, an explode's trail lines, a Flat Pattern's
  bend lines, break lines, labels, the section lines and detail circles
  drawn on it, dimensions and the other annotations.

### Shaded drawing views > Shaded areas sent once

A shaded view of a large assembly (hardware with modelled threads) has
hundreds of thousands of shaded areas (`shade` items), and the answer of
such a sheet can exceed the MCP server's 8 MiB response limit
(`response_too_large`; `geometry: false` answers the sheet without its
items). The `drawing` query answers every item to whoever asks without
the two fields below; an asker that keeps the shaded areas it was sent
(the application) asks with them:

- `known_shading`: an object of view group ids, each with the `shade_key`
  of the shaded areas it holds of that group. Given (an empty object
  too), each group that starts with shaded areas (a shaded view's group:
  its areas under its lines) says `shade_key`, a 128-bit key of those
  areas' points and paints in hex, and `shade_count`, how many there are.
  A group whose key is the one held comes without them
  (`shades_kept: true`), its other items as they are. The key changes
  with anything that changes an area: the bodies' shapes, placements,
  explode, the view's direction, scale, place, breaks, detail circle,
  style and the bodies' colours. An annotation's edit, its undo and a
  style change of another view keep it.

- `shade_limit` (with `cached`): a sheet that would send more shaded
  areas than this (those not held) is not drawn: the answer says
  `uncached` with `shaded_areas`, their number, so that the application
  reads it in a job of its own, as a sheet the kernel has to project.
  Without `known_shading` there is no limit.

## Exporting drawings

`export_drawing` (`api/drawing.rs`, `crate::drawing`) writes the bodies at
the marker as a drawing on a sheet, or a drawing kept in the design as it
is (`drawing`), as a PDF, SVG, DXF or DWG file. Without `drawing` it
draws orthographic views with hidden lines removed, the overall sizes of
the views, the diameters of round holes, a hole table with their threads
and a title block. The views come from the kernel (`Kernel::project_view`,
[How views are projected](#how-views-are-projected)), the holes from
`Kernel::round_holes`, their threads from the `threads` query; the lines
are drawn as [Lines of a view](#lines-of-a-view) says.

| Field | Default | What |
|---|---|---|
| `path` | | the file; its extension (`.pdf`, `.svg`, `.dxf`, `.dwg`) gives the format |
| `format` | by the extension | `pdf`, `svg`, `dxf` or `dwg` |
| `bodies` | the shown bodies | uids or names; each where the design shows it (every placement of a component's body) |
| `sheet` | `A4` | `A4` … `A0` (ISO 216), `ANSI_A` … `ANSI_E` |
| `orientation` | `landscape` | or `portrait` |
| `scale` | `fit` | `fit`: the largest ISO 5455 scale (50:1 … 1:1000) at which the views fit ([The scale that fits the sheet](#the-scale-that-fits-the-sheet)); or `"1:2"`, `"2:1"`, a number (paper per model length) |
| `projection` | `third_angle` | or `first_angle` (ISO 5456-2) |
| `views` | `["front","top","right"]` | any of `front` (from -Y), `top` (from +Z), `right` (from +X), `iso` (from the front, right and above); Z is up |
| `section` | none | a section view: `{"analysis": "<Section Analysis>"}` (where it cuts) or `{"origin": [x,y,z], "normal": [x,y,z]}`; what lies on the normal's side goes, the view looks against the normal |
| `hidden_lines` | false | hidden edges dashed (not in the section views; the isometric view is laid out without them, [Hidden edges in isometric views](#hidden-edges-in-isometric-views)) |
| `tangent_edges` | false | edges between faces that meet smoothly, thin |
| `dimensions` | true | the width and height of each orthographic view, and one callout per hole size (`4x Ø6.6 THRU`, `CBORE Ø11 DEPTH 6.8`, a tapped hole by its thread; a thread along part of the wall with its own depth and the drill's size and depth on the line below, `M6x1 10` then `Ø4.92 15`) |
| `sketch_dimensions` | false | the distances, lengths, radii and diameters of the sketches whose plane faces a view square on, in that view; distances from a line and linear diameters only with a tolerance ([which kinds](sketch-constraints.md#tolerances-of-dimensions)) |
| `hole_table` | true | the holes each view shows end on, tagged per view (`A1`, `A2`, … `B1`), with X and Y from the view's lower left corner, size, depth and thread |
| `units` | the design's length unit | the unit of the values (`mm`, `in`, …), and of a DXF file's coordinates: the sheet in that unit of paper ([DXF units](import-export.md)); with `drawing` only the DXF file's unit (each sheet's own, else the design's, when left out) |
| `title` | `Untitled` | the design's name in the title block |
| `date` | today (UTC) | the date in the title block |
| `per_body` | false | a sheet per body: pages of one PDF, or SVG, DXF and DWG files `<name>-2.svg`, … |
| `exact` | true | exact edges; false: from a triangulation (quicker on large bodies). Some bodies are projected from a triangulation either way: [Exact and triangulated views](#exact-and-triangulated-views) |
| `drawing` | none | a drawing kept in the design (`D1` or its name, [Drawings in the design](#drawings-in-the-design)), written as it is: its sheets, views and title blocks; the fields above are then its own and refused, except `title` (where its sheets have none) and `units` (a DXF file's unit) |
| `sheet` | all | with `drawing`: one sheet's index (0 the first) |

Without `drawing` the export lays out a temporary drawing from the fields
above (`api/drawing.rs`, `auto_drawing`: each view a base view in the grid
below, the section a section view without a parent) and draws it as a
kept one is drawn, so the two give the same file; `add_drawing` with
`layout` keeps such a drawing in the design (File › Export Drawing).

File IO (`classes.rs`); MCP's `model_export` writes one with
`format: "pdf"` or `"svg"` (or `"dxf"` with `drawing`), the options in
`drawing` (`docs/mcp.md`); `mitcad-cli export-drawing` runs it
(`mitcad-cli export-drawing <design> <out> --drawing D1 [--sheet N]`
writes a kept drawing). Tests: `geometry.drawing` (the views, section and
holes of a counterbored block), `core/model-tests/drawing/src/drawing_tests.rs`
and `core/model-tests/drawing/src/dwg_tests.rs`,
`core/model-drawing/src/convention_tests.rs` (the line set, details
smaller than the pen, threads), `core.dwg` (the DWG writer),
`cli.export_drawing`, `app.ui-windows-drawing`.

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

### Lines, arcs, texts and centre patterns > A drawn line's width and pattern

A line's or an arc's pen is a `width` (`thin` (default, 0.18 mm),
`thick` (0.35 mm), `extra_thick` (0.7 mm, ISO 128's extra wide line))
and a `pattern` (`continuous` (default), `dashed` (3 mm dashes, 1 mm
gaps), `chain` (long dash dotted, 12, 1.5, 0.5, 1.5 mm)), any width with
any pattern; the dashes are the same at every width (the widths are the
drawing's [Line Widths](#drawing-settings)). `add_drawing_annotation` and
`edit_drawing_annotation` take both (an edit changes the one given and
keeps the other), and take `pen`: `thin`, `thick` and `extra_thick` are
that width and continuous, `hidden` thin and dashed, `chain` thin and
chain; given with `width` or `pattern`, `pen` sets both first and those
change their part. Refused where `pen` is (a text, other annotations: "no
points or pen"), and an unknown width or pattern. The `drawing` query
gives every line and arc its `width` and `pattern` beside its file form.

Files: a pen one of the five names says exactly is written as `pen`
(left out when thin and continuous), so that older versions read such a
file; the four other combinations are written as `width` and `pattern`
(older versions do not read a file that has one). A file's `pen` is read
as above. The sheet draws a combination with its width's line width and
its pattern's dashes (the `drawing` query's pens `thin`, `thick`,
`extra_thick`, `hidden`, `chain`, and `dashed_thick`,
`dashed_extra_thick`, `chain_thick`, `chain_extra_thick`), and so do the
PDF and SVG files; DXF and DWG put each of the four combinations on a
layer of its own (`HIDDEN_THICK`, `HIDDEN_EXTRA_THICK`,
`SECTION_LINE_THICK`, `SECTION_LINE_EXTRA_THICK`;
[Exporting drawings](#exporting-drawings)). Model edges, hatching,
section lines and the frame keep their fixed pens.

### Lines, arcs, texts and centre patterns > Centre marks' and centrelines' ends and pattern

A `center_mark` or `centerline` added by hand takes a reach and a pattern
of its own: `edit_drawing_annotation`'s `reach`, an object of signed paper
mm, each end given changing and the others staying: a line's or an arc's
`start` and `end` (a centerline's first and second end by its picks,
between parallel edges along the first edge's direction; a curved slot's
arc its counter-clockwise start and its end, along the arc; a round
face's axis seen from the side from its start), a cross's `left`,
`right`, `top` and `bottom` arms on the sheet's axes it draws them along.
Positive runs the end on beyond its default end (the circle's rim or the
line's last pick and 2.5 mm), negative stops it short, 0 is the default
end. `linked` (Link Ends, off by default) is stored with them: an end
given while it is on moves the opposite end on its axis (start with end,
left with right, top with bottom) by as much, unless that one is given
too. `reach: null` sets every end back to 0 and Link Ends off. `pattern`
sets its pattern (`continuous`, `dashed`, `chain`, `phantom`, narrow);
`null` is Auto, the drawing's `center_pattern`, else long dash dotted (a
small circle's cross is continuous). They are stored as the annotation's
`reach` (its non-zero ends and `linked`) and `pattern`, left out when
unset; the `drawing` query's annotation entries list them. The drawing's
`center_reach` is added to every end ([Drawing settings](#drawing-settings)).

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

### Picks on drawing views > References to a replaced component

`replace_component` pairs the occurrences inside the replaced component
with the replacement's ([assemblies.md](assemblies.md),
"Components inside a replaced board or design"). Beside the origins of
joints and constraints, these references to a component inside it follow
the pairing:

- **Drawings' references**, in all occurrences: a view's chosen or
  recorded bodies and its occurrence, annotations' and dimensions' picks,
  drawn lines' and lines' styles, the edge a local section's depth is
  measured to, a sheet's hatching choices, the leaders and offsets between
  its views, and a cut sheet's parts, whose occurrence path (from the
  drawing's component) goes into a component inside the replaced one.
  Their paths go through the paired occurrences, their bodies, faces and
  edges to the paired component's, matched as the picks are (the paths of
  comments, decals and selection sets into it go through the paired
  occurrences too; their bodies and faces follow where a drawing's or a
  feature's reference renamed the same ones). Each annotation's pick is a
  row of the answer with `feature` null and `drawing` the drawing's id
  (`D1`), `feature_name` the drawing's name and `slot` its view and
  annotation (`view 1, annotation 3`), or the link between views
  (`link 2`); what a view records it shows, a sheet's hatching and a cut
  sheet's parts are re-pointed without a row unless they have no match
  (`slot` `view 1`, `hatching`, `part 4`). A
  reference without a match keeps its path and names and is listed with
  `matched` null ("… the drawing reports it as not found until it is
  picked again"); the drawing then reports it as it reports any body or
  face it does not find. Such a replace keeps the old component and
  changes no drawing. Drawings of a component inside the replaced one go
  with that component.

## Snap to Grid

A drawing keeps a grid and a switch with its Drawing settings
(`DrawingDefaults`, saved with it): `edit_drawing` takes `grid` (the step,
paper mm, 0.1 to 100; `null`: 5 mm) and `snap_grid` (true or false).
Refused in words: `a drawing's grid step is 0.1 to 100 mm`. The `drawing`
query answers both, `grid` as the step in use (5 when the drawing has
none of its own).

### Snap to Grid > Labels and letters moved

A section's label (`SECTION A-A`), a detail's (`DETAIL B (2:1)`) and any
view's own `label` is drawn under the middle of the view's box, moved by
the view's `label_offset` (sheet mm), which `edit_drawing_view` sets:
`label_move` (a drag: added to it) or `label_offset` (where it goes; `[0,
0]` puts it back under the view; undo step `Move the label of view 2 of
Drawing1` when nothing else changes). The offset is from the label's own
place, so it moves with the view. The `drawing` query lists each view's
`label_offset` (null when it was not moved) and, on the sheet asked for,
its `label_box` (on the sheet, where the application starts a drag) and
`label_at`: the label's anchor (the middle of its text's baseline, moved
by its `label_offset`). Files: a view's `label_offset`, left out when
none.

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

## Tangent lines of a Flat Pattern view

- **The query.** The `drawing` query's `flat_pattern` entry of the view
  has `tangent_edges` (whether the view draws them for its body) and
  `tangent_lines`: each line's ends on the sheet (`line`) and its `pen`;
  empty with Tangent Edges off. Its `bend_lines` are as before.

## Previews of views being placed

The answer: `drawing`, `sheet`, `view` (the id it would get), `type`,
`place` (its place, as the command would keep it), `scale` (sheet mm per
model mm), `box` (its box on the sheet, two corners), `lines` (its visible
edges and its cut faces' outlines, each a polyline of sheet points
relative to `place`; no hidden edges, no shading), `points`, `thinned`,
`offset` (its place before the grid and its line, less `at`), `motion`
(`free`; `along`, with `along` a unit direction on the sheet: kept in line
with its parent, it moves along the line through `place` only; `fixed`: a
revolved cross-section on its line), `grid` (the step its place was
snapped to, when it was), a projected view's `side`, and `projections` as
a drawing command's.

## Title block lines' Width and Pattern

A line of a template's title block has the Width and the
Pattern a line drawn on a sheet has, and a Pattern Scale of its own:

- **In the template.** A thin continuous line of scale 1 is its four
  numbers, `[x0, y0, x1, y1]`, as every line before, so that existing
  templates, designs and the built-in ones read, write and draw as
  before. Any other line is an object: `{"points": [x0, y0, x1, y1],
  "width": "thick", "pattern": "dashed", "pattern_scale": 2}`, `width`
  `thin` (left out), `thick` or `extra_thick`, `pattern` `continuous`
  (left out), `dashed`, `chain` (Center Line) or `phantom` (Long Dash
  Double Dot), `pattern_scale` more than 0 and at most 100 (1, left
  out). `edit_drawing_title_block`, `save_drawing_template`, the
  libraries' files, `drawing_templates` and the `drawing` query's
  `title_block_layout` keep them so; anything else is refused (another
  width or pattern, another key, a scale of 0 or more than 100).

- **Drawn.** Each line with the pen a sheet's Line of that Width and
  Pattern takes (`sketch_pen`: `dashed_thick`, `chain`, …), the drawing's
  Line Widths applying; its dashes and gaps `pattern_scale` times its
  pen's. The `drawing` query gives a scaled line its `dash_scale` beside
  its `pen` (left out at 1; the application multiplies the pen's `dashes`
  by it), the PDF and the SVG (which print uses) write the dashes scaled,
  the DXF writes the line on its pen's layer with its own linetype scale
  (group 48). A continuous line has no dashes: its scale draws nothing.
  The frame and the block's outline keep their 0.5 mm Frame pen.

## Hidden lines and center marks

| Command | Fields | Result |
|---|---|---|
| `show_drawing_lines` | `drawing`, `view` | `drawing`, `view`, `shown` (how many choices drew their lines again); undo step `Show all lines in view 1 of Drawing1`; none left out changes nothing |
| `hide_drawing_center_mark` | `drawing`, `view`; `at` (a sheet point on the mark's arms or on the centreline as drawn, its gaps too) with `within` (sheet mm, default 1.5), or `body` (with `occurrence`) and `edge` (a circle the mark marks) or `face` (a round face the centreline runs along) | `drawing`, `view`, `mark` (as kept); undo step `Hide center mark in view 1 of Drawing1`; one hidden already changes nothing |
| `show_drawing_center_marks` | `drawing`, `view` | `drawing`, `view`, `shown` (how many); undo step `Show all center marks in view 1 of Drawing1`; none hidden changes nothing |

| Query | Fields | Result |
|---|---|---|
| `drawing_center_mark` | `drawing`, `view`, `at`, `within` (as `hide_drawing_center_mark`'s) | `drawing`, `view`, `mark`: what `hide_drawing_center_mark` would keep, null where the view draws no automatic mark there or its Center Marks is off (the menu's Hide) |

- **Lines left out.** A choice with `shown: false` (`LineStyle::shown`,
  written only when false) leaves the lines of what it names out of the
  view: its visible lines and its hidden ones (the dashed lines of a view
  with Hidden Edges that lie on the edge, or the body's), on the sheet, in
  print and in the PDF, SVG, DXF and DWG files, and the picks see the
  view's lines without them; the view's box, its other lines and the
  other views stay as they were.
  An edge's choice wins over its body's, so one edge of a body left out
  can be drawn again. The `drawing` query's view gives `lines_hidden`, how
  many of its choices leave lines out (the panel's count).

- **Centre marks.** `hide_drawing_center_mark` keeps the mark in the
  view's `hidden_marks` (`DrawingView::hidden_marks`, `HiddenMark`): a
  centre mark by an edge of its circle (concentric circles share one mark:
  any of them names it), a centreline by a round face along it (the faces
  of a stepped shaft share one: the whole centreline goes), each of its
  body where its occurrence places it, so it stays hidden when the model
  changes and while Center Marks is off and on again. The picks, the
  snaps and the ends a dimension takes no longer find it. A component's
  copied drawing maps them, an occurrence moved takes their paths along.
  The `drawing` query's view gives `hidden_marks`.

## Model space view numbers

A model space view (a base view whose subject is `model_space`) has a
number of its own, `model_space_number`, by which the application names
it: Model Space View 1 is the drawing's first one, whatever views of the
3D model the drawing has. The other views are named by their ids. The
same value is in the `drawings` query's `contents` (beside
`model_space`), in the `drawing` query's `views`, in
`linked_drawing_views` and, as `source_model_space_number`, on a linked
view of one.

## Bodies and components hidden in a view

The `drawing` query gives each view's `hidden_placements` (`[]` for none)
and, for a view that hides something, `hidden_placement_names` in the same
order: `name` (the body's, null for an occurrence), `occurrence_name`
(`Pin:1`, null for a body of the drawing's own component) and `gone` (the
design has it no more). The design file has a view's list only when it is
not empty.

What lies under a point of a view, named as `hide_placements` takes it:

| Query | Fields | Result |
|---|---|---|
| `drawing_body_at` | `drawing`, `view`, `at` (sheet mm); `picked` (optional): bodies picked on the view, a list as `hide_placements`' | `drawing`, `view`, `body`, `occurrence`, `name`, `occurrence_name`, `bodies`, `components`, `other_views` (`bodies` and `components`: counts); `body: null` and nothing more where no body lies |

## A sheet after Undo or Redo

Undo and Redo may take a sheet or its whole drawing away, or give the sheet
another place. An editor with work on the sheet that is not in the design
yet asks before the step runs:

| Query | Fields | Result |
|---|---|---|
| `drawing_sheet_after` | `drawing`, `sheet` (from 0), `step`: `"undo"` or `"redo"` | `drawing`, `drawing_stays` (whether the design still has the drawing), `sheet` (the sheet's place after the step, `null` when it is gone) |

## A sheet's zones

**The zone in a label.** `edit_drawing_view` takes `show_zone` (bool, off for
a new view) of a section or a detail view; another view is refused. Its label
then ends with the sheet's number and the zone its mark is in on its parent
view, a detail by its circle's center, a section by the middle of its line as
drawn: `DETAIL A (4:1) (SHEET 1 A2)`. A label of its own (`label`) gets it
too. It is worked out whenever the sheet is drawn, so it follows the parent,
the circle and the line; a mark outside the frame is in the nearest zone. The
label stays as it is without zones on the sheet and while the parent is
hidden, as is a linked drawing view's. The `drawing` query lists each view's
`show_zone` and, on the sheet drawn, its `zone` (`"A2"`, null when its label
names none); its `label` is without the zone.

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

## Section Depth

**In the design and the queries.** The view's `kind` has `"depth": 20`, left
out without one: a file from before opens as it was. The `drawing` query
gives a section's `depth` (null without one) and, in its `cut_line`,
`depth_lines`: for each leg its index `leg`, the `line` on the sheet where
the depth ends behind it, parallel to the leg (an angled section's meet on
the planes halving its bends, and a leg whose line closes up there has
none), and `behind`, the way the depth grows. They are for the application's
handles; no group of the sheet draws them, and no export has them.

## Converting views

A projected view may be made a base view of its own, and a base view a
projected view of another view, with everything on it kept:

| Command | Fields | Result |
|---|---|---|
| `convert_drawing_view` | `drawing`, `view`, `to`: `"base"` (a projected view) or `"projected"` (a base view), then with `parent`: the view on the same sheet it is to come from | `drawing`, `view`, `type`; to projected also `parent` and `side` |

## Views moved to another sheet

| Command | Fields | Result |
|---|---|---|
| `move_drawing_views` | `drawing`, `views` (their ids, on whichever sheets), `sheet` (the sheet they go on, from 0) | `drawing`, `sheet`, `views` (those moved), `links_removed` (how many leaders and offsets were removed); undo step `Move view 3 to Sheet2 of Drawing1` or `Move 3 views to Sheet2 of Drawing1` |

In the `drawing` query, and in the `drawings` query's `contents`, such a view
has `parent_sheet`, its parent's sheet (from 0). The sheet the parent is on
lists the views whose lines and circles it draws in `callouts`: each as the
views are listed, with `sheet` (the view's own) and no `box`. A view whose
out-of-date base view is on another sheet has `out_of_date_from_sheet`
beside `out_of_date_from`, and its sheet's `out_of_date_views` lists it.

## One step of an explode view

A base view with an explode view shows every step done. `explode_step` of
`add_drawing_view` and `edit_drawing_view` shows one of its steps alone, as
the design is put together:

- **The step is kept, not its number.** The view keeps the step's identity
  (`explode_step_id` in the `drawing` query, `id` in `explode_views`): a
  step added, moved or removed elsewhere changes the view's number, not
  what it shows. Once its step is removed, the view shows the design
  assembled and says so in its `warnings`.

In the `drawing` query a view has `explode_step`, the number now, null for
every step.

## Assembly instructions

| Command | Fields | Result |
| --- | --- | --- |
| `add_assembly_instructions` | `explode` (the explode view, by name), `name` (the drawing's; `<component> Instructions`, made free, when left out), `size` (A4 when left out), `orientation` (`portrait` when left out, or `landscape`), `steps_per_page` (1 when left out, 2, 4 or 6), `parts_page` (true), `cover` (true), `words` (the pages' texts in another language, below) | `drawing`, `name`, `component`, `sheets` `[{sheet, name, page}]` (`page`: `cover`, `parts` or `steps`), `steps` `[{step, id, name, note, sheet, view, components}]` (`components`: `[{component, name, number, count}]`, what the step adds), `warnings`; undo step `Add <name>` |

**The pages follow the design.** After every command that changes the
design, its names or the explode view, the pages are brought up to date in
the command's own undo step: sizes, counts, names, notes and places, the
steps' numbers and their order. A new step gets its page in its place. A
removed step's page goes with it, unless something was added to it: then it
stays, its `page` in the `drawing` query says `gone`, and its warnings say
why.

In the `drawing` query the drawing has `instructions` (`explode`, `size`,
`orientation`, `steps_per_page`, `parts_page`, `cover`, `unplaced`: how many
bodies no step moves were added later), and each page's sheet `page`
(`kind`, `steps`: the numbers of its steps now, `gone`).
`duplicate_drawing_sheet` of a page makes an ordinary sheet.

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

### Annotations > Datums and feature control frames

- **A frame under a dimension.** With `on` (a dimension's or a hole
  callout's name) a frame has no leader and stands under that
  dimension's text: its drawing is that text's place and frame with
  `"attached": "<name>"` (the application sets the frame just under the
  dimension line), it is not drawn (no `drawing`) while that dimension is
  hidden, it follows the dimension's new name when the dimension is
  renamed (the same undo step), and it becomes a leader to its own pick
  again (no `on`) when the dimension is deleted (the same step), as it
  does when a file or the document names no dimension of that name in
  `on`. Under a dimension its drawing and errors are that dimension's
  alone; its own pick (the dimension's first when it was put there) is
  only an anchor and is not checked, so it may be a vertex, a datum point
  or a whole body. A frame under a dimension whose pick is a vertex, a
  datum point or a whole body goes onto a leader with another pick in the
  same edit (`"on": null, "a": …, "at": …`): the check takes the new
  pick. `on` naming a note, a datum, a frame (itself too) or nothing is
  refused (`DatumA is no dimension`, `there is no dimension Width to
  stand under`).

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
parallel one), on the side towards the eye of the view it was added in; a
length between two planes picked has its ends slid within both faces to
their common edge on that side and to their far edge along its plane's
normal (the plane faces the eye: away from it), so that its extension
lines run from the faces' corners to a line outside the part; a view's
ties between planes facing it alike go to the one most along its up (a
horizontal plane). A leader's text (a note's, a frame's, a callout's) goes
the shortest way out of the part in its plane on an oblique leader, never
along the text nor straight up: of the directions up and out to its own
side (45 degrees, then steeper), up and out to the other side, and down
and out (in that order of preference), the one that leaves the bodies'
extent soonest without crossing a leader or a text laid out before it in
a parallel plane, 2 text heights past the extent, after a landing of 1.5
text heights level with the text's first line (the leader's
`dimension_lines`: the leader to the point, then the landing; the other
lines hang below), and moves on up past the leaders' texts laid out
before it (their size estimated from their words) and on past the
lengths' dimension lines laid out before it as seen in its plane; without
a body four along and three across from its point. A leader's text moved
(`text_offset`) nearer its point along the text than its landing is long
takes a landing of at most half that way back, so that the leader meets
it at an obtuse bend, and none right above its point; the application
draws the landing in proportion to its text as drawn (longer where the
text is held to its least height on screen). A datum label on a face
stands on a stem 3 text heights long square to that face (its normal in
the label's plane), its square centred past the stem's end (`"align":
"middle"`, no landing); on a planar face its triangle stands on the
face's outline where the stem leaves the face (the convex outline of the
face's box corners seen in the label's plane), its base along that
outline and the stem square to it in the plane. A round face's circle (a
radius, a diameter) is drawn at the face's end towards the default
isometric view's eye. A radius, and a diameter without a plane, lie in
the circle's plane, the text out from the bodies' middle, one and a half
radii and at least three text heights past its rim, a diameter on a
leader from outside with its one arrow on the rim and no centre mark. A
diameter added in a view takes the view's plane as a note does: there it
is a leader from outside to the rim's point that lies out from the
bodies' middle, its arrow on the rim, its text level on a landing
(`align` as a note's), laid out as a note's; a frame under it stands
below its text as under a hole callout; an angle's arc is five text
heights out without its picks' reach. The automatic text height takes
the size of the design (its root's bodies with the annotated ones).

## Annotations' height, colour and placement

**Text height.** The annotations' texts are one height in model units
(mm), in their planes, so that they grow and shrink with the model like
their lines: the design's setting
([`set_annotation_text_height`](#set_annotation_text_height)), or, left
unset, the automatic one — of the ISO 3098 series 2.5, 3.5, 5, 7 and 10 mm
the largest at most a fiftieth of the size of what is annotated (the
diagonal of the box of the bodies the shown annotations' picks are on),
at least 2.5 mm; 3.5 mm when no body is known (datums only). Each
annotation's `drawing` has it as `text_height`. The application keeps a
text at least about 9 pixels high on screen when zoomed out.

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

**Following the model.** Whenever the sheet is drawn each pick is found
again by its name (`Kernel::edge_geometry`, `Kernel::face_geometry`), so
the annotation follows the model; one that is gone (its body no longer
shown by the view, its edge or face not in the body, a face that is not
round) makes the annotation **broken**: it is not drawn or exported, the
`drawing` query says why and gives it a small box beside its view, and
the sheet's warnings say `annotation 2 on view 3: the face F4:side(c1) of
Body1 is gone`. Paths and names of picks follow the design: an
occurrence moved to another parent takes the picks' paths along, a
component's copy maps its drawings' picks (bodies, occurrences, the
features in edge and face names), and a component's drawing refuses a
move of an occurrence out of it. A view's deletion takes its annotations
along. A view turned in its own plane (`edit_drawing_view`'s `rotation`)
turns its annotations with it (where a leader was clicked, a leader's or
a circle's text from its point; a horizontal or vertical dimension keeps
measuring along the same direction of the model: a quarter turn makes a
horizontal one vertical or the other way, another angle keeps its
`turn`, degrees, in the file; setting a dimension's `along` drops its
`turn`); a view that looks another way keeps its annotations on their
picks, broken where the view no longer sees them ([Drawing defaults,
sketches, patterns and turned
views](drawing-views.md#drawing-settings)).

#### Annotations on drawing views > Dimensions > A dimension's value

- **In the `drawing` query** a dimension's `label` writes its lines with
  ` / ` between them (`2x Ø.5 / THRU ALL`), as a hole callout's and a
  note's; `measured` is the value as the sheet writes it without its own
  texts (its prefix, value and tolerance, `40 ±0.1`, what a
  `format.replace` stands in place of); `value` its value (mm or radians);
  its `box`, and the box of the group that draws it, take every line.

#### Annotations on drawing views > Dimensions > ASME layout

The same groups serve the drawing editor and every export (PDF, SVG, DXF,
DWG). Code: `core/model-drawing/src/compose.rs` (`fits_in_line`,
`arrows_outside`, `dimension_arrows`, `elbowed`, `elbow_line`,
`ASME_SHOULDER`), `annotate.rs` (`round`, `unidirectional_text`,
`ValueText::lines`, `ValueText::write_beside`, `end_on_shift`). Tests:
`core/model-drawing/src/annotate_asme_leader_tests.rs` (radius and
diameter, one and three lines, either side, a drag across the centre, an
arc's drag; short vertical dimensions with and without room for the value
in line, the elbow on either side and below, ISO unchanged, a retrieved
sketch dimension), `annotate_asme_tests.rs`, `annotate_asme_drag_tests.rs`
(a drag of 0 mm and of 5 mm past the end, either end and an aligned line,
a value that fits, ISO unchanged), and
`core/model-tests/drawing-views/src/asme_leader_tests.rs` (through the
JSON api: a radius placed and dragged across the centre, a short
vertical dimension on its elbow, the `drawing` query's texts at
the places the PDF export writes them, the picks kept, a value past its
line's end dragged from where it is).

### Annotations on drawing views > Leaders and symbols

**Surface finish symbols** (ISO 1302). `finish` takes `process` (`any`,
`removal`, `no_removal`), `text` (the requirement, `Ra 1.6`), `rotation`
(degrees counter-clockwise from upright, a whole turn at most either way)
and `stand` (`"left"` or `"right"`: the side of its pick it stands on, by
the pick's own direction at the tip as its view shows it: an edge's from
its start to its end, a circle's counter-clockwise, a round face's outline
along its axis). Without `rotation`, a symbol with a `stand` rises square
to its pick at its tip on that side; with `rotation` it is turned so on
the sheet whatever its pick (and turns with its view when the view is
rotated); without either (a finish on a point, one of an older file) it
stands upright. Its requirement reads from the bottom or the right: where
it would read from the top or the left, the symbol is drawn mirrored, its
long leg on the other side. A new symbol on a view gets its `stand`
unless the command gives `rotation` or `stand`: the side its symbol was
placed to when `at` puts it off its tip, else the side where the view
shows no material 1 mm of paper from the tip (inside a section's cut
face, or inside a planar face the view sees face on), else, where both
sides or neither show material, the side away from the view's middle;
none on a pick that runs no way (a point). It is worked out again when the
symbol's `picks` change and when an edit leaves its `finish` with neither
`rotation` nor `stand`. **On the sheet**: `"type": "finish"` with no
`view` makes a symbol of the sheet (a general requirement, a legend's
symbol): `sheet` (0), `at` (its root, sheet mm), `finish` (`process`,
`text`, `rotation`; no `stand`), `height`; no picks, points, pen or
`text` (`a surface finish symbol has no text of its own: its requirement
is its finish's text`). It is kept as one of the sheet's `notes` with its
`finish` and no `text`; the `drawing` query lists it with `"type":
"finish"`, `"view": null`, its `finish` and its requirement as `label`;
its group is `surface-finish`, upright or turned by its rotation, no
leader. `edit_drawing_annotation` takes its `finish`, `at`, `move` and
`height` (anything else refused, and a `finish` for a text note);
`delete_drawing_annotation` deletes it. Undo steps `Add surface finish
symbol 4 to Drawing1`, `Move surface finish symbol 4 of Drawing1`, `Edit
surface finish symbol 4 of Drawing1`. The application: Surface Finish
clicked on the sheet away from every view adds the sheet's symbol there;
its panel's Rotation (°) row (empty: Auto) sends `finish` with `rotation`;
a drag that starts on a finish symbol's root (its leader's arrow once it
has one) or on a weld symbol's arrow slides the tip.

### Annotations on drawing views > Hole callouts on drawing views

- **The `drawing` query** gives its entry the hole's lines as they are,
  `lines` (the pitch circle's with them while it is on), and on one line
  each (split at `\n`) `measured`, what `replace` takes the place of (the
  panel's placeholder and Measured row); `label` is what the sheet writes,
  its lines joined by ` / `; `quantity` the count; `hole_circle` the circle
  the holes lie on, `null` for none, else `{"diameter": 190, "angle": 60,
  "full": true}` (mm; degrees between neighbors, `null` when uneven;
  `full` when they go all the way round); `unknown_placeholders` and
  `missing_placeholders` those of `replace` left as typed, the ones MitCad
  does not know and the ones the holes have no value for, each left out
  when there are none (with the latter a `warning`).

Code: `AnnotationType::HoleCallout` and its checks (`annotate_def.rs`),
its layout and `hole_callout_text` (`annotate.rs`), the circle and the
placeholders (`hole_words.rs`), `hole_words_of`, `WrittenCallout`, the
`drawing` query's entry, the keep (`drawing_annotations.rs`), the holes
counted (`holes_on`, `holes_alike`, `hole_callouts.rs`). Tests:
`core/model-drawing/src/hole_words.rs` (the circle and the spacing of odd
and even counts, of a part of a circle, holes on none, templates),
`tools/cli/drawing-hole-pattern-callout-test.py` (a Circular Pattern on the
real kernel: its quantity and radius, the hole's diameter and thread
changed, saved, opened again, exported; holes with a modeled thread,
without and with a radial clearance, their body moved and
mirrored), `core/model-drawing/src/annotate.rs`
(`hole_callout_tests`: the exact lines of a simple, a counterbored, a
countersunk and a tapped hole with texts before, after and in place of
them, line breaks at their inner ends), `core/model-drawing/src/annotate_callout_tests.rs`
(the arrow on the line to the centre placed left of, above and right of a
hole, dragged round it, snapped, a callout of an older file, a round face
seen from the side; the ASME shoulder and lines on either side of a hole
seen end on and ISO's for the same placement, a drag across the hole, a
wall seen from the side), `core/model-api/src/annotations.rs` (a format
edit keeping the line break),
`core/model-tests/drawing-views/src/hole_callout_tests.rs` (a counterbored
hole's lines following its diameter and depth, own texts kept, replace and
back, a tapped hole, a round face of no hole, a refused pick, the file,
undo, a kept model callout, a pattern's copies and their circle),
`core/model-tests/drawing/src/hole_callout_export_tests.rs` (PDF, SVG, DXF
and DWG, a filled template too), `app/tests/drawing_tools.cpp` and the UI test
`tools/ui-scripts/drawing-hole-callout.mitcad-ui` (Linux, Windows, macOS).

### Annotations on drawing views > Centre marks, centrelines and extensions

**Ends and pattern of one's own.** A `center_mark` or `centerline` added
by hand takes a reach and a pattern of its own: `edit_drawing_annotation`'s
`reach`, an object of signed paper mm, each end given changing and the
others staying: a line's or an arc's `start` and `end` (a centreline's
first and second end by its picks, between parallel edges along the first
edge's direction; a curved slot's arc its counter-clockwise start and its
end, along the arc; a round face's axis seen from the side from its
start), a cross's `left`, `right`, `top` and `bottom` arms on the sheet's
axes it draws them along. Positive runs the end on beyond where it ends by
default (the circle's rim or the line's last pick and 2.5 mm), negative
stops it short, 0 is the default end. `linked` (Link Ends, off by
default) is stored with them: an end given while it is on moves the
opposite end on its axis (start with end, left with right, top with
bottom) by as much, unless that one is given too. `reach: null` sets every
end back to 0 and Link Ends off. `pattern` sets its pattern
(`continuous`, `dashed`, `chain`, `phantom`, narrow); `null` is Auto, the
drawing's `center_pattern`, else long dash dotted (a small circle's cross
continuous). They are stored as the annotation's `reach` (its non-zero
ends and `linked`) and `pattern`, left out when unset; the `drawing`
query's annotation entries list them. An edit of the ends lays the
annotation out on its picks first and is refused in words where an arm
would end at or behind its centre (`a center mark's arm is shortened past
its center`), a line's ends would meet or pass one another, or an arc's
would (`… past its other end`); every end moves at most 500 mm either way.
A reach or a pattern on another annotation, a pattern of Auto or a reach
on a line or an arc drawn in a view, is refused in words. The undo step is
`Edit <kind> <id> of <drawing>`. The drawing's `center_reach` is added to
every end of the centre marks and centrelines added by hand
([Drawing center line ends, section letters and Drawing
settings](drawing-views.md#drawing-settings)).
The pattern and the colour combine; the SVG, the PDF, the DXF and the DWG
draw the pen the group carries.

### Annotations on drawing views > Lines, arcs, texts, rectangles and hatches

- **The pen** of a line or an arc: a `width` (`thin` (default, 0.18 mm),
  `thick` (0.35 mm), `extra_thick` (0.7 mm, ISO 128's extra wide line))
  and a `pattern` (`continuous` (default), `dashed` (3 mm dashes, 1 mm
  gaps), `chain` (long dash dotted, 12, 1.5, 0.5, 1.5 mm), `phantom` (long
  dash double dotted, ISO 128 type 05: 12, 1.5, 0.5, 1.5, 0.5, 1.5 mm)),
  any width with any pattern; the dashes are the same at every width.
  Both are taken when added and edited (an edit changes the one given and
  keeps the other), and so is `pen`: `thin`, `thick` and `extra_thick`
  are that width and continuous, `hidden` thin and dashed, `chain` thin
  and chain; given with `width` or `pattern`, `pen` sets both first and
  those change their part. An unknown width or pattern is refused. The
  sheet draws a combination with its width's line width and its pattern's
  dashes (the `drawing` query's pens `thin`, `thick`, `extra_thick`,
  `hidden`, `chain`, `dashed_thick`, `dashed_extra_thick`, `chain_thick`,
  `chain_extra_thick`, `phantom`, `phantom_thick`, `phantom_extra_thick`),
  and so do the PDF and SVG files; DXF and DWG put each combination on a
  layer of its own (`HIDDEN_THICK`, `HIDDEN_EXTRA_THICK`,
  `SECTION_LINE_THICK`, `SECTION_LINE_EXTRA_THICK`, `PHANTOM`,
  `PHANTOM_THICK`, `PHANTOM_EXTRA_THICK`; `export_drawing`'s layers). A
  pen one of the five names says exactly is written as `pen` (left out when
  thin and continuous); the other combinations as `width` and `pattern`.

- **A circle** is a whole arc: `"type": "arc"` with `points` [centre, a
  point on it, the same point again], its pen and `view` or `sheet`. In a
  view its `refs` give the centre's pick and the point's pick twice (start
  and end), or `null`; each follows the design as an arc's does, so a
  circle about a pattern's centre through one hole's centre follows the
  holes. The `drawing` query's entry of a whole arc has `"circle": true`
  (the application names it Circle). Edited with new `points`, a whole arc
  stays whole: it ends where it starts, wherever its given end lies. A
  broken reference of its point says "its point on the circle".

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

**Text colour.** What takes a colour and writes a text
(`AnnotationType::takes_text_color`: all but a centre mark, a centreline,
a centre pattern and an edge extension, which are refused one in words:
`a center mark, a centerline or an edge extension writes no text: …`; a
text, a finish symbol and a table on the sheet take one) has its texts'
colour apart from its lines: `edit_drawing_annotation`'s `text_color`,
`auto` (the sheet's ink) or one of the colours above; `null` sets it back
to Same as Color, its texts in its `color`. Stored as `text_color`, left
out for Same as Color, so files saved before read and write the same.
`color` then paints the lines, extension lines, leaders, arrows and a
table's grid, and the texts too while `text_color` is left out: `"color":
"red", "text_color": "auto"` is a dimension or a note with red lines and
arrows and a black text; a table's `text_color` is its cells' texts'.
A colour or a text colour alone (or with `hidden`)
changes nothing else and is one undo step, `Color <kind> <id> of
<drawing>` (a text on the sheet `Color note <id> of <drawing>`, a custom
table `Color table <id> of <drawing>`), without working the view out, so
a broken annotation takes one too; several annotations are coloured or
reset as one step by running one edit each and `merge_undo` (the Drawing
panel's multiple selection, `Set the color of …` and `Set the text color
of the selected annotations of <drawing>`).
The model's annotations a view brings in and the centre marks and
centrelines a view draws by itself are always in Auto. The annotation's
group on the sheet carries it: the `drawing` query's group has `color`
(`#rrggbb`) when it has one and `text_color` (`#rrggbb`, `#000000` for
Auto) when its texts' ink differs from it, the drag preview's group too,
and the query
(with its geometry) lists the palette as `annotation_colors`: `[{"color":
"red", "rgb": "#ff0000", "index": 1}, …]` in the panel's order, `rgb` the
true colour of the standard colour `index` (1 to 6, gray 8). Every writer
starts from that group (`mitcad_model_drawing::sheet::Group::color` for
its lines and arrows, `Group::text_color` for its texts, set by
`Group::paint`): the
SVG writes its lines' `stroke` and its arrows' `fill` in the colour and
its texts' `fill` in the text colour (Auto writes black lines and texts
without a `fill`); the
PDF sets the stroke and fill colour (`RG`, `rg`) before the group and
black again after it, and a text of another ink in a state of its own
(`q … rg … Q`); the DXF puts its lines and arrow outlines on
layers of their own, `<category>_<COLOR>_<pen's layer>`, and its texts on
`<category>_<TEXT COLOR>_TEXT` (on `TEXT` when the text colour is Auto),
with the category from the group's class
(`DIMENSION`, `HOLE_CALLOUT`, `CENTER_MARK` for centre marks, centrelines
and centre patterns; `NOTE` for a leader note and a text, `DATUM`,
`FEATURE_CONTROL_FRAME`, `SURFACE_FINISH`, `WELD_SYMBOL`,
`EDGE_BREAK_SYMBOL`, `BALLOON`, `EDGE_EXTENSION`, `HOLE_TABLE`,
`PARTS_LIST`, `BEND_TABLE`, `CUSTOM_TABLE`), e.g. `DIMENSION_RED_THIN`,
`CENTER_MARK_BLUE_SECTION_LINE`, `HOLE_CALLOUT_GREEN_TEXT`, each layer of
the colour's index and the pen's line type and line weight, the entities
by layer; the DWG writes that drawing, its entities' colours by layer. An
annotation in Auto stays on the pens' layers and `TEXT`. Code:
`AnnotationColor`, `TextColor`, `ViewAnnotation::color`,
`ViewAnnotation::text_color`, `SheetNote::color` (`annotate_def.rs`),
`paint`, `lay_out`, `lay_out_note` (`annotate.rs`), `svg.rs`, `pdf.rs`,
`dxf.rs` (`annotation_layer`), `group_json`, `annotation_colors_json`
(`drawings.rs`), `color_rows` (`drawing_annotations.rs`). Tests:
`core/model-drawing/src/annotation_color_tests.rs` (the groups and the
four writers, the DWG read back, the new kinds and the text colour),
`core/model-tests/drawing/src/annotation_color_tests.rs` (two dimensions
in two colours, a multiple selection set and reset in one step, save and
reopen, a model and a view change, the exported files read back; a
leader note, a text, the symbols, a balloon and each table kind coloured
and set back, red lines with a black text in every writer). The
panel: [app/COMMANDS.md](../../../../app/COMMANDS-3.md#drawing-annotation-colors-mitcad3188).

## Edge break symbols on drawing views

- **Added** (`add_drawing_annotation` with `"type": "edge_break"`):
  `drawing`, `view`, `picks` (one: an edge, a corner or a point, or a sheet
  point the view picks there), `at` (where the reference line starts, sheet
  mm), `edge_break` (below; an undercut's sign alone, `-`, when left out),
  `height`; one undo step `Add edge break symbol 3 to Drawing1`.

**How it is drawn** (`mitcad_model_drawing::edge_break`): the arrow on
the pick's point nearest where it was clicked, its line to the reference
line's start (`text_offset` from the arrow, paper mm; 10, 8 when not
moved), the reference line running away from the arrow. On it the symbol
of ISO 13715's basic indication: a line 0.3 letter heights above the
reference line, an upright line from its left end (2 letter heights high,
3.3 with two limits), the reference line running on 0.5 letter heights
beyond it at the leader's end. In its corner (the standard's area a1), 0.4
letter heights right of the upright line: the sign alone, one limit after
its sign (`+1`, `-0.5`), equal sizes of `either` once (`±0.05`), else the
upper limit over the lower, each with its sign (`-0.1` over `-0.5`, `+0.3`
over `-0.1`). Sizes are written with up to four decimals, no trailing
zeros, and a hyphen-minus for the minus (the sheet fonts of every export
have it). The group's class is `edge-break-symbol`; every part is a thin
line, the filled arrowhead or a text, so the PDF, SVG, DXF and DWG exports
and prints carry it as drawn. The `drawing` query's `label` writes it in
words: `undercut -0.1 / -0.5`, `passing or undercut ±0.05`.

## Weld symbols on drawing views

- **Added** (`add_drawing_annotation` with `"type": "weld"`): `drawing`,
  `view`, `picks` (one: an edge, a corner or a point, or a sheet point the
  view picks there), `at` (where the reference line starts, sheet mm),
  `weld` (below; a fillet on the arrow side when left out), `height`; one
  undo step `Add weld symbol 3 to Drawing1`.

- Both: a contour beyond the symbol, the finish's letter beyond it,
  blended toes as two small arcs; all around and the field weld's flag at
  the arrow's end of the line, the tail's fork and text at its other end.
  The group's class is `weld-symbol`; every part is a thin line, an arc, a
  filled flag or a text, so the PDF, SVG, DXF and DWG exports and prints
  carry it as drawn. The `drawing` query's `label` writes its welds in
  words: `fillet a5 (arrow side) / all around / 141`.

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

### Tables on drawing views > A table's columns and rows

A hole table's, a parts list's and a bend table's `table` take each
column's own formatting and the rows' least height:

- **The `drawing` query** gives each table's entry `grid` (`x`: its
  columns' borders from left to right, `top`, `bottom`, sheet mm), what a
  drag of a column's border takes, and `available` lists each column's
  shown `header` with its own `default_header`. The sheet, the print and
  the exports write the same laid-out group (the texts' `anchor` is
  `start`, `middle` or `end`).

### Drawing annotations' commands and queries > `add_drawing_annotation`

| Command | Fields | Result |
|---|---|---|
| `add_drawing_annotation` | `drawing`, `view` (or `sheet` (0) for what goes on the sheet: a `text` note, a `finish` symbol, a `line`, `arc` or `rectangle`, a `parameter_table`), `type` ([the types](#annotations-on-drawing-views)), `picks` (picks or sheet points), `picked_at`, `along`, `reference` (a linear dimension's edge for `parallel_to_edge` and `perpendicular_to_edge`: a pick or a sheet point on it), `at` (a sheet point: a dimension's line and text there, a leader's text, a symbol, a table's upper left corner), `on_grid`, `series` (`baseline`, `chain`), `format`, `tolerance`, `text`, `height`, `letter`, `frame`, `finish`, `weld`, `edge_break`, `terminator`, `reverse_a`, `reverse_b`, `arrows`, `table`, `parameter_table`, `balloons`, `points`, `refs`, `pen`, `width`, `pattern`, `angle`, `spacing`, `color` | `annotation` (its id), `annotations` (all of a series, a rectangle's four lines), `balloons` (a parts list's); undo step `Add dimension 3 to Drawing1`, `Add note 4 to Drawing1`, `Add 2 dimensions to Drawing1` |

### Drawing annotations' commands and queries > `edit_drawing_annotation`

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_annotation` | `drawing`, `annotation`, and what changes: `move` (`[dx, dy]`, a drag on the sheet), `shift`, `slide` (a leader's tip along its pick), `at`, `picks` (re-attached), `type` and `view` (with `picks`), `along`, `reference` (a new edge for `parallel_to_edge` and `perpendicular_to_edge`), `format` (the fields that change; `null` back to the default), `tolerance` (`null`: none), `text`, `height`, `letter`, `frame`, `finish`, `weld`, `edge_break`, `terminator`, `line_offset`, `text_offset` (`null`: the default), `text_width`, `text_align` (a note's box, below), `arrows` (`null`: Auto), `reverse_a`, `reverse_b`, `supplementary`, `reach`, `pattern`, `color`, `hidden`, `table`, `parameter_table`, `add_missing_balloons`, `points`, `refs`, `pen`, `width`, `angle`, `spacing`; a text note's `text`, `at`, `move`, `height` | `drawing`, `annotation`, a slide's `warning`, `add_missing_balloons`' `balloons` and `unfilled`; undo step `Move dimension 3 of Drawing1` (a move alone) or `Edit dimension 3 of Drawing1` |

**A note's box** (`text_width`, `text_align`; a leader note alone, refused
in words for another type). `text_width`: 5 to 1500 mm of paper, the width
its text is written in; `null`: as wide as its widest line. Each typed line
is broken between words where it would be wider, measured as it is drawn
(its height, bold and italic, the properties and parameters filled in), a
word wider than the box between its letters; the typed breaks stay and
`text` stays as typed. The box grows upward from the shoulder, which is as
long as the box; the arrow's tip and the shoulder's start do not move.
`text_align`: `left`, `center` or `right` in the box; `null`: Auto, from the
leader's side (left of the text for a note right of its target, right of it
for one on the left). The `drawing` query gives a note's box as `text_box`
(its lower left and upper right corner, mm), inside its `box`; the
application drags its outer edge. The sheet, print and every export write
the same lines. Code: `note_lines`, `note_text_box` and `leader_text_in` in
`core/model-drawing/src/annotate.rs`; tests:
`core/model-tests/drawing/src/drawing_standards_8119_tests.rs`.

### Drawing annotations' commands and queries > `delete_drawing_annotation`

| Command | Fields | Result |
|---|---|---|
| `delete_drawing_annotation` | `drawing`, `annotation` or `annotations` | `deleted`; undo step `Delete annotation 3 of Drawing1` |

### Drawing annotations' commands and queries > `drawing_pick`

| Query | Fields | Result |
|---|---|---|
| `drawing_pick` | `drawing`, `sheet` (0), `view` (the smallest drawn view there when left out), `at` (a sheet point), `type` (an annotation type: what it picks) or `want` (`any`, `point`, `line`, `circle`, `snap`, `datum`, `edge`, `dimension`, `round`, `straight`; neither given: `dimension`, the Dimension tool's Auto), `outline`, `from`, `from_edge`, `tangent`, `choices`, `quadrants`, `break`, `pick`, `prepare` | `view`, `pick`, `seen`, `at`, `items`, and what the pick is (below); `"pick": null` where the click picks nothing |

**The answer**: `pick` (the pick a command takes), `seen` (`point`,
`line`, `circle`, `axis`, `face`, `break_side`, `grid`), `at` (its point on
the sheet) and `items` to show it (`{"point"}`, `{"line"}`, `{"circle":
{"center", "radius"}}`, `{"arc": {"center", "radius", "start", "end"}}`,
and for a circle or an arc seen tilted `{"polyline": [[x, y], …],
"closed"}`, [Circles seen tilted](#circles-seen-tilted); sheet mm; the
centre of a circle or an arc seen end on listed as a point). The `items`
of a line, a circle or an arc carry the `pen` (a name of the `drawing`
query's `pens` table) of the lines the view draws there: of the projected
lines that lie on it, the widest one's, with the view's chosen line
styles; a line along a centre mark (`center_line`) is `chain` unless it
lies on a line of the view; an item the view draws no line under has no
`pen`; a `point` never has one (the application draws a hover's or a
pick's mark that wide at the zoom and 2 pixels more on each side, never
narrower than 2 pixels (the hover) or 2.5 (a pick), see-through). With
neither `type` nor `want`: `alone` (whether the pick makes a dimension
alone) and `next` (the refusal's words when it does not). What the pick
is: `center_line`, `pattern_circle`, `drawn_line` (`edge_extension`,
`line`, `line_end`; a circle or an arc drawn in the view `circle`,
`circle_center`, `circle_point`, `arc`, `arc_center`, `arc_point`),
`center_end`, `extension_crossing`, `intersection`,
`thread`, `tangent` (`near`, `far`), `seam`, `rim`, `corner` and `middle`
(true for an end and for the middle of the straight line drawn for a circle
seen edge on or a round face seen from the side), `edge_on` (true for a
circle seen edge on, its plane along the line of sight, drawn as a straight
line; left out for one seen tilted, drawn as an ellipse), `undrawn`,
`feature`;
with `outline: true` also `outline`, `{"body": <the body's name>, "lines":
[[[x, y], …], …]}`, the visible lines the view draws of the picked body
(each a list of sheet points; an arc in steps of at most 10 degrees; empty
when the kernel does not say which body a line is of), so that the
application shows which of bodies that meet at a corner the pick is on;
with `choices: true` also `choices` ([What a click
picks](#what-a-click-picks)).

#### Drawing annotations' commands and queries > `drawing_snap` > Snap to Grid

While the drawing's `snap_grid` is on ([Snap to Grid on a drawing's
sheets](drawing-views.md#snap-to-grid):
the step `grid`; the sheet's grid through the sheet's lower left corner,
a view's through its `place`) and the query is not `free`:

- `point` (instead of a `command`): `at` to the nearest point of the
  sheet's grid, or of the grid of `view` (a view or a linked drawing view:
  the same step through its `place`) when given; with `along` only that
  sheet coordinate snaps, the other stays as given. Answer: `{"at",
  "snapped": true, "grid": step}`. The application asks it for a Line's or
  an Arc's click (In the View Clicked: the grid of the view clicked first;
  On the Sheet: the sheet's), a break's side (the sheet's, `along` its
  Direction: Horizontal `x`, Vertical `y`), a detail circle's middle and
  edge (the sheet's), and a dragged label's or letter's anchor (the
  `drawing` query's `label_at` and `letter_at`; the sheet's).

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

### Sheets and title blocks > `edit_drawing_sheet`

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_sheet` | `drawing`, `sheet` (0), and the fields to change: `name`, `size`, `orientation`, `scale` ([The sheet's own scale](drawing-views.md#the-sheets-own-scale)), `projection`, `title_block` (`title`, `number`, `author`, `date`, `properties`), `units`, `annotations`, `template` | `drawing`, `sheet`; undo step `Edit Sheet1 of Drawing1` |

### Sheets and title blocks > `edit_drawing_title_block`

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_title_block` | `drawing`, `sheet` (0), `title_block`: the whole block as a template has it (`width`, `height`, `lines`, `fields`, `images`, `projection_symbol`); `show_frame`, `show_title_block`, `zones` ([A sheet's zones](drawing-views.md#a-sheets-zones)) (as they are when left out); `revision_table` (its rows and columns, null for none; as it is when left out); `properties` (the template's own properties, replacing its list; as they are when left out) | `drawing`, `sheet`; undo step `Edit title block of Sheet1 of Drawing1`; nothing changed is no undo step |

It replaces the title block of the sheet's copy of its template; a sheet
of the simple title block gets a copy of the ISO template (`id` `custom`,
`name` `Custom`, without its size and projection method) around the block
given, which `save_drawing_template` can then save. Refused as a template
is (a field without a cell, an image that is none) and when the block with
the revision table's room does not fit in the sheet's frame. A sheet whose
template has no title block is refused unless the command puts the block
back (`Sheet1 of Drawing1 has no title block: its template Blank leaves
it out (show_title_block true puts it back)`). The template's title
block, its images, `show_frame` and `show_title_block`: [Drawing templates
of one's
own](drawing-views.md#drawing-templates-and-revisions).
The `drawing` query's drawn sheet gives what the editor edits: `frame`
(its corners), `title_box` (the block's corners on the sheet),
`title_block_layout` (the block; the ISO template's for the simple block)
and `revision_table_layout` (the table the editor starts from, the ISO
copy's for the simple block); a sheet's `template` gives its
`revision_table` (null for none) and `properties`.

**The template's own properties** (`properties`, left out while empty):
`[{"name": "Checked By", "default": "QA"}, {"name": "Customer"}]`
(`default` left out while empty). A field's `{Checked By}` shows the
sheet's value, else the template's default, else the component's property
of that name. Names are matched without their case and the spaces around
them. Refused (`check`): an empty name, one with a brace, two of one name,
a name a field fills in by itself (`TITLE_NAMES`: `title`, `name`,
`drawing`, `number`, `part_number`, `part_name`, `sheet_part_number` (these
two are kept in a template that had them), `description`, `author`, `date`,
`scale`, `sheet`, `sheet_number`, `sheets`, `size`, `units`,
`projection`, `revision`, `release`, `material`, `mass`) and a `param:`
name. `drawing_templates` lists them in a template's data;
`save_drawing_template` keeps them (not the sheet's values).

## Drawing settings that annotations follow

Settings of a drawing and of its views that decide how annotations and
lines are written and drawn. The commands that set them,
`edit_drawing`, `add_drawing_view` and `edit_drawing_view`, are described
in [Drawing views](drawing-views.md); the [`drawing`](#drawing) query
answers each setting under its name.

**Line Widths.** `edit_drawing` takes `line_widths`: `iso_128` (0.18,
0.35, 0.7 mm; the default, left out of the file), `asme_y14_2` (0.3, 0.6,
1.2 mm: ASME Y14.2 gives the thin and the thick width, 0.3 and 0.6 mm; it
has no extra-thick width, so the 1.2 mm is MitCad's own, twice the thick
line, the step ISO 128's series takes) or `custom`, with
`thin_width`, `thick_width` and `extra_thick_width` (paper mm, 0.05 to 2,
refused in words outside; `null` ISO 128's; kept while another set is
chosen). One undo step (`Edit <drawing>`). The `drawing` query answers
`line_widths`, the three Custom widths and `widths` (the three it draws
with). Every pen of a width class takes its width (`Pen::width_in` with
`LineWidths`, from `DrawingDefaults::line_widths`): Thin, Hidden, Chain,
Phantom; Thick and Extra Thick with their dashed, long dash dotted and long
dash double dotted forms. Hatch (0.13) and Frame (0.5) keep theirs. The
sheet carries them (`Sheet::widths`, set by `SheetSetup::widths`): the
drawing query's `pens`, the SVG (and so print), the PDF, the DXF's layer
line weights (the nearest standard weight) and the DWG, and the details
smaller than the pen and the short edges measured by it
(`convention::simplified_with`). The drawing's `standard` does not change
them. A File › Export Drawing laid out without a stored drawing and a cut
sheet draw ISO 128's. A thread's crests and its end line take the body's
or the component's Edit Line pen, and an edge's (This Edge) where they lie
on it (the crest circle on a hole's mouth seen end on); the roots stay
thin. Code: `core/model-drawing/src/convention.rs` (`detail_size_with`,
`simplified_with`, `ThreadInput::pen_source`),
`core/model-drawing/src/sheet.rs` (`LineWidths`, `Pen::width_in`,
`Sheet::widths`), `svg.rs`, `pdf.rs`, `dxf.rs`, `compose.rs`;
`core/model/src/drawing/def.rs` (`LineWidthSet`,
`DrawingDefaults::line_widths`); `core/model-api/src/drawings.rs`
(`edit_drawing`, `pens_json`). Tests: `core/model-drawing/src/convention_tests.rs`
(the body's and the edge's pens on a fitting bore's crests, the SVG, PDF,
DXF and DWG writers);
`core/model-tests/drawing-views` (`line_widths_4683_tests`: ASME Y14.2 and
Custom on every pen, undo, refusals, the file).

**Extension Line Gap.** `edit_drawing` takes `extension_gap`: how far
every extension line stands off what it starts from, paper mm, 0 to 10
(`null`: 1; outside the range refused with `an extension line's gap is 0
to 10 mm`). It is stored in the drawing's `defaults` (left out while
unset) and listed by the `drawing` query as `extension_gap` (`null` while
unset). One undo step, as the other Drawing settings. Where it applies:
[Linear and ordinate dimensions](#linear-and-ordinate-dimensions)
(`DrawingDefaults::extension_gap`, `EXTENSION_GAP`, `MAX_EXTENSION_GAP`).

**Fractional lengths.** `edit_drawing` takes `length_display`: `decimal`
(the default, left out of the file), `fractional_inches` (`122 1/2"`) or
`feet_inches` (`10' 2 1/2"`), for every sheet whose Units are `in` or `ft`
(`drawing::Units::for_drawing`; a metric sheet stays decimal), and
`fraction_precision`: 2, 4, 8, 16, 32 or 64; `null` (and left out) is 64,
as the design's display (another number refused: `a fraction precision is
1/2, 1/4, 1/8, 1/16, 1/32 or 1/64 inch`). The `drawing` query answers both
(`fraction_precision` always a number); one undo step `Edit <drawing>`.
The formatter `mitcad_model::fractional_length_text(millimetres, display,
precision)` (`core/model/src/document/length_display.rs`) rounds to
1/`precision` inch (`FRACTION_PRECISIONS`) with the rules of the
application's `fractionalLengthText`: the fraction in lowest terms, feet
from a whole foot up (`1' 0"` for 11.999 in), the sign in front, `0"` for
what rounds to nothing; None for `decimal`. Every drawing text that writes
a length uses it: dimension values (linear, radius, diameter, ordinate,
arc length), Limits sizes, hole callouts and hole tables
(`drawing::Units::length`), and through them the sheet, print and every
export. A dimension's own display and alternate units: [A dimension's
value](#a-dimensions-value). Tests: the model's `length_display` unit
tests (the application's `fractionalTests` cases at 1/64, each precision,
signs, zero, the carry over an inch and a foot);
`core/model-tests/drawing/src/fractional_inches_5022_tests.rs` (the
settings saved and undone, the sheet and the PDF, DXF and DWG, a
dimension's own unit and alternate units, the scales chosen and typed).

**Thread Symbols.** A view's flag `thread_symbols`
(`DrawingView::thread_symbols`, on when left out of the design file and
written only where it is off): on, the view draws its threads by ISO 6410
(`convention::with_threads_noted` in `evaluate_views`); off, the
convention is not applied, so the view keeps the kernel's lines: a
cosmetic thread's bore or shaft with its own outline, a modelled thread's
projected geometry. A cross-section and a Flat Pattern's blank never take
the convention. The threads' data (the `threads` query, dimensions and
Hole Callout on a thread, hole tables) does not depend on it, and no
warning of a thread whose face does not fit it comes from a view with the
flag off. `add_drawing_view` takes `thread_symbols` (bool); left out, a
new view starts with it off when it is isometric
(`DrawingSheet::isometric`: a base view along an isometric direction, a
view projected at a corner, a detail of one) or shaded
(`DrawingSheet::style`, its own or its parent's), on otherwise
(`DrawingSheet::thread_symbols_at_start`); it is worked out once, when the
view is added: a later style, orientation or parent edit leaves it as it
is. `edit_drawing_view` takes `thread_symbols` (bool): the view's own, its
parent, children and other views keep theirs; one undo step as any view
edit; refused for a linked view and a cut sheet's part as their other view
fields are. The `drawing` query lists each view's `thread_symbols`, and
for a drawn view `threaded`: whether it sees a thread its symbols draw
(one of its bodies' threads, not in a cross-section or a Flat Pattern's
blank), on or off; the view's panel offers the setting only then. An
export without a drawing (`export_drawing` with `options`) lays its views
out with it on. File › Print and the PDF, SVG, DXF and DWG exports draw
each view as the sheet does (`draw_sheet`). A cosmetic thread on a face
that does not fit it draws no thread and warns with both diameters ([A
thread whose face does not fit it, in a drawing
view](holes-machine-elements.md#a-thread-whose-face-does-not-fit-it)).

## Drawn rectangles edited as one

A rectangle drawn with `add_drawing_annotation` `"type": "rectangle"`
(four `line`s, ids from the next free one on, in one undo step) ties its
four lines: each line's file form and `drawing` query entry carries
`"rectangle": <id>`, the id of its first side (the command's
`annotation`). The sides, in the order of their ids, run around from the
first corner, each starting where the one before ends. Lines drawn
alone, and four lines stored without the tie (a file that has none), have
no `rectangle` (left out of the file), and stay separate lines.

## A table's header place and style

A hole table's, a parts list's and a bend table's settings (`table` of
`add_drawing_annotation` and `edit_drawing_annotation`, beside
`column_formats` and `row_height`, [A table's columns and
rows](#a-tables-columns-and-rows)) take where the header row lies and how
the column headers are lettered, kept in the annotation's `table`, saved
with the drawing and given back in the `drawing` query's entry (`table`):

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 7,
 "table": {"header_row": "bottom",
           "header_style": {"bold": true, "underline": true}}}
```

- **`header_row`**: `top` (the default, left out when saved) or
  `bottom`. On top the table hangs from its `place`, its upper left
  corner (its title's), as before. At the bottom the header is the
  table's lowest row and the body rows stand above it in their order,
  item 1 right over the header; `place` is the grid's lower left corner,
  so rows added grow the table upward and its bottom edge stays put (a
  bill of materials on a title block). The title stays above the top row.
  An edit that puts the header row on the other side moves `place` so
  that the grid's lower left corner stays where the sheet draws it
  (`tables::place_keeping_corner`, with the grid of the sheet as it is
  drawn before the edit; a table that cannot be drawn keeps its place);
  `at` or `move` in the same edit place it after that. A table added
  with `bottom` is placed by `at` as its lower left corner.

- **`header_style`**: `bold`, `italic`, `underline` (each false by
  default and left out; all false: left out as a whole), for every header
  cell of the table. What is given changes (`{"bold": true}` keeps the
  others); another key is refused.

- **Drawn.** The headers' texts carry their face on the sheet
  (`sheet::Item::Text`'s `face`, `TextFace`; the `drawing` query's text
  items `bold` and `italic` when set, their `width` the bold letters'):
  Helvetica-Bold's advances measure a bold header (`text_width_in`), so
  an Auto column fits it and a column of its own wraps it at its bold
  width; `check_fit`'s least width (a `W` and the padding) is the same in
  both. An underlined header has a thin line under each of its lines, as
  wide as its letters and aligned with them (a tenth of an em under the
  baseline), so every writer keeps it.

- **Exports.** SVG: `font-weight="bold"`, `font-style="italic"`. PDF:
  the standard Helvetica-Bold (`/F5`), Helvetica-Oblique (`/F6`) and
  Helvetica-BoldOblique (`/F7`) beside `/F1`, named only when used; a
  bold text's East Asian letters are filled and outlined (their fonts have
  no bold face every reader has), italic ones stay upright. DXF and DWG:
  a text style per face, `Bold` (`arialbd.ttf`), `Italic` (`ariali.ttf`),
  `BoldItalic` (`arialbi.ttf`), listed only when used
  (`mitcad_dxf::TextStyle::of_text`, `Text::face`); a full-width text
  keeps its script's style.

- **Unchanged** without the keys: the header on top, `place` the upper
  left corner, regular header texts; a design saved without them reads
  and writes the same.

## A drawing table without a title

The `drawing` query's entry of a table gives `shown_title` (the title
the sheet draws, empty when it has none) and `default_title` (the
table's own); the table's panel shows `shown_title` in its Title field.

## Linear dimensions aligned to an edge

- The `drawing` query lists `along` and `reference` with the annotation's
  other fields. Files without them read as before; the reference edge
  follows occurrence paths, renamed bodies, copied sheets and designs as
  the picks do (`ViewAnnotation::all_picks_mut`).

## Text styles and custom tables on drawings

How it is drawn: **Bold** and **Italic** are the font's faces. The
`drawing` query's text items carry `"bold": true` and `"italic": true`
(left out when regular) and their `width` measured in that face
(Helvetica Bold's widths for bold; italic is as wide as upright); the
PDF writes the Latin runs in Helvetica-Bold, Helvetica-Oblique or
Helvetica-BoldOblique (`/F5`, `/F6`, `/F7`, added only when used), the
SVG `font-weight="bold"` and `font-style="italic"`, the DXF and the DWG
a text style of the face (`Bold`: `arialbd.ttf`, `Italic`: `ariali.ttf`,
`BoldItalic`: `arialbi.ttf`; a text with Hangul, kana or ideographs keeps
its script's style). **Underline** is a thin line (`thin` pen) under each
line of the text, Helvetica's underline position (0.1 em) below its
baseline, as long as the text is wide in its face: a line item of the
text's group, so the sheet, the print and every export draw the same
line. A note's shoulder is as long as its lines in their face. These are
the faces and the underline a table's `header_style` draws ([A table's
header place and style](#a-tables-header-place-and-style)); a bold
text's East Asian letters are outlined in the PDF as a header's are.

Laid out (`custom-table` group, `A<id>`): its border and its cells' lines
in the drawing's thin line; each cell's lines stacked as a note's (1.6
times the text height apart), their block in the middle of the row,
1.5 mm off the cell's left or right edge or in its middle; a text keeps
the table's text height and runs over a cell too narrow for it until its
column is widened. The `drawing` query's entry has `type`
`custom_table`, the stored `table`, `label` (its first texts), `columns`
(the column indices as texts) and `grid` (`x`: the columns' borders left
to right, `y`: the rows' borders top to bottom, `top`, `bottom`), which a
drag of a column's or a row's border takes.

## Pages of the Notebook on drawings

The `drawing` query's entry has `type` `notebook_page`, `label`, `box` (the
frame) and `notebook_page` with `page`, `section`, `size`, `name` and the
page's `headings`. Pasted into another design a page is refused, since that
design has another Notebook; a drawing copied there keeps the frame with a
warning.

## A dimension's hidden end

- The `drawing` query's entry of such a dimension gives `end_names`: its
  first and its second end as the sheet shows them, `top` and `bottom` on
  an upright line, `left` and `right` on a level one (within about a
  tenth of a degree), else `first` and `second`; the application's Ends
  choice names them so.

## A long table split into blocks

A hole table's, a parts list's and a bend table's settings (`table` of
`add_drawing_annotation` and `edit_drawing_annotation`, beside
`header_row` and `header_style`) take how a long table is split into
**blocks** drawn side by side, kept in the annotation's
`table`, saved with the drawing and given back in the `drawing` query's
entry (`table`):

```json
{"cmd": "edit_drawing_annotation", "drawing": "D1", "annotation": 7,
 "table": {"split_rows": 50, "repeat_header": true, "split_side": "left",
           "split_gap": 0}}
```

- **`split_rows`**: after this many body rows the table continues in a
  new block; a whole number, 1 or more. Left out (or set to `null`): not
  split, one block. A table whose body rows fit in one block is drawn as
  one that is not split.

- **`repeat_header`**: whether every block has the header row: `true` by
  default (left out when saved); `false`: only the first block has it.

- **`split_side`**: `left` (the default, left out when saved: a table
  docked at the sheet's right side) or `right`: the side each next block
  goes, from the block before it.

- **`split_gap`**: the gap between the blocks, mm on the paper, from 0 to
  1500; 0 by default (left out when saved; `null` sets it back): the
  blocks share their border line.

- **Drawn.** The grid is worked out once over all the rows, so every
  block has the same column widths (a column's Auto width fits its
  widest cell in any block) and each row keeps its height. The body rows
  are cut into blocks of `split_rows`, the last one holding what is left;
  each block is a grid of its own with its header row when
  `repeat_header` is on (the first block always). The first block stays
  at `place`; each next one goes beside the one before it to
  `split_side`, `split_gap` apart. With `header_row` `top` every block
  hangs from the first block's top; with `bottom` every block stands on
  its bottom line, its rows growing upward. The title is drawn once, over
  the first block. The item numbers, the sort, the balloons and the Build
  tab's bill of materials do not change: blocks only lay out the same
  rows. The sheet, File › Export Drawing's PDF, SVG and DXF draw the same
  group.

- **Entry.** The `drawing` query's `grid` stays the first block's (`x`,
  `top`, `bottom`); a table drawn in more than one block also gives
  `grid.blocks`, each block's `x`, `top` and `bottom`, the first block's
  first, so that the sheet can drag a column's border in any block (the
  width is the column's in every block). An edit of `header_row` keeps
  the first block's lower left corner (`tables::place_keeping_corner`).

- **Checked.** `split_rows` of 0 and a gap that is negative, over 1500
  mm or not a number are refused in words. Without the keys the table is
  drawn exactly as before, and a design saved without them reads and
  writes the same.

## Docked tables

- **The table's box** is what the sheet draws of it on the sheet, its
  title and its grid, at its current size (`table_dock::table_box`; a
  hole table's tags and origin on its view are left out). The `drawing`
  query's entry gives it as `table_box` (`[[x, y], [x, y]]`, sheet mm).

## Annotations of what is drawn on the sheet

**Following.** The annotation is laid out from its items each time: a
line's ends moved, a rectangle's corner dragged or a circle's radius
changed change it. Deleting an item deletes the annotations that pick
it; copying annotations without the items they pick is refused; a
copied sheet or pasted items carry them with fresh ids. The sheet's
entry in the `drawing` query lists it with `"view": null`, its `drawn`
picks, `value`, `label` and `box`; an item gone leaves it `broken` with
the error in words.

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

| Command | Fields | Result |
|---|---|---|
| `save_drawing_table_format` | `drawing`, `annotation` (a Bill of Materials, a Hole Table, a Bend Table, an Inspection Table or a Parameter Table) | `drawing`, `sheet`, `type`, `format`; the table's format kept for its kind in its sheet's copy of its template (a sheet of the simple title block takes a copy of the ISO template first, as `edit_drawing_title_block` does), replacing the kind's format; undo step `Save table format to template of Sheet1 of Drawing1` |
| `apply_drawing_table_format` | `drawing`, `annotation` | `drawing`, `annotation`; the table takes the template's format for its kind, every setting and its letters' height (a column format the template lacks cleared), its rows from its own view; it keeps its place, its header row put on the other side keeping its grid's lower left corner as Header Row does, and is docked only when the format is; undo step `Apply template format to Bill of Materials 3 of Drawing1`. Refused when the sheet's template keeps no format for its kind ("the sheet's template keeps no format for a Bill of Materials: …") |

- **The template.** `save_drawing_template` writes the formats with the
  rest of the sheet's template; `drawing_templates` lists them; a
  template chosen in `add_drawing`, `add_drawing_sheet` or
  `edit_drawing_sheet` brings them. The `drawing` query's sheet
  `template` gives `table_formats` (`{}` for none).
  `edit_drawing_title_block` takes `table_formats`, replacing them (`{}`
  for none), as they are when left out.

## Notes on sheet geometry, snapping drags

- The sheet's entry in the `drawing` query lists it with `"view": null`,
  its `drawn` pick, `text` and `label`.

## Drawing sketches

The `drawing_sketch` query answers its curves (`"id"`, the sheet
geometry, `"width"`, `"pattern"`, `"construction"`, `"reference"`,
`"hidden"`; projected curves are the `"reference"` ones), points, constraints, dimensions (`"value"`,
`"driven"`, `"measured"`), hatches, the view's `map`, whether it shows
the 2D drafting (`model_space`), the degrees of freedom left (`dof`) and
`warnings`. The view's row in `drawing` and the
Drawings panel rows list its sketches.

## Leaders and offsets between a sheet's views

A link whose view or item is gone, hidden, or outside what its view
shows, is kept and said to be lost (`drawing_links`, the `drawing`
query's sheet warnings): nothing moves and no other item is taken. An
offset that cannot hold (its view kept in line with its parent along
that axis, or offsets that contradict one another) is said so too.

### Leaders and offsets between a sheet's views > `add_drawing_link`

- One undo step, `Add Linked Leader` or `Add Offset`; the view moved by
  the offset with it. Answer: `drawing`, `sheet`, `link` (its id, the
  drawing's own, apart from its annotations' and views') and `entry` (as
  `drawing_links` lists it).

### Leaders and offsets between a sheet's views > `delete_drawing_link`

Removes it; the views stay where they are. One undo step, `Delete
Linked Leader` or `Delete Offset`. Answer: `drawing`, `sheet`,
`deleted`.

## Inspection balloons and tables

| Command | Fields | Result |
|---|---|---|
| `add_inspection_balloons` | `drawing`, `annotations` (ids, on any of the drawing's sheets) | `drawing`, `balloons` (each `annotation`, `item`, `of`, `sheet`): a balloon beside each annotation on its own sheet, numbered on in the order given. One that has a balloon keeps it; refused when all of them have. One undo step |
| `renumber_inspection_balloons` | `drawing` | `drawing`, `renumbered` (how many numbers changed), `removed` (the balloons and fiducials taken away): the balloons whose annotation was deleted go with their fiducials, the others are numbered from 1 without gaps in their order. One undo step; none when nothing changes |
| `add_fiducial` | `drawing`, `sheet` (0), `item` (an inspection item's number), `at`, `view` (optional: the view it moves with) | `drawing`, `annotation` |
| `add_inspection_table` | `drawing`, `sheet` (0), `at` (its upper left corner), `table` (settings, as [every table's](#tables-on-drawing-views)), `own_columns`, `sign_off` (true) | `drawing`, `annotation`; it starts with the format its sheet's template keeps for inspection tables |

**The `drawing` query** lists them among the drawn sheet's annotations with
`view` null: `inspection_balloon` (`item`, `of`, `offset`, `cells`),
`fiducial` (`item`, `balloon`, `at`, `on_view`) and `inspection_table`
(`columns`, `available`, `own_columns`, `sign_off`, `cells`, `items`: each
row's `item`, `balloon`, `sheet`, `broken` and `box`; `typed_cells`: the
cells that take a text, each `balloon`, `item`, `column`, `text` and `box`).
The drawing's `inspection` lists its items over all sheets: `item`,
`balloon`, `sheet`, `of`, `name`, and `lost` when the annotation is gone.

## Centered dimension text on the grid

`edit_drawing` takes `center_dimension_text` (a boolean, false when a
drawing has none; the `drawing` query answers it): the drawing's Center
Dimension Text. It acts only while `snap_grid` is on too, on `linear`
dimensions, whatever their direction, on a view (its view's grid) or of
what is drawn on the sheet (the sheet's grid):

- the text stays in the middle between the extension lines (no
  `text_offset`);

- the middle of the dimension line goes to where the way it moves out
  along (square to the dimension, through the middle of its picks) crosses
  the grid's line nearest the click or the drop: a horizontal dimension's
  line lies on a grid row, a vertical one's on a column, a slanted one's
  middle on a row when it runs nearer horizontal, else on a column.
  Dimensions over the same middle, one outside the other, are then evenly
  spaced. Along its line the middle is the picks' own, so that it is a grid
  point only where that way passes through one.

## Parameter tables on drawings

The `drawing` query lists it with `view` null, `parameter_table` (`rows`,
`parameters`), `table`, `columns`, `available` (each `column`, `header`,
`default_header`), `sort`, `rows` (how many), `cells` (a row each),
`shown_title`, `default_title`, `grid`, `table_box` and `box`; its `label`
is its rows, `no parameters` for none. A sheet template's `table_formats`
keeps its look as `parameter_table` ([Table formats kept in the sheet
template](#table-formats-kept-in-the-sheet-template)); which parameters are
listed stays each table's own.

#### Import and export > Export Drawing Pack > Writing a design's pack items: export_pack_items

**`export_pack_items`**: writes items of one design. The request:
`items` (each with `kind`, `path`, the fields of its kind and `replace`),
`title` (the design's file name: a drawing's title where it has none, as
its single export gives it), `colors` (the 3MF parts' colours by body
uid, the view's, as File › Export… gives them; filtered to the item's
bodies), `schema` (STEP, `ap214` default), `unit` (STEP, `mm` default),
`refinement` (3MF, `medium` default), `units` (DXF; the design's when
left out), `folds` (a Flat Pattern laid flat by triangulation: its fold
lines too; default false). Each item runs the command its single export
runs:

| `kind` | Command |
|---|---|
| `step` | `export` with `format: step`, `schema`, `unit` and the item's `bodies` |
| `3mf` | `export` with `format: 3mf`, `refinement`, `colors` and `bodies` |
| `drawing` | `export_drawing` of the kept `drawing` as `pdf` with `title` |
| `face_dxf` | `export_face_dxf` of `body`, `face` and `occurrence`, in `units` |
| `flat_dxf` | `export_flat_pattern_dxf` of `body` with `folds`, in `units` |

## A quote package for a service

**The answer:** `path`, `size` (bytes) and `files`, each with its `name` in
the Zip and its `kind`: `step` and `flat_pattern` with `body`, `drawing`
with `drawing` (uid) and, for a sheet written alone, `sheet` (index).

## Cut sheets

| Command | Fields | Result |
|---|---|---|
| `add_cut_sheet` | `component` (uid or name; the root when left out), `name` (the next free `CutSheet<n>`), `width`, `height` (the material; 600 × 300 mm), `grain` (`width`, the default, or `height`: which way the material's grain runs), `offcut` (`{"sketch", "region"}`: a closed sketch profile the sheet is cut from; `width` and `height` are then the further sheets'), `bodies` (parts to start with, below), `count` (1), `flat` (the bodies' Flat Patterns, [below](#flat-pattern-parts-marks-and-tears)), `kerf` (0 to 10 mm, 0 for none; null or left out: From Rules, [below](#kerf-compensation-on-cut-sheets)), `nest` (place the parts by [`nest_cut_sheet`](sheet-metal.md#nest_cut_sheet)'s nesting, those that do not fit on further cut sheets), `gap`, `edge` and `sheets` (as `nest_cut_sheet`'s), `cutting` (the plasma torch's settings, each field left out its default) | `drawing`, `name`, `component`, `parts` (their ids), `sheets` (as `nest_cut_sheet`'s), `warnings`; undo step `Add CutSheet1` |
| `edit_cut_sheet` | `drawing`, `name`, `width`, `height`, `grain`, `offcut` (null: a whole sheet), `kerf` (0: none; null: From Rules), `cutting` (the torch's settings that change; the others stay) | undo step `Rename CutSheet1` or `Edit CutSheet1` |
| `add_cut_sheet_parts` | `drawing`, `bodies`, `face` (a planar face of the one body given; its largest when left out), `count` (1 to 1000), `at` (where the first one's middle goes; each in a free place of the sheet when left out, the highest, then leftmost, 5 mm between the cuts, beside the sheet when none is left), `flat`, `marks` | `parts`, `warnings`; undo step `Add component 3 to CutSheet1` or `Add 4 components to CutSheet1` |
| `edit_cut_sheet_part` | `drawing`, `part`, `place` or `move` (`[dx, dy]`), `rotation` (degrees) or `turn` (degrees more: 90 a quarter turn left, -90 right), `face` (null: the largest), `marks` (in place of the part's), `grain` (`length`, `width` or `free`; null: a BUILD panel's own, else free) | undo step `Move component 3 of CutSheet1`, `Turn component 3 of CutSheet1` or `Edit component 3 of CutSheet1` |
| `delete_cut_sheet_parts` | `drawing`, `parts` (ids) | `deleted`; undo step `Delete component 3 of CutSheet1` or `Delete 2 components of CutSheet1` |
| `export_cut_sheet` | `drawing`, `path`, `format` (`dxf` or `svg`; from the extension when left out), `labels` (false), `units` (a DXF file's length unit; the design's when left out, [DXF units](import-export.md#the-length-unit-of-dxf-files)) | `path`, `format`, `parts` (written), `outer`, `inner` (loops written), `labels`, `width`, `height`, `units` (a DXF file's unit; null for SVG), `bends`, `kerf`, `kerf_from_rules`, `kerf_notes`, `warnings` |
| `post_cut_sheet` | `drawing`, `path`, `cutting` and `kerf` in place of the cut sheet's (nothing kept) | the `cut_sheet_cutting` answer without the paths, with `path` and `lines`; writes the plasma program ([below](#cutting-a-cut-sheet-with-a-plasma-torch)); no undo step |

| Query | Fields | Result |
|---|---|---|
| `cut_sheet` | `drawing`, `geometry` (true) | the cut sheet and its parts ([below](#the-cut_sheet-query)) |
| `cut_sheet_cutting` | `drawing`, `cutting` and `kerf` to try in place of the cut sheet's (nothing kept), `geometry` (true) | the plasma torch's cutting paths and what keeps the sheet from being cut ([below](#cutting-a-cut-sheet-with-a-plasma-torch)) |

### Cut sheets > Cut sheet parts

The generic drawing commands work on a cut sheet's parts as on views:
`edit_drawing_view` with `place`, `move` or `rotation` (any other field
is refused), `delete_drawing_view`, `edit_drawing` (its name),
`delete_drawing`; `add_drawing_view` is refused. `export_drawing` with
the cut sheet as `drawing` writes it as `export_cut_sheet` does, without
labels.

### Cut sheets > The `cut_sheet` query

`cut_sheet` (`drawing`, `geometry` (true)) gives `drawing`, `name`,
`component`, `component_name`, `kind`, `width`, `height` (of the material,
an offcut's box), `warnings`, `kerf`, `kerf_from_rules` and `kerf_notes`
([above](#kerf-compensation-on-cut-sheets)), `grain`, `offcut` and
`sheet_size` (with an offcut: the further sheets' size), `spacing` and
`edge` (as it was asked to be nested; left out when never given),
`expressions` (the lengths of `width`, `height`, `kerf`, `spacing` and
`edge` that are expressions, as typed), `used` (how much of the material
the parts cover, 0 to 1), `nested` (whether it is known what the layout was
nested with), `out_of_date` (why it is out of date, in words;
[below](#a-cut-sheets-lengths)), `counts` (each body, occurrence and face once: `body`, `name`, `face`,
`occurrence`, `count`, `parts`) and `parts`: `id`, `body`, `body_name`,
`occurrence`, `face` (the face it is seen along), `own_face` (chosen
rather than the largest), `faces` (the body's planar faces with their
`area`, mm²), `place`, `rotation`, `grain`, `kerf` (mm) and `size` (its outline's box
before it is turned), `box` (on the sheet; a 30 mm box about its place when it is not
worked out), `outer` and `inner` (its loops), `missing`, `error`,
`off_sheet`, `overlaps` (the parts it overlaps), a flat part's `flat` and
`bends` (their count), and with `geometry`:

- `loops` on the sheet: `{"outer", "pieces"}`, the pieces end to end with
  the material on their left (outer boundaries counter-clockwise, inner
  loops clockwise): `{"line": [a, b]}`, `{"arc": {"center", "radius",
  "start", "sweep"}}` (radians; a positive sweep counter-clockwise, a
  whole circle ±2 pi), `{"polyline": points}`, `{"spline": {"degree",
  "knots", "poles", "weights"}}` (from the piece's start to its end;
  `weights` empty when not rational);

- `splines`: the B-splines of its outline on the sheet, as the pieces'
  `spline`;

- a flat part's `bend_lines` (`[{"line": [a, b], "up"}]` on the sheet);

- `cut_lines` (`[{"line": [a, b], "length"}]` on the sheet: a kerf bend's
  slits, the tears and straight Cut marks).

The `drawing` query of a cut sheet draws it for the application: its
`kind` (`cut_sheet`), one sheet of the material's `width` and `height`
whose `views` are the parts (`type` `part`, `id`, `place`, `rotation`,
`label` (the body's name), `box`, `broken` and `error` when it is not
worked out, and the query's fields of a part), its `warnings`, the
material's, the kerf's and the nesting's fields of the `cut_sheet` query,
the torch's settings as `cutting`, and with `geometry` its `groups`: a
`view` group `part-<id>` of each part's outline (pen `thick`) and a
`view-label` group of its name. With `cutting_paths` (false) it adds the
[cutting paths](#cutting-a-cut-sheet-with-a-plasma-torch).

### Cut sheets > A cut sheet's lengths

Nothing moves by itself. A nested cut sheet keeps what it was nested with
(`nested` in the file: the material's box, the spacing, the edge clearance,
each part's size and kerf), and `out_of_date` says what is another size
since: `The sheet's size has changed since its components were nested.`,
`The spacing has changed since the components were nested.`, `A component
has another size than when it was nested.`, `The kerf has changed since the
components were nested.` `nest_cut_sheet` with the `drawing` alone nests it
again with its lengths as they are now. An older layout
was kept without this: `nested` is false and it is never out of date until
it is nested again.

### Cut sheets > Cutting a cut sheet with a plasma torch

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

The answer: `drawing`, `name`, `ready` (no problem), `problems`
(`{"message", "parts"}`: what keeps the sheet from being cut, in words
without names, ids or coordinates, and the parts it concerns), `process`
(`plasma`), `controller` (`grbl 1.1`), `settings`, `kerf`,
`kerf_from_rules` and `kerf_notes` ([kerf compensation](#kerf-compensation-on-cut-sheets)), `cuts`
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
| `A component has a Tear bend relief's slits, which a plasma torch cannot cut: export the cut sheet as DXF for a laser instead, or choose a Rectangular or Round relief.` | a Flat Pattern part with a Tear bend relief |
| `No kerf is set in the Sheet Rules of a component: …`, `A component has no Sheet Rules to take the kerf from: …` | From Rules, and the rules give none ([kerf compensation](#kerf-compensation-on-cut-sheets)) |
| `The cut sheet has no component to cut: …` | no part |
| the settings' refusals | settings out of range |

The `drawing` query takes `cutting_paths` (false): a cut sheet's answer
then has `cutting_paths` (the query's answer without the paths) and,
with `geometry`, a group of class `cut-path` (id `cut-paths`) over the
parts: each move across from the work zero, between loops and back as a
`hidden` line, each lead-in and loop `thin`, each pierce point a circle
of 0.6 mm with its place in the order beside it.

## Tear slits in Flat Pattern views

A Flat Pattern drawing view leaves out the projected edges of each slit's
notch, visible and hidden: an edge all inside the slit (its bottom, its
shorter side, the thickness's edges seen end on) and the part of a side
that runs on past the mouth between the mouth and the bottom
(`drawing_flat::with_tears`, within 0.000001 mm of the slit's band). The
tear's line is drawn in their place as a visible edge, cut by a detail's
circle and breaks as the view's edges are. The `drawing` query's
`flat_pattern` adds `tears` (`[{"line": [a, b], "length"}]`, its ends on
the sheet, its length in model mm). Only a notch the clearance wide is a
tear (`flat_tears::notches`); other reliefs are drawn as their edges are.

### Materials > Material targets

A Material pick on such a component is the bodies' `set_body_material`
commands as one undo step (the application's `merge_undo`); Undo brings
back every earlier assignment and binding. The component's default stays
as it was. A drawing of the component names the materials of the bodies
its views show in the MATERIAL field and `{material}` (`drawing`'s title
fields), so it follows the pick without retyping; a `Material` property
stays the field's override.

## Material and process notes

A pick whose body is gone makes it broken (`a pick is not there: …`), as
any annotation. Its `drawing` is a note's; on a face its leader ends in a
dot.

## Notebook

| Query | Fields | Result |
|---|---|---|
| `notebook` | `component` (optional) | `pages` (each with `id`, `name`, `component`, `folder`, its `open`, `to_check` and `done` to-dos and its `pin`; `todos_page` for the To-dos page), `folders`, `places` (the Named Places, each with the `target` behind the name), `files` (`id`, `name`, `bytes`, `picture`, `program`), `todos` (the `page` and `line` of each), `component_todos`, `hidden_pins` |
| `notebook_page` | `id`; `text` (optional: the page as it would be with it, and with the `links` given as `edit_page` takes them); `editor` (the application's: `text` without the to-dos' markers, and `editor` in place of `blocks` and `pieces`) | the page with its `text`, `properties`, `blocks` (how it is shown), its `headings`, `links` (each with its `line`, its `column` and its `state`: `found`, `value`, `several`, `missing` or `broken`), `todos` and `pieces` |
| `link_items` | `text`, `component`, `at` (what is at that spot), `limit` | `items`, each with its `target` and the `link` to write; `total` |
| `notebook_search` | `text`, `limit` | `found`: `page`, `line`, `text` |
| `notebook_file` | `name` | its `data` in base64, `picture`, `program` |
| `notebook_pieces` | `drawing` (optional: only what this drawing's sheets show) | the `pieces` of every page, and the `files` |
| `linked_notebook` | `component` (a linked design) | `path`, and the `pages` of that design as its file has them, to be read only; MCP refuses it |

### Project and Design Instructions > AI assistant content: what an assistant may read

Instructions, comments, replies, resolutions, comment images and the
Notebook's pages and files are text and pictures from whoever wrote the design or the project, and may hold
indirect prompt injections. MitCad discloses none of it to an assistant
(external MCP clients, the integrated chat, the headless server) until
the user approved that exact content on this computer
(`core/mcp/src/agent_content.rs`):

- **Checked at delivery**: `mitcad://comments`, the `comments`,
  `design_instructions` and `agent_instructions` queries,
  `comment_attachment` (by id), `notebook`, `notebook_page`,
  `notebook_pieces`, `notebook_search`, `notebook_file`, the pages on a
  `drawing`, `mitcad://project/instructions`, the
  chat's attached comments and every subscriber notification follow the
  approvals as they are when the answer is sent, so an answer asked
  before a revocation is withheld when it arrives.

#### 2D drafting > Model space and paper spaces > `drafting_add`

- `drawing`: by id or name. `sheet` (from 0): that sheet's paper space;
  left out, the model space.

- Answer: `drawing`, `handles` (in the order given).

#### 2D drafting > Model space and paper spaces > `drafting_modify`

- Answer: `drawing`, `handles`.

#### 2D drafting > Model space and paper spaces > `drafting_erase`

- One undo step; refused, with nothing erased, for a handle the space
  lacks. Answer: `drawing`, `erased`.

#### 2D drafting > Model space and paper spaces > `drafting_pick`

- `beside_items` (default false): only what a click on a sheet with no
  command running selects as drafting, such as a placed symbol: not a
  line, an arc, a circle or a text the sheet lists as an item of its own
  (`drawing`'s annotations), nor a view's frame, nor what cannot be
  selected.

#### 2D drafting > Drawing units and header variables > `drafting_units`

- Answer: `drawing`, `units`.

#### 2D drafting > The command line as a JSON command > `drafting_command_line`

- `drawing`: by id or name. `sheet` (from 0): a command typed now starts
  in that sheet's paper space; left out, in the drawing's model space. A
  running command goes on in the space it started in.

- Answer: the response of "The command line" (`command`, `outer`,
  `prompt`, `message`, `ended`) with `drawing` and, when a command ended
  having changed the drawing, `undo`, the label of its step.

#### 2D drafting > Snaps and tracking > `drafting_snap_settings`

- `drawing`: by id or name. Each field given replaces the drawing's:
  `object_snaps` (the running snaps on or off), `running` (the snap
  names above), `tracking`, `polar`, `polar_angle` (radians, above 0 and
  at most a turn), `ortho`, `grid_snap`, `grid` (`[x, y]`, above 0).
  Defaults: object snaps on with `endpoint`, `center`, `intersection`,
  `extension` and `origin`; a drawing saved with settings of its own
  keeps its running list; tracking and polar on at 90°; ortho and grid snap
  off; grid 10 by 10.

- Answer: `drawing`, `snaps` (all the settings). The `drawing` query
  gives them too, as `drafting_snaps` (the defaults for a drawing without
  drafting).

#### 2D drafting > Snaps and tracking > `drafting_snap`

- `drawing`; `sheet` (from 0): that sheet's paper space, left out the
  model space; `at`: the pointer in the space's unit; `aperture`: how far
  an object snap reaches, in the space's unit (the view: 10 pixels).

#### 2D drafting > Layers, line types and the Properties palette > `drafting_add_layer`

- One undo step, `Add layer Walls to Drawing1`. Answer: `drawing`,
  `layer` (its handle), `name`.

#### 2D drafting > Layers, line types and the Properties palette > `drafting_edit_layer`

- One undo step, `Edit layer Walls of Drawing1`. Answer: `drawing`,
  `layer`.

#### 2D drafting > Layers, line types and the Properties palette > `drafting_current_layer`

- The layer by name or handle, or an entity's layer (Make Layer of
  Selection Current; of `sheet`'s paper space, else the model space).
  Refused for a frozen layer. Answer: `drawing`, `layer`.

#### 2D drafting > Layers, line types and the Properties palette > `drafting_isolate_layers`

- The layers given and those of the entities given are turned on and
  thawed, every other layer off; the current layer becomes the first of
  them unless it is one. A second isolation keeps the first one's states.
  Answer: `drawing`, `layers` (handles).

#### 2D drafting > Layers, line types and the Properties palette > `drafting_layer_previous`

- Gives the layers back their states (on, frozen, locked, plot, color,
  line type, line weight) and the current layer as they were before the
  last change of states; names and new layers stay. Answer: `drawing`,
  `previous` (how many more steps back there are).

#### 2D drafting > Layers, line types and the Properties palette > `drafting_match_layer`

- Layer Match: the entities onto a `layer` (by name or handle) or onto
  another `entity`'s layer, of `sheet`'s paper space or the model space.
  Answer: `drawing`, `layer`, `handles`.

#### 2D drafting > Layers, line types and the Properties palette > `drafting_load_linetype`

- Loads line types of the drawing's library by name (the ISO set for a
  metric drawing, the imperial set for inches and feet; `drafting_layers`
  lists those not loaded); one already loaded stays. Answer: `drawing`,
  `linetypes` (handles).

#### 2D drafting > Layers, line types and the Properties palette > `drafting_viewport_layers`

- Freezes and thaws layers (by name or handle) in one model space
  viewport only: its view's `frozen_layers`. Answer: `drawing`, `view`,
  `frozen_layers`.

#### 2D drafting > Layers, line types and the Properties palette > `drafting_set_properties`

- Refused for an entity on a locked layer. One undo step, `Change the
  properties of 2 entities of the model space of Drawing1`. Answer:
  `drawing`, `handles`.

#### 2D drafting > Layers, line types and the Properties palette > `drafting_match_properties`

- `properties` takes the special properties of the command line's Match
  Properties too, copied as it copies them, each only
  between entities of the kinds that have it: `text` (a text's or
  multiline text's style and height; a text's width factor and oblique
  angle from a text), `dimension` (its style and overrides, laid out
  again), `hatch` (pattern, angle, scale and spacing, or the solid or
  gradient fill; its boundary stays), `polyline` (its width), `viewport`
  (its scale and frozen layers; its center and size stay), `table` (its
  style) and `multileader` (its style, leader type, arrow and arrow size,
  landing, dogleg and landing gap). Left out, `properties` is the general
  ones only. One undo step. Answer: `drawing`, `handles`; `not_copied`
  (when there are any) lists the named special properties no entity took,
  because the source or every entity is of a kind without them.

#### 2D drafting > The drafting view > `drafting_view`

- `drawing`: by id or name. `sheet` (from 0) gives that sheet's paper
  space, left out the model space; `sheet` with `view` (a model space
  viewport's id on it) gives the model space as that viewport shows it:
  its window (unless `window` is given), its scale for `$PSLTSCALE` and
  its frozen layers; drawn faded while a block or an external reference
  is edited in place in that sheet's paper space.

- Drawn as the drawing's header has it: dash lengths by `$LTSCALE`, the
  entity's own scale and `$CELTSCALE`, in a viewport by its scale when
  `$PSLTSCALE` is on, in the model space by the annotation scale
  (`$CANNOSCALE`) when `$MSLTSCALE` is on; a pattern finer than the
  pixel drawn as a continuous line; points by `$PDMODE` and `$PDSIZE`;
  line weights only with `$LWDISPLAY`. Colors, line types and line
  weights by layer and by block resolved; block references, dimensions
  (their blocks), hatches (filled, or their pattern lines clipped to
  their boundary and the window; filled too where the lines lie closer
  than a pixel and a half), texts (as runs), construction lines clipped to the
  window. A sheet's own items (the sheet's sketch) are left to the
  `drawing` query.

- Answer: `drawing`, `units` (the drawing's `DrawingUnits`), `style` (a
  key of the header and tables the tiles were drawn with: when it
  changes, every tile is to be asked for again), `chunks` (the tokens of
  the chunks the window meets, in draw order), `tiles` (those not in
  `known`: `token`, `position`, `entities` drawn, `groups` by pen:
  `color` `#rrggbb` or none for the view's ink, `weight` in millimeters
  with `$LWDISPLAY`, `alpha`, `lines` as flat `[x0, y0, x1, y1, …]`
  polylines, `fills` as lists of rings (even-odd), `bands`, the areas
  polylines' widths cover, as lists of overlapping rings (filled by the
  nonzero rule), `dots`, `texts` with `at`,
  `height`, `rotation`, `width`, `text`, and `wipeouts`), `shown`,
  `culled`, `extents` of the whole space; for a viewport `viewport`:
  `window`, `middle`, `place` on the sheet, `scale` (sheet
  millimeters per unit) and `rotation` (the view's turn, degrees
  counter-clockwise): a model point p lies on the sheet at
  `place + (p - middle) * scale`, turned by `rotation` about `place`;
  the tiles are the model space's, not turned; `locked`: whether the
  view's frame `VIEWPORT` has Display Locked, as `drafting_add_viewport`
  and `drafting_edit_viewport` answer it.

The `drawing` query's `"drafting_drawn": true` leaves the lines of model
space viewports out of the sheet's answer (their groups come with no
items and `"drafting": true`): the application draws them from
`drafting_view`, and a model space edit leaves the sheet's answer as it
was.

#### 2D drafting > Selection and grips > `drafting_select`

- `drawing`; `sheet` (from 0): that sheet's paper space, left out the
  model space.

- Answer: `drawing`, `count`, `handles` (the first 1000), `previous`
  (how many), `selecting` (a command asks for a selection on the space
  now); a click's `picked` (or null) and `under` (how many entities are
  under it); a window's `kind` and `found`.

#### 2D drafting > Selection and grips > `drafting_selection`

- `drawing`, `sheet` as above. What is gone or can no longer be selected
  leaves the selection once after each change of the design (the
  selection is walked, not the space).

- Answer: `drawing`, `count`, `handles`, `previous`, `selecting`;
  `grips` (`handle`, `at`, `kind`: `end`, `mid`, `center`, `quadrant`,
  `vertex`, `control`, `insertion`, and a dimension's `definition` and
  `text`) when at most 100 entities are
  selected; with `window` and `pixel`, the `highlight` of the selected
  entities the window shows as `drafting_view` draws them (`lines`,
  `fills`, `bands`, `dots`, `texts`, in one group: the view paints it in
  its selection color; a wide polyline with the line along its middle
  too), how many it `drawn` (at most 10 000) and `more` when
  some were left out.

#### 2D drafting > Texts, multileaders, tables and text styles > `drafting_add_text_style`

- One undo step, `Add text style Notes to Drawing1`. Answer: `drawing`,
  `style` (its handle), `name`.

#### 2D drafting > Texts, multileaders, tables and text styles > `drafting_edit_text_style`

- One undo step, `Edit text style Notes of Drawing1`. Answer: `drawing`,
  `style`.

#### 2D drafting > Blocks > `drafting_define_block`

- `drawing`; `sheet` (from 0): that sheet's paper space, left out the
  model space; `name`: unique in any case, at most 255 letters, none of
  `< > / \ " : ; ? * | , =` and the backquote, not starting with `*`;
  `base`: the point references are placed by; `handles`: the entities,
  taken in their draw order; `originals`: `convert` (the default: a
  reference of the new block at `base` where they were, with the
  attributes' defaults), `keep` (they stay, the block gets copies) or
  `delete`; `description`.

- One undo step, `Define the block Door in Drawing1`. Answer: `drawing`,
  `block` (its handle), `reference` (`convert`'s; else null).

#### 2D drafting > Blocks > `drafting_insert_block`

- On top of the space's draw order. One undo step. Answer: `drawing`,
  `handle`.

#### 2D drafting > Blocks > `drafting_set_attributes`

- The values of a block reference's attributes by tag; refused for a
  tag it does not have or a reference on a locked layer. One undo step.
  Answer: `drawing`, `handle`.

#### 2D drafting > Blocks > `drafting_explode`

- Refused for an entity that is no block reference, a reference on a
  locked layer, or one scaled unequally whose block has shapes it
  cannot keep. One undo step. Answer: `drawing`, `handles` (the new
  entities).

#### 2D drafting > Blocks > `drafting_edit_block`

- One undo step, `Edit the block Door in place`. Answer: `drawing`,
  `editing` (`block`, `paper`, `reference`, `placement` as `[a, b, c, d,
  e, f]` (x' = a x + c y + e, y' = b x + d y + f), `working`: the
  copies' handles, `first_new`: entities from this handle on drawn since
  belong to the block).

#### 2D drafting > Blocks > `drafting_close_block`

- One undo step. Answer: `drawing`, `block`, `saved`.

#### 2D drafting > The command line's clipboard > `drafting_copy`

- `drawing`: by id or name; `sheet` (from 0) its paper space, left out
  the model space. `handles`: the entities to copy, each in that space.
  `base`: the base point; left out, the lower left corner of their
  extents.

- Answer: `drawing`, `clip` (as above) and `left_out`.

#### 2D drafting > The command line's clipboard > `drafting_paste`

- `drawing`, `sheet`: the space pasted into, as `drafting_copy`'s.
  `clip`: a clip. `at`: where its base point goes; left out, at the base
  point itself.

- Answer: `drawing` and `handles`, the pasted entities in draw order.

#### 2D drafting > Annotation scaling > `drafting_annotation_scale`

- Sets `$CANNOSCALE` to a scale of the list, by name or ratio; refused
  for one the list lacks. One undo step. Answer: `drawing`, `scales`,
  `current`, `own_list` (as `drafting_scales`).

#### 2D drafting > Annotation scaling > `drafting_object_scales`

- `sheet` (from 0): that sheet's paper space, else the model space.
  In order: `annotative` true makes the entities annotative at the
  current scale (kinds that cannot be are passed over), false makes
  them not (their default representation stays); `add` adds scales of
  the list; `remove` takes scales (each keeps at least one; when its
  default goes, the next is the default and the entity's fields become
  it); `reset_positions` puts every representation back at the
  default's place. Refused when it asks for no change or names an
  entity not in the space. One undo step. Answer: `drawing`, `changed`,
  `skipped`, `entities` (`handle`, `annotative`, `scales` by name).

#### 2D drafting > Annotation scaling > `drafting_scales`

- `scales` (the list: `name`, `paper`, `drawing`, `factor`), `current`
  (the current annotation scale, the same fields), `own_list` (the
  drawing has a list of its own).

#### 2D drafting > Plotting > `drafting_page_setup`

- Answer: `drawing`, `sheet`, `settings` (`style_table`, `plot_styles`,
  `lineweights`, `scale_lineweights`, `paper` with `name`, `width` and
  `height` or null, `fit`, `quarter_turns`, `page_setup`: the page setup
  it was taken from), `warnings`.

#### 2D drafting > Plotting > `drafting_plot_style_table`

- `path`: a `.ctb` or `.stb` file, compressed as written by other
  programs or as plain text, loaded into the drawing (a table of its
  file name is replaced); refused in words for a file that cannot be
  read as one. `remove`: a table of the drawing's own taken out, by file
  name. One undo step. Answer: `drawing`, `loaded` (`name`, `kind`:
  `color` or `named`, `description`, `styles`, `builtin`), `removed`,
  `tables` (as `drafting_plot_setup`).

#### 2D drafting > Plotting > `drafting_plot_setup`

- `sheet` (from 0): that sheet, else every sheet. Answer: `drawing`,
  `sheets` (each `sheet`, `settings` as `drafting_page_setup` answers
  them, `page`: the paper's `width` and `height` and the `scale` the
  sheet is plotted at), `page_setups` (the file's: `name`, `source`:
  `named` or `layout`, `device`, `paper`, `margins`, `style_table`,
  `plot_styles`, `lineweights`, `scale_lineweights`, `fit`,
  `quarter_turns`), `tables` (the drawing's own, then MitCad's), and
  `color_dependent` (the drawing's plot style mode).

#### 2D drafting > A dimension style's own variables > `drafting_edit_dim_style`

- One undo step, `Edit dimension style Standard of Drawing1`. Answer:
  `drawing`, `style` (its handle), `name`, `variables` (as
  `drafting_dim_styles` gives them), `redrawn` (how many dimensions lost
  their file's block).

#### 2D drafting > Drafting constraints > `drafting_add_constraint`

- One undo step, `Add Aligned constraint to Drawing1`. Answer: `drawing`,
  `constraint` (`handle`, `kind`, `refs`, `dimensional` with `name`,
  `expression`, `value`: drawing unit or radians, `form`), `groups` (as
  `drafting_constraints`).

#### 2D drafting > Sketch interop > `drafting_from_sketch`

- `drawing`, `sheet` (optional): the space, as `drafting_paste` takes it.

- One undo step, `Copy Sketch1 into the model space of Drawing1`.
  Answer: `drawing`, `handles` (the new entities in draw order) and
  `left_out` (curves no entity holds, as a spline whose knots do not fit).

#### 2D drafting > Dynamic blocks and external references > `drafting_detach_xref`

Takes the reference out: its block, every reference of it in the spaces
and the blocks, and the entries it brought that nothing else uses.
Answer: `drawing`, `xref`, `references` (how many went).

#### 2D drafting > Dynamic blocks and external references > `drafting_set_visibility_state`

Sets the visibility state a dynamic block's reference (in the model
space, or `sheet`'s paper space) shows, one undo step: the reference
then shows a new anonymous block (`*U…`, tagged `AcDbBlockRepBTag`) of
the dynamic block's entities that the visibility parameter does not
govern or the state shows. The state's name is written into the
reference's `ACAD_ENHANCEDBLOCKDATA` record that named its former state;
a reference without one gets MitCad's extended data
`MITCAD_VISIBILITY_STATE` (1000, the name). Its other dynamic values (a
stretched length, a flip) are kept, built again with the
new state. Answer: `drawing`, `reference`, `state`, `representation`,
`record` (the drawing's own record written), `reset` (a value MitCad
cannot build gave way to the block's own). Refused in words for another
entity, a block without visibility states MitCad reads, and a name the
block has no state of.

#### 2D drafting > Purge, audit and overkill > `drafting_purge`

- Constraints on the entities erased go with them. Answer: `drawing`,
  `count`, `removed` (by kind, each entry's `handle` and `name`; an
  entity's name is empty). Undo label `Purge Drawing1`.

#### 2D drafting > Purge, audit and overkill > `drafting_purgeable`

- What `drafting_purge` of every kind (zero-length geometry and empty
  texts too) would remove, the drawing left as it is: `drawing`,
  `count`, `removed` as above.

#### 2D drafting > Purge, audit and overkill > `drafting_audit`

- Answer: `drawing`, `count`, `fixed`, `found` (per defect: `count`,
  `name` in words, as the command line's report shows it, `handles` of
  what has it, at most 100, `left` unfixed), `message` (`Audit found 2
  defects and fixed them.`). Undo label `Audit Drawing1`.

#### 2D drafting > Purge, audit and overkill > `drafting_overkill`

- Answer: `drawing`, `duplicates`, `combined` (erased), `changed`
  (grown), `message`. Undo label `Overkill in the model space of
  Drawing1`.

#### 2D drafting > Dynamic block values > `drafting_set_dynamic_value`

Refused in words, nothing changed: another entity, a parameter the
block has not, a value outside the parameter's list (its block's own
value is always taken) or not more than zero, a constraint parameter
whose block's constraint group MitCad does not read or solve
(`The block's constraints drive “W”: MitCad does not set it.`; one it
solves is set, below), a row or state the parameter
has not, and a parameter with an action MitCad does not apply (a block
with an action not decoded). Answer: `drawing`,
`reference`, `parameter` (its name), `value` (as set), `representation`,
`record` (the drawing's own records took it), `reset` (a value MitCad
cannot build gave way to the block's own).

#### 2D drafting > Layer delete, merge and states > `drafting_delete_layers`

Deletes `layers`. Layers without entities go at once; layers with
entities (in any space or block) only with `entities`: `move` (to the
layer `to`, layer `0` when left out) or `erase` (erased with them), else
refused in words with their number (`The layer has 2 entities: move them
to another layer or erase them with it.`). Refused too, nothing changed:
layer `0`, `Defpoints`, the current layer, a layer an external reference
brings (`site|Walls`), `to` among the layers deleted. The model space
viewports' frozen layers, Unisolate, Layer Previous and the saved layer
states forget a deleted layer. Answer: `drawing`, `layers` (the names
deleted), `entities` (how many moved or erased), `message` (in words:
`Deleted layer “Old” and moved 2 entities to layer “Walls”.`). Undo
label `Delete layer Old of Drawing1`.

#### 2D drafting > Layer delete, merge and states > `drafting_merge_layers`

Moves the entities of `layers` (in every space and block) to the layer
`into` and deletes `layers`, as a delete above forgets them; a merged
current layer makes `into` current (refused when `into` is frozen).
Refused: layer `0`, `Defpoints`, a reference's layer, `into` among
`layers`. Answer: `drawing`, `layers`, `into`, `entities`, `current`
(`into` became current), `message`. Undo label `Merge layers into Walls
of Drawing1`.

#### 2D drafting > Layer delete, merge and states > `drafting_all_layers`

Thaws (`thaw`), turns on (`on`) or unlocks (`unlock`) every layer: one
change `drafting_layer_previous` gives back (none when every layer is so
already). Answer: `drawing`, `layers` (the handles changed). Undo labels
`Thaw all layers of Drawing1`, `Turn all layers on of Drawing1`,
`Unlock all layers of Drawing1`.

#### 2D drafting > Drafting regions > `drafting_boundary`

For each point (in the model space, or `sheet`'s paper space) the
smallest area closed by lines, arcs, circles, polylines, ellipses,
splines and regions that holds it, as Hatch finds it, and with `islands`
(true by default) the islands bordering it: each loop becomes a closed
polyline (`object_type` `polyline`, the default: arcs as bulges, a whole
circle as two, elliptical and spline pieces as arcs no farther than 0.01
mm) or a region of its own (`region`), counter-clockwise, on the current
layer with the current properties. One undo step (`Boundary in
Drawing1`). Refused, nothing changed: no point, a point outside every
closed area (Hatch's words). Answer: `drawing`, `handles`.

#### 2D drafting > Drafting regions > `drafting_region`

Each closed polyline (or one whose ends meet), circle, full ellipse and
closed spline among `handles`, and each chain of lines, arcs, open
polylines, elliptical arcs and open splines meeting end to end that
closes, becomes a region on the current layer; the objects used are
erased. One undo step (`Region in Drawing1`). Refused when nothing
closes (`The selected objects form no closed loop.`). Answer: `drawing`,
`handles` (the regions), `erased`, `not_closed` (the objects that form
no closed loop).

#### 2D drafting > Drafting regions > `drafting_region_boolean`

`union` (two regions or more in `handles`), `intersect` (likewise) or
`subtract` (`handles` the regions to subtract from, `subtract` those to
take away). The regions' curves are cut where they meet into a graph of
pieces (the hatch boundary's, pieces lying on each other made one); each
half piece is told whether the result lies on its left (a region's own
edge by its direction, any other piece by whether its middle lies in the
region), and the half pieces with the result on their left only make
the result's loops, pieces of one curve joined again. Regions touching
or overlapping along edges combine so. The result goes into the first
region of `handles` (its handle, properties and place in the draw
order); the others are erased. One undo step (`Subtract in Drawing1`).
Refused in words, nothing changed: another entity (`Only regions can be
combined.`), a region whose body was not read, an empty result (`The
regions have no area in common: nothing is left.`, `Nothing is left: the
regions taken away cover the regions to subtract from.`). Answer:
`drawing`, `handle`, `area`.

#### 2D drafting > Images and PDF underlays > `drafting_convert_pdf`, `drafting_pdf_conversion`

- Result: `drawing`, `handles`, `lines`, `polylines`, `closed` (of the
  polylines), `fills`, `texts`, `texts_as_outlines`, `left_out` (`images`,
  `texts`, `shadings`), `truncated` and `notes` (what is left out, in
  sentences). The query gives the same without `handles` and changes
  nothing.

#### 2D drafting > Edit Spline > `drafting_edit_spline`

The fit data edits (`add_fit`, `delete_fit`, `kink`, `move_fit`,
`purge_fit`, `tangents`, `tolerance`) need fit points; `to_fit` a spline
without them. Refused in words, nothing changed:
no such spline or point, too few points left, a tolerance below 0, a
weight not above 0, an order not above the spline's, objects that do not
meet its ends, a direction of no length. Answer: `drawing`, `handle`,
`type` (`SPLINE`, or `LWPOLYLINE` after `to_polyline`), `joined` (the
handles `join` erased), `edit`.

#### 2D drafting > Edit Polyline > `drafting_edit_polyline`

Refused in words, nothing changed: an object that is no polyline, line
or arc, a vertex or segment the polyline has not, a value the operation
needs left out (`The operation needs a vertex.`), a negative width, a
vertex edit of several polylines, an arc's point on the segment's line.
Answer: `drawing`, `polylines` (those edited, a break's pieces with
them), `converted`, `erased`, `added`.

#### 2D drafting > Plot style tables and named plot styles > `drafting_plot_style_mode`

- Refused, in words, for a drawing in the mode already. One undo step.
  Answer: `drawing`, `color_dependent`, `table` (the named table made),
  `layers`, `entities`, `sheets` (how many changed), `tables`.

#### 2D drafting > Plot style tables and named plot styles > `drafting_current_plot_style`

- `style`: `ByLayer`, `ByBlock` or a named style (added to the drawing's
  names when it lacks it), the style new entities take. Refused in a
  color-dependent drawing. One undo step. Answer: `drawing`, `style`.

#### 2D drafting > References clipped, opened and edited > `drafting_clip_xref`

`reference`: a block reference or an external reference by its handle,
in the model space or a sheet's paper space (`sheet`). `boundary`, in
the space's coordinates: two points are a rectangle's corners, three or
more a polygon; it replaces an old boundary; `invert` keeps what lies
outside it. Without a boundary: `on` turns clipping on or off, `invert`
inverts the reference's own boundary, `delete` takes it out,
`generate_polyline` draws it as a closed polyline on the current layer
(its handle is `polyline`). Refused in words: a boundary enclosing
nothing or whose sides cross (`The clip boundary's sides cross each
other.`), a reference without a boundary for `on`, `invert` and
`generate_polyline` (`The reference has no clip boundary.`), an entity
that is no block reference. One undo step. Result: `drawing`,
`reference`, `clip` (`boundary` in the block's coordinates, `inverted`,
`on`, the kept `front` and `back`; null without one), `polyline`.

#### 2D drafting > References clipped, opened and edited > `drafting_edit_xref`

Opens the external reference `reference` (or the last of `nested` under
it) for editing in place, one undo step. With `base` (file IO) its file
is checked first as above and the file's handles are paired with the
working set; without it (as MCP opens it) nothing is read and the file
is checked when it is saved. `unsaved`: drawing files open in the app
with changes not saved. Result: `drawing`, `editing` (`block`, `name`,
`path`, `reference`, `working`). `drafting_xrefs` and `drafting_blocks`
(`editing.xref`, the path) give a running reference edit.

#### 2D drafting > References clipped, opened and edited > `drafting_close_xref_edit`

Closes the reference edited in place, one undo step: `save` (the
default; file IO, `base` needed) writes it back as above, `false`
discards it. Refused in words when no reference is edited, or when the
file cannot be written (the edit stays open). Result: `drawing`, `saved`
(null when discarded; else `name`, `file`, `backup`, `changed`,
`added`, `erased`, `reloaded`, and `bodies_left_out` when any were). The
3D bodies of a `.dwg` go back into it unchanged; when one cannot, Save is
refused, nothing is written and the message names them, unless
`leave_out_bodies` (default false) says to save without them.

### 2D drafting: live previews of the running command > `drafting_preview`

- `drawing`, `sheet` (its paper space), `view` (a model space viewport
  of the sheet: the model space) as `drafting_view`; the preview is made
  only when the command line runs a command on that space and nothing
  else changed the design since its last input.

- Answer: `drawing`; `command` (the running command's id, or null);
  `ask` (what its step asks, as the prompt's `ask`, or null); `base` (the
  step's base point, or null: the view draws the rubber band from it to
  the pointer); `previewed` (whether the step was given the pointer:
  false where no command runs on the space, the command makes no preview,
  the step takes no pointer — a text, a number, an option, a selection —
  or a point modifier takes its points); `added`, `changed`, `removed`
  (handles); `draw` (the added and changed entities in their new form:
  `lines`, `fills`, `dots`, `texts` in one group as `drafting_selection`'s
  `highlight`; the view paints it in its preview color); `hide` (the
  changed and removed entities in their current form, in one group: the
  view paints over them as gone); `drawn` (how many entities the two
  groups drew, at most 10 000) and `more` (some were left out); `message`
  where the step refuses the pointer (nothing previewed: the refusal in
  words, as the command line would say it).

### 2D drafting: defaults of new entities > `drafting_set_variables`

- One undo step, `Set CECOLOR of Drawing1` for one variable, `Set the
  variables of Drawing1` for more. Answer: `drawing`, `variables` (each
  set, its value now as shown).

### 2D drafting: the model space on a sheet > `drafting_add_viewport`

- One undo step, `Add Model Space View`. Answer: `drawing`, `sheet`,
  `view` (the view's id), `handle` (its `VIEWPORT`'s), `window` (two
  corners, the least first), `scale`, `place`, `frame` (two corners, sheet
  millimetres), `locked` (Display Locked), `show_frame` (Show Frame,
  below) and `sheet_scale` (whether it follows the sheet's scale).

## 2D drafting: a block from a list or a file

`drafting_insert_block` takes three more fields:

- The copy and the reference are one undo step. Answer with `file`:
  `drawing`, `handle` (the reference), `block` (the drawing's block
  placed), `kept` (the drawing's own block of that name was used) and
  `note` (what a person is told then, or null).

### 2D drafting: Quick Select and Image Adjust > `drafting_quick_select_choices` query

- `drawing`, `sheet` (its paper space; left out, the model space) as
  `drafting_select`; `scope` (`space`, the default, or `selection`),
  `type` (a DXF type; left out or `multiple`, every type) and `property`
  (left out, or one the type has not: the type's first) as Quick
  Select's `filter` has them.

- Answer: `drawing`; `selected` (how many entities are selected in the
  space: *Current Selection* is offered when there are some); `scope`;
  `types` (the object types of the space or the selection, each `type`
  and `name` as the Properties palette names it); `type` (the type
  chosen, null for every type); `properties` (`id`, `label`: the common
  ones, the type's name or style, its own values); `property` (the one
  chosen); `operators` (`id`, `label`: those that compare it); `values`
  (the texts the value can be chosen from, each as Quick Select reads it:
  the drawing's layers; `ByLayer`, `ByBlock` and the line types; the
  line weights `ByLayer`, `ByBlock`, `Default` and the standard weights
  in millimeters; the colors `ByLayer`, `ByBlock`, the standard colors by
  name and the other colors the entities of the type there have; a
  transparency's `ByLayer` and `ByBlock`; a block reference's blocks, a
  hatch's patterns, an image's files; the type's styles; empty where the
  value is typed: numbers, texts, points, more than 1 000 values).

## The Symbol Library

| Command | Fields | Does |
|---|---|---|
| `symbol.add` | `name`, `library` (`design`, the default, or `my`), `group` (`/` makes a subgroup), `words`, `size` (`true`, the default, or `paper`), `base` ([x, y] in the selection's coordinates; its middle when left out), `replace` (default false), and `sketch` with `items` (`c4`, `t5`), or `drawing`, `sheet` and `handles` | Export as Symbol: saves the selection; what was drawn stays. A name the library has is refused unless `replace` is true; the replaced symbol keeps its `group`, `words` and `size` where they are left out. One block reference or instance alone gives its block |
| `symbol.place` | `symbol`, `at` ([x, y]), `angle` (radians, default 0), and `sketch`, or `drawing` and `sheet` with `values` (attribute values by tag) | Places it by its base point |
| `symbol.update` | `sketch` and `instance`, or `drawing`, `sheet` and `handle` | Update from Library: every reference of the block in the drawing, or every instance in the design's sketches |
| `symbol.edit` | `library`, `ids`, and `name` (of one symbol), `group`, `words` | Changes what is given, for every symbol listed |
| `symbol.delete` | `library`, `ids` | Deletes them; the placed ones stay |
| `symbol.copy` | `from`, `ids`, `to`, `clash` | Copies them into This Design or My Library |
| `symbol.import` | `library`, `path`, `clash` | Adds a library file's symbols |
| `symbol.export` | `library`, `path`, `ids` (all when left out) | Writes symbols as one library file (`.mitcad-symbols`) |

Results: `symbol.add` gives `library`, `id`, `version`, `name`, `group`,
`words`, `size`, `base`, `replaced` and `left_out`; `symbol.place` in a
drawing `drawing`, `handle`, `block`, `view_scale` (the scale of the view
beside it on a sheet, at which a True Size symbol is drawn) and `symbol`, in
a sketch the sketch edit's with `block`, `instance`, `left_out` and
`symbol`; `symbol.update` `updated` (false when it was up to date) and
`symbol`, in a sketch also `lost` (constraints and dimensions on geometry
the new form no longer has) and `left_out`; `symbol.edit` `symbols`;
`symbol.delete` `deleted`; `symbol.copy` and `symbol.import` `added`,
`replaced` and `skipped`; `symbol.export` `exported` and `path`.

### The Symbol Library > `symbol_selection` query

- `sketch` and `items`, or `drawing`, `sheet` and `handles`; `base`: the
  base point (when left out the selection's middle, or its block's own);
  `pixels` as above.

### The Symbol Library > `symbol_origin` query

- `sketch` and `instances`, or `drawing`, `sheet` and `handles`.

## 2D drafting: details of a model space view

`add_drawing_view` with `type` `detail` takes a model space viewport, or a
detail of one, as its `parent`:

- The `drawing` query gives such a detail `"model_space": true`, and its
  `box` is its circle's. `drafting_view` with its `view` answers as for a
  viewport, `viewport` with a `circle` as well: `center` and `radius` in
  the drawing's unit, inside `window`.
