{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "feature",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/feature.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/feature.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `feature` | `uid`, `brief` (optional, false: a sketch's `def` without what it draws, see [A sketch's brief definition](#a-sketchs-brief-definition); a base feature's without its bodies' geometry data and control cages, see [A base feature's brief definition](#a-base-features-brief-definition)) | `uid`, `name`, `type`, `suppressed`, `status`, `error` (only a failure), `level`, `notices` (when any), `visible`, `visible_set`, `folder` (a sketch's or construction feature's, when [in one](app-and-agents.md#folders-of-sketches-and-construction)), `warnings` (when any; also as notices), `import` (the import note, when any), `missing_profiles` (when any: the `profiles` references of its definition that no region of their sketch shares a curve with any more, `{"sketch", "region"}`; an edit panel leaves them out), `def` (parameters by name) |

## Values

- **A feature value that uses the slot's own parameter**
  follows the same rule in `edit_feature`: `depth * 2` in the distance of
  an extrusion whose distance is `depth` (its own parameter) keeps `depth`,
  with its name, expression and value, as a user parameter, and the
  distance takes the value as a new parameter of the extrusion (the next
  free `d<n>`; `height = depth * 2` names it `height`), in the same command
  and undo step. Unlike a sketch dimension's, the bare own name (`depth`)
  leaves the slot as it is: definitions read back from the model (the
  `feature` query's `def`) name their own parameters so. A parameter
  another slot of the feature or another feature uses as well stays the
  feature's: the slot only gets a parameter of its own. The result's
  `user_parameters` lists what moved (`name`, `slot` such as
  `extent.distance`, and the `parameter` the slot uses now) and its `notes`
  say it (`depth is now a user parameter (10 mm); Extrude1 distance is d3
  = depth * 2`); a preview of the edit says it in its `infos` and moves
  nothing. `depth = depth * 2` is a circular reference, as above. To move
  a feature's own parameter as it is, use `move_to_user_parameters`
  ([Move to User Parameters](parameters.md#move-to-user-parameters)).

## Bindings: values from expressions

- **Queries.**
  - `bodies`: `appearance_expr`, `material_expr`, `visible_when` and
    `face_appearance_exprs` (`{face name: expression}`) when bound, with
    `dependencies` (the parameters the body's bindings use) and
    `warnings` (one line each, `appearance: there is no appearance Gloss
    Purple; the body has the default look`).
  - `timeline` and `feature`: `suppressed_when`, `dependencies` and,
    when the condition cannot be evaluated, `binding_warning`.
  - `components`: each occurrence of the tree has `visible_when`,
    `dependencies` and `warnings`.

## Feature definitions

The `def` of `add_feature`, `edit_feature` and `preview`, and the `def`
the `feature` query returns. Design files store the same fields with
parameter names. Each type is a module `core/model/src/features/<type>.rs`.
Lengths in millimetres, angles in radians; every length, angle, quantity,
fraction and factor is a value ([Values](#values)).

Shared rules:

- What is worth knowing of how a feature was built but needs no action is
  information: its status stays `ok`, its `level` is `info`,
  each an `info` notice after the warnings, listed in the `feature` query's
  `infos` and a preview's `infos` (beside its `warnings`). `infos` keeps
  the model's own text, with the names of the faces and edges it is about;
  the notice says it in plain words and has them as its places, and the
  command panel shows the notice. A fillet or
  chamfer built 0.1 % smaller than asked says so: where OCCT fails at the
  exact size because the dressup takes a face away and builds 0.1 %
  smaller, which leaves a strip of 1e-3 of the size where the face was,
  the strip is removed (its neighbours extended to meet, the dressup's face
  taking its names) and the info stays. A strip with more than 16 faces
  beside it stays (OCCT's defeaturing grows every one of them
  by the strip's whole extent and intersects each with each; a strip along
  a rounding of 44 edges round a circle took minutes and gigabytes), and
  so does a strip beside a face on a torus that passes through its own
  axis with a hole narrower than a strip (major radius no larger than
  minor and below the strip width: grown into the whole torus, its
  intersections do not end). Where
  a strip stays (it has that many faces beside it or such a torus, or its neighbours
  cannot be extended to meet, as the disc a frustum's rim under a
  spherical cap leaves when rounded so that the ball touches the cap at
  its pole only), the feature has a warning instead of the
  info, its places the strips: "the fillet is built 0.1 %
  smaller than asked and leaves a sliver of a face it should take away: at
  its exact size the geometry kernel cannot build it". A size that is
  larger than fits by up to 0.1 % is refused with the size that fits, not
  built smaller. A
  dressup that takes a face away
  and that OCCT builds at its size (the port's patch 1100: a pocket's walls
  as high as the bevel of their top edges) has no note. Evaluators call
  `EvalContext::inform`; `Kernel::infos` gives the geometry's
  (`geometry::Shape::infos`).

- What a feature's panel points out while it is open, but the user
  accepts with the result, is a remark: a fillet's or a
  chamfer's tangent chain that stops where other sharp edges meet, the
  edges that continue it left sharp ([fillet](dress-ups.md#fillet), `tangent_chain`).
  A remark is no warning and does not count in the feature's `level` or
  `status`: once the feature is accepted nothing in the application marks
  it. Agents keep the fact: each remark is an `info` notice with its
  places, after the feature's other notices, in the `timeline` and
  `feature` queries, a preview's `notices` (without `target`) and the
  results of `add_feature` and `edit_feature`, and its message is listed
  in their `remarks` (the plain words). `design_review` does not count
  it. The command panel shows a preview's `remarks` in its message line
  as information, after its infos; the pointer over the message paints
  their places. Evaluators call `EvalContext::remark` (`warn_notes`
  takes the geometry's); `Kernel::remarks` gives the geometry's with their
  places (`geometry::Shape::remarks`, kept with the feature's result in
  the result store, not in a stored shape).

## Commands

A command that brings a warning to a feature that was there before it
says so in its result: `"warnings"` lists each warning such
a feature has now and did not have before the command, as
`"<feature's name>: <warning>"` in timeline order, the text the `feature`
query gives (with the names, for agents), and `"warning_messages"` says
the same in plain words. So `set_parameter`, `suppress_feature`,
`set_marker`, `undo` and the others tell, for example, that a driven
dimension split an extruded profile and the extrude kept its region as
the pieces (`"Extrude1: region r{…} found as r{…} + r{…} after a change in
Sketch1"`), without a look at the timeline; a warning that stays as it
was is not repeated, and one that goes brings nothing. In `add_feature`
and `edit_feature` they come after the feature's own warnings (which are
without its name; no `"warning_messages"` there); in a sketch command
after its own, in both lists. A feature the command added is left out
(`add_feature` gives its own, an import reports its items). A command
whose `"warnings"` say something else (an export's, a count) keeps them
as they are. In every case each is also a warning among the result's
`"notices"`, with the feature's uid as its `target` and its places.
Tests: `core.model.sketch-refs` (`profile_selection_tests.rs`), `cli.mcp`
(`mcp-test.py`, with `"timeline": "none"`).

#### Commands > Timeline and parameters > Feature names are not unique

A field that takes a feature by uid or name (a script's `feature` and
`sketch` expectations, `export_sketch`'s `sketch`, the `joint` of
`drive_joint` (also previewed), `add_motion_link`, `add_motion_study`,
`edit_motion_study`, `set_study_key` and `remove_study_key`, the
`profiles` query's `sketch`) reads it so:

- the uid of an existing feature is that feature;

- a name one feature has is that feature (a field of one kind then says
  when it is not of that kind: `Holder is not a joint`);

- a name several features have is refused with their uids and kinds,
  `Holder names several features: F1 (sketch), F2 (extrude); give the
  uid`, unless the field takes only one kind and exactly one of them is
  of that kind: a `sketch` field and one sketch named Holder find that
  sketch.

## Auto Fix

A feature whose stored reference is no longer found exactly is computed
with what the model found instead and keeps a warning naming both: a
region `found as` another region or the sum of several ([Profile
references after a sketch change](sketch-projections.md#profile-references-after-a-sketch-change)),
a face, edge or vertex a sketch change renamed ([Names after a
sketch change](#names-after-a-sketch-change)).
The definition keeps the old reference, so the warning stays. Auto Fix
(`core/model-commands/src/document/auto_fix.rs`, `api/auto_fix.rs`)
writes into the definitions what the model found and used, so that the
bodies stay as they are and the warnings go:

| Command | Fields | Result |
|---|---|---|
| `auto_fix` | `features`: uids (a selection, a timeline group's members); all features when left out or empty; `shared` (`parameter` or `own`): what a thread's fit does with a named parameter other places use | `warnings` (the reference problems and the thread fit warnings of those features before), `fixed` (those gone after), `changed` and `followed` (the features whose definitions changed; `followed` those not asked for), `left` (each problem left: `feature`, `name`, `message`, `advice`), `fitted` (each face fitted to its thread: `thread`, `name`, `face`, `diameter`, `needed`, `internal`, `source`, `source_name`, `parameter`, `named`, `old` and `new` expression, `others`, `message`), `choices` (the named parameters a fit left for a choice: `feature`, `parameter`, `others`), `filament_faces` (with every feature: the [filament changes at faces](printing.md#filament-changes-at-planes-and-faces) an edit renamed, written with the names found), `label` (the undo step's name, null when nothing changed) and `message`: `Auto Fix: 2 of 3 warnings fixed; Hole1: the body has no edge E{…}, pick it again` |

## Errors: message, places and detail

Where a result gives text, that text is the agents': a command's `error`,
`failed_features[].error`, the `timeline` and `feature` queries' `error`,
MCP's results. The person's side is beside it: `error_notice` of a
command's result and `message` and `places` of each failed feature, an
error notice in the feature's `notices`, and a preview's error notice.
A refusal of a command (the `Err` of `command`, `query` or `preview`
through the application's bridge) is its message, then a last line
`[placed: {"message": …, "detail": …, "places": […]}]`; the application
shows only the text before that line, and a sketch refusal's
`[conflicts: …]` line stays last. The geometry kernel throws the same
form (`placed_error`, `geometry/include/mitcad/geometry/user_error.hpp`),
which the bridge reads into the feature's error.

## Errors

What an agent tells the user of an error in an MCP result, and what it
keeps. An error there has up to three parts, the same as a
feature's failure ([Errors: message, places and
detail](#errors-message-places-and-detail)):

| Field | What it is | Use |
|---|---|---|
| `error` | the short cause in the design's words: the feature's name and what is wrong, without topological names, region keys or coordinates (an MCP text still names an array's entry, `commands[2]`, and a failed feature's uid, `F57`) | summarize this to the user |
| `error_detail` | the same text with the exact names, ids and coordinates the short one leaves out, word for word as the model gave it; only where it differs from `error` | keep it whole for diagnosis and bug reports; do not shorten or paraphrase it |
| `places` | the faces, edges, vertices, sketch regions, points, occurrences and joints the error is about, each with its exact persistent reference (`name`, `body`, `sketch`, `at`, `path`, `feature`) | select or query that geometry with them (`model_query`, `ui_select`); a place is never replaced by a shorter label |

An error with nothing to place has `error` only. A result's keys are in
alphabetical order, so its text shows `error` before `error_detail`.
Where they are:

- **The `timeline` and `feature` queries:** a failed feature's `error` is
  the exact text; its short cause and its places are its error notice in
  `notices` (`level` `error`, `message`, `places`).

## Notices

- **Features.** The `timeline` and `feature` queries, and the `joints`
  query's joints, links, constraint sets and rigid groups, give a
  feature's `level` (null when it has nothing to say) and its `notices`
  (when any), from one function (`feature_level`, `feature_notices`):
  failed an error (its error), built with warnings a warning (one notice
  per warning; one for the references of a kind a change in one sketch
  renamed), built with infos information (one notice per info), an
  import note information, then its remarks information
  (listed in its `remarks` too, and not counted in its
  `level`, so a feature with remarks alone has a null level). An import
  note or infos alone do not make the status `warning`: the feature is
  `ok` with the `info` level. `error` carries only a failure, never the
  warnings or the import note.

## Design policy

| Query | Fields | Result |
|---|---|---|
| `policy` | `component` (default: the active one), `preset` and `policy` (optional: report as if set) | `component`, `name`, `active`, `policy` (the nine settings and `preset`: `hybrid`, `part`, `assembly` or null), `settings`: per setting in the order above `setting`, `allowed`, `count`, `items` (each `type`: `sketch`, `feature` or `occurrence`, `uid`, `name`, `component`, `component_name`, `others`: `uid`, `name` of the owners on the other side); `refusals`: for each blocked containment setting the reason a new object is refused; `presets`: `hybrid`, `part`, `assembly`, each `preset` and `conflicts`, the blocked settings of that preset the owner's present objects would break, each `setting` and `count` (empty: the preset fits the owner as it is) |
| `policies` | | every owner: `component`, `name`, `policy`, `violations` (count) |
| `sketch_supports` | `component` (default: the active one) | `component`; `denied`: owners whose faces and planes its next sketch (made at the marker; while the component has no sketch or modelling feature before the marker, its first, and the first-sketch settings apply) cannot be attached to, `component`, `name`, `reason`; `denied_paths`: the occurrence paths (`O1/O4`, `""` for the root) that show them, with the reason; `sketches`: the reason the component refuses sketches, or null |

## Dependencies of a design object

A branch whose child's definition names geometry on the parent (a
constraint's or a joint's faces, a fillet's edges, the face a sketch lies
on, what a sketch projects) lists it in `geometry`, with `used_by`, the
feature that uses it (the child). A branch that names none (a profile, a
whole body, a parameter, a cut scope, a placement) has neither. Each item
has its `kind`, its names, and `source`, the occurrence path from the root
it was picked at (`O1/O3`; `""` in the root; the placement the feature's own
component is first shown at for its own geometry; left out when that
component is placed nowhere):

- `datum`: `feature`, construction geometry or an axis or a point a feature
  makes;

- `mount`: `feature` and `name`, a part's mount frame.

## A sketch's brief definition

The `feature` query with `"brief": true` answers a sketch with a `def`
that tells what the sketch lies on and where, without what it draws:
`type`, `plane`, `plane_link`, `frame`, `origin` and `placement` as the
full definition has them, and no `entities`, `constraints`,
`dimensions`, `projections`, `texts`, `steps` or other lists. The rest
of the answer (`name`, `status`, `notices`, …) is the same. A base
feature is brief too ([A base feature's brief
definition](#a-base-features-brief-definition)); any other feature's
answer is the same with or without `brief`. A drawing of tens
of thousands of curves is then neither copied nor written out for a
reader that needs only its plane, such as the application's selection
card and timeline tooltip, which name what a sketch lies on.

```json
{"query": "feature", "uid": "F1", "brief": true}
```

Code: `core/sketch/src/def.rs` (`SketchDef::brief`),
`core/model-api/src/lib.rs` (`Query::Feature`). Tests:
`core/model-tests/sketch/src/sketch_brief_definition_5495_tests.rs`.

## A base feature's brief definition

The `feature` query with `"brief": true` answers a
[base feature](solid-features.md#base) with a `def` without the geometry
of its bodies: each body's `brep` has its `format`, `compression` and
`size` (of the uncompressed data, in bytes) and no `data`, and a body's
control `cage` is left out. Everything else is as in the full definition:
`source`, `operation` and the other fields, and each body's `name`,
`color`, `mesh`, `number`, `first_face`, materials and appearances. The
rest of the answer is the same. An imported body's stored geometry can be
many megabytes of text, which a reader that needs only names and sizes,
such as the application's selection card and timeline tooltip, then does
not get. A brief definition is for reading only: `add_feature` and
`edit_feature` refuse a `brep` without its data. Ask without `brief` for
the geometry, or to learn whether a body has a `cage`.

```json
{"query": "feature", "uid": "F1", "brief": true}
```

### Parameters > Parameter limits

**A feature's own limits** of the slots a parameter gives its value to are
reported in the same form, as fixed, read-only limits, so that a client
can show them before the feature fails: `intrinsic`, a list of `feature`
(uid), `feature_name`, `slot`, `fixed` (true), `describe` (`1 to 10000,
whole`) and the `<limit>_value`, `_text` and `_number` fields. They are
not applied to the parameter (the feature refuses the value). Known ones
(`parameters::slot_limits`): a pattern's `quantity` (also
`direction1.quantity`), a pattern's or mirror's `scale_copies` and
`scales[i].copies` (1 to 10000, whole), a gear's `teeth` (at least 5,
whole), `pressure_angle` (10 to 35 degrees) and `profile_shift` (-1 to
0.8), and an airfoil profile's values ([their
ranges](sketch-geometry.md#an-airfoils-profile-values)).

### Parameter commands and queries > Move to User Parameters

| Command | Fields | Result |
|---|---|---|
| `move_to_user_parameters` | `names`: model parameters (kind `model` in the `parameters` query) | `user_parameters`: for each moved parameter its `name`, the `feature` that owned it (uid) with its `feature_name` (absent for a model parameter no feature owned) and the `slot` of that feature that uses it (`extent.distance`; empty when none does); one undo step `Move depth to User Parameters` (`Move 2 Parameters to User Parameters`) |

### Parameter commands and queries > Parameters by model location

A path is the list of its places from child to parent, each `{kind,
uid, name, occurrence, feature}`:

- `feature`: the feature whose field it is, or each feature (not a
  sketch) that uses the sketch (one path each);

- `body`: each body at the marker the feature made or changed (one path
  each), `feature` its creating feature;

Places that do not apply are left out: a feature without a sketch starts
with the feature, a sketch no feature uses has no feature, a feature with
no body at the marker (a construction plane, one after the marker or
suppressed) has none, and a place in the root has no component.
`occurrence` is the placement a place is seen in (`O1/O3`, empty in the
root): a sketch's, feature's and body's the occurrence of its component
on this path, a component's its own. `feature` is the timeline's
feature: a sketch's or a feature's own uid, a body's creating feature;
none for a component.

### Parameter commands and queries > A parameter's range tried on a copy

| Query | Fields | Result |
|---|---|---|
| `parameter_range` | `parameter` (name); optional `values` (1 to 50 numbers in mm, radians or plain numbers, as `set_parameter`'s `value`) or `steps` (2 to 50 values evenly from its min to its max, both included; 2 when neither is given), `time_limit_s` (1 to 600 seconds for all values together, default 30) | `parameter`; `current` (`value`, `text`, `body_count`, `bodies`, `failed_features`, `feature_warnings`); `values`, one per value: `value`, `text`, then `changed`, `body_count`, `body_count_change`, `bodies` (`uid`, `name`, `volume`, `bbox` {`min`, `max`}, and `volume_change` and `bbox_change` {`min`, `max`} against the same body at the current value, or `new`; `changed`), `removed_bodies` (`uid`, `name`), `failed_features` (`feature`, `name`, `error`, `new` when it does not fail at the current value), `new_warnings` (`feature`, `name`, `warning` as the feature gives it, `message` as a person reads it), `applied`, `applied_text` and `limited` when the limits held the parameter at another value; or `error` when `set_parameter` refused the value; or `timed_out`; `timing_ms` each; `timed_out`, `timing_ms` and `time_limit_s` of the whole query; changes nothing |

### Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.create` | `plane` (default `xy`; `xz`, `yz`, a construction plane `"F5"`, a planar face `{"face": …, "body": …}` (`body` optional; `placed`, a frame carried with the face, may be given, see [A face sketch on a tilted face](core.md#a-face-sketch-on-a-tilted-face)) or a cylindrical or conical face `{"face": …, "body": …, "developed": {"angle": …}}`, see [Sketches on round faces](#sketches-on-round-faces)), `frame` (its own frame on the plane), `name` (optional; default the next `Sketch<n>`), `occurrence` and `context` (optional: a plane of another component, linked as `plane_link`, see [Geometry of other components](sketch-projections.md#geometry-of-other-components)), `upright` (default false; without `frame`: the frame that shows the design upright, see [An upright sketch frame](#an-upright-sketch-frame)), `origin` (optional: `"face_center"`, a vertex, an edge's centre or middle, or a construction point, see [A sketch's origin on its plane](#a-sketchs-origin-on-its-plane)), `project_face` (default false: on a planar face, its outline projected into the sketch, linked, in the same undo step; see [The face's outline in a sketch on a face](sketch-projections.md#the-faces-outline-in-a-sketch-on-a-face)), `project_face_construction` (default false: with `project_face`, the outline's curves are construction geometry, bounding no profile; see [The face's outline as construction geometry](sketch-projections.md#the-faces-outline-as-construction-geometry)) | adds a planar sketch at the timeline marker; one undo step `Add Sketch2`; result `uid`, `name`; with `project_face`, `projected` (the outline's entities) or `warnings` (why it was not projected); refusals of a plane or an origin as in [A sketch's origin on its plane](#a-sketchs-origin-on-its-plane) and [Sketches on round faces](#sketches-on-round-faces) |
| `sketch.redefine_plane` | `plane` (optional, as `sketch.create`; left out: the sketch keeps its plane), `occurrence`, `context` (as `sketch.create`), `offset`, `x`, `y`, `angle` (values: numbers or expressions, kept as the sketch's own parameters; left out: kept, a plain zero: none), `flip` (left out: kept), `upright` (on a new plane: the upright frame), `origin` (as `sketch.create`, or `"plane"` for the plane's own; left out: kept on the same plane, dropped on another) | the sketch moved to another plane or face and placed there, its 2D coordinates kept; a plane or origin made at or after the sketch, or one the sketch does not find, is refused and the document is unchanged; result `uid`, `name`, `plane`, `plane_link`, `placement`, `plane_changed`, `label`, `parameters`, `warnings`, `frame`, `origin`, and `failed_features`; one undo step `Redefine Plane of Sketch1` (see [Redefine Sketch Plane](#redefine-sketch-plane)) |
| `set_sketch_place` | `sketch` (a sketch of either kind, `sketch` or `spatial_sketch`), `occurrence` (the occurrence path from the root to the sketch's component, `O2`, `O1/O4`; empty or left out: none kept) | keeps the occurrence a sketch of a component placed several times was made at, display state saved with the design; an undo step `Place Sketch4` that recomputes nothing (none when nothing changes); refused for a sketch that is not there, a feature that is no sketch, or a path that is not one or does not lead to the sketch's component; answer `{}` (see [Where a repeated sketch was made](#where-a-repeated-sketch-was-made)) |
| `sketch.add_text` | `text` (may be left out with `value`), `height` (required), `at` (or `frame`; `at` is a position [x, y] only: a text has no point there), `angle`, `spacing` (percent) — `height`, `angle`, `spacing` and each coordinate of `at` a number or a parameter's name or an expression the text follows (see [Text numbers as parameters](#text-numbers-as-parameters)) — `font`, `bold`, `italic`, `align` (`left`, `center`, `right`), `valign` (`baseline`, `bottom`, `middle`, `top`), `frame` (three point ids, or `{"corner": [x, y], "diagonal": [x, y]}`: a new construction rectangle, turned by `angle`), `path` (`{"curve", "valign", "above", "fit"}`, see [Text on a path across the curve](#text-on-a-path-across-the-curve)), `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing` (mm), `width_scale` (percent, default 100) and `frame_margin` (mm) — each a number or a parameter or expression the text follows —, `fit_frame`, `pen_align`, `ink_top`, `no_kerning`, `glyphs` (stored outlines, see the sketch definition's `texts`), `font_file` (a font file's path instead of `font`: the file's family becomes `font`, its outlines of the text are stored; a file that cannot be read or is not a font is refused), `value` (a text parameter's name or a text expression the text follows, [Text parameters](parameters.md#text-parameters)) | a text whose glyphs bound profiles; result `texts` [its id]; undo step `Add Text to Sketch1`; see [Sketch texts and QR codes](#sketch-texts-and-qr-codes) |
| `sketch.edit_text` | `id`, and any of `text`, `at`, `height`, `angle`, `spacing` (each a number, or a parameter or expression the text follows; a number replaces one; the `angle` of a text in a frame turns the frame, [Text numbers as parameters](#text-numbers-as-parameters)), `font`, `bold`, `italic`, `align`, `valign`, `path` (the whole path, with its `valign`; a path given drops the place's parameters), `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing`, `width_scale`, `frame_margin` (each a number or a parameter or expression the text follows), `fit_frame`, `pen_align`, `ink_top`, `no_kerning`, `font_file` (a font file's path; `""` leaves the file for `font`), `value` (a text parameter's name or a text expression the text follows; `""` stops it following one and keeps its string, [Text parameters](parameters.md#text-parameters)) | the fields left out stay; a new `text`, `font`, `bold` or `italic` drops the text's stored `glyphs`; for a text in a font file it stores the file's outlines again (refused when the file is not there, or when its path came with the design and no `font_file` is given), and another `font` leaves the file; see [Sketch texts and QR codes](#sketch-texts-and-qr-codes) |
| `sketch.add_code` | `text` (the content), `at` (the lower left corner of its modules, default [0, 0]), `module` (the module size, mm, default 1) — `module` and each coordinate of `at` a number or a parameter's name or an expression the code follows — `angle` (radians, a number), `kind` (`qr`), `ecc` (`L`, `M` default, `Q`, `H`) | a text with `code` (see the sketch definition's `texts`), `texts` [its id]; undo step `Add QR Code to Sketch1`; a content no QR code holds (too long for the level) or a module size not greater than zero (with the values the expressions give) is refused in words; see [QR codes](#qr-codes) |
| `sketch.edit_code` | `id` (`t5`), and any of `text`, `at`, `module` (`at` and `module` as in `sketch.add_code`; a number replaces a parameter), `angle`, `ecc` | undo step `Edit QR Code in Sketch1`; refused as `sketch.add_code` |
| `sketch.explode_text` | `text` (`t5`: a text or a QR code) | the text becomes plain, unconstrained, not construction lines and splines (degree 2 or 3, by their control points) where it is laid out at the command, the pieces of each contour sharing their end points; its frame or path curve stays; later features' names of its pieces rewritten to the new curves (a name that cannot be mapped is a warning); result: the editing commands' fields (`entities`, `removed`: the text), `made` (the new curves in order: contour by contour, piece by piece), `rewritten` (`{"uid", "name"}` of each feature changed), `warnings`; undo step `Explode Text in Sketch1`; refused in words for a text that does not exist or has no outlines; see [Explode Text](#explode-text) |
| `sketch.add_rectangle` | `corner` [x, y] (a position only: the corner is a new fixed point; `sketch.rectangle` takes point ids), `width`, `height` (values) | a dimensioned rectangle: fixed first corner, horizontal and vertical constraints, `width` and `height` dimensions; result also `curves`, `region` |
| `sketch.add_circle` | `center` [x, y] (a position only: the centre is a new fixed point; `sketch.circle` takes a point id), `diameter` (value) | fixed centre and a diameter dimension; result also `curves`, `region` |
| `sketch.add_point` | `at` [x, y] (a position: the new point; its coordinates may be expressions, see [Point coordinates as expressions](core.md#point-coordinates-as-expressions)), `fixed` (default false) | |
| `sketch.add_line` | `start`, `end` (point inputs), `construction`, `centerline`; `mode` (optional): `two_point` (the default: `start`, `end`) or `midpoint` (`center`, `end`: the line runs through `center` to `end` and as far on the other side) | `midpoint` makes a point at `center` (or takes the existing point given) and holds it at the line's middle with a `midpoint` constraint, see [Midpoint lines and normal arcs](#midpoint-lines-and-normal-arcs); `made`: the line |
| `sketch.rectangle` | `mode`: `two_point` (`a`, `b` corners), `three_point` (side `a`–`b`, `c` on the opposite side: a position [x, y] only), `center` (`center`, `corner`); `a`, `b`, `center` and `corner` are point inputs (an existing point is that corner, or the centre point held at the diagonal's middle); `construction`; `radius` (value, optional: rounded corners, [Rounded rectangles and fillets of several corners](#rounded-rectangles-and-fillets-of-several-corners)) | four joined lines (counter-clockwise), horizontal and vertical (perpendicular for `three_point`), a construction diagonal with the centre at its midpoint for `center`; with `radius` also four arcs (`made`: the lines, then the arcs) |
| `sketch.circle` | `mode`: `center` (`center` point input, `radius`), `two_point` (`a`, `b`: a diameter), `three_point` (`a`, `b`, `c`), `two_tangent` (`lines` [2], `radius`, `near`: a position [x, y] only), `three_tangent` (`lines` [3]); `construction`; `a`, `b` and `c` are point inputs: an existing point is held on the circle with a `coincident` | tangent constraints for the tangent modes |
| `sketch.arc` | `mode`: `three_point` (`start`, `through`, `end`), `center` (`center`, `start`, `end`: the direction of the end, a position [x, y] only, `clockwise`; the result's `inputs.end` is the arc's end point on that side, the end as written also for a clockwise arc), `tangent` (`from`: an end point of a curve, or with `curve` a point or a position [x, y] partway along that line, arc, circle or ellipse, see [Tangent arcs from inside a curve](#tangent-arcs-from-inside-a-curve); `end`), `normal` (`from`: an end point of a line or a circular arc, `end`; `toward` (optional, a position [x, y]): the side the arc leaves toward, else the side `end` is on; see [Midpoint lines and normal arcs](#midpoint-lines-and-normal-arcs)); `curve` (optional, `tangent` and `normal`): the curve ending at `from` that the arc continues, by default the one leaving `from` nearest the way to `end` (see [Tangent arcs from a shared point](#tangent-arcs-from-a-shared-point)); `construction`; the other points are point inputs: `start` and `end` are the arc's ends, `center` its centre point, and an existing point as `through` is held on the arc with a `coincident` | `tangent` adds a tangent constraint; `normal` leaves `from` square to its curve: it holds the arc's centre on the line with a `coincident`, or adds a construction line from the circular arc's centre to `from` that the new arc is tangent to; refused from a spline or an ellipse and for an `end` straight across from `from` |
| `sketch.polygon` | `center`, `vertex` (point inputs: an existing point as `center` is the polygon's centre point, no new one is made; as the `vertex` of an inscribed polygon it is the first corner; a circumscribed polygon's `vertex` is a position [x, y] only), `sides` (3–256), `inscribed` (default true; false: `vertex` is a side's middle), `construction` | joined lines that stay a regular polygon (four degrees of freedom: placement, orientation, size): inscribed, equal sides with the corners on a construction circle; circumscribed, the sides tangent to a construction circle and the corners on a second construction circle around the same centre point (the first circle is the one through `vertex`). A polygon in a stored design keeps the constraints it was stored with; `sides` outside 3–256 is refused |
| `sketch.slot` | `mode`: `center_to_center` (`a`, `b`), `center_point` (`center`, `end`: an end's centre), `arc` (`center`, `start`, `end`: the direction of the far end, a position [x, y] only); `width` (a number); the other points are point inputs: an existing point is that end arc's centre, the slot's middle (held at its centre line's middle) or the arc slot's centre; `construction` (default false: true makes the outline construction geometry too) | two end arcs, two tangent sides, a construction centre line or arc with the arc centres at its ends; a straight slot's end arcs held Equal, an arc slot's equal by its tangents alone (no Equal, which would repeat them) |
| `sketch.ellipse` | `center` (point input), `major` (end of the major axis; a point input), `minor_radius` (a number), `start` and `end` (point inputs; an elliptical arc), `construction` | |
| `sketch.spline` | `points` (point inputs), `degree` (optional), `closed` (optional), `tangents` (optional), `construction` | without `degree` a cubic through the points (a `fitted_spline`); with it, a B-spline with these control points; `closed` (fit points only, at least three): the cubic runs on from the last point back to the first and is smooth (C2) through it; `tangents` (fit points only): each point's own tangent `[dx, dy]` or `null` ([Tangent handles of fit point splines](#tangent-handles-of-fit-point-splines)); the result's `inputs` has `points` and, for an open spline, `start` and `end`: the points at the curve's own two ends (its first and last fit or control point), for a closed spline neither |
| `sketch.conic` | `start`, `end`, `apex` (point inputs: the ends and the shoulder), `rho` (optional, 0.5: a number between 0 and 1, a parameter's name or an expression), `construction` | a conic whose end tangents meet at `apex`; `made` is the conic; one undo step `Add Conic to <sketch>`; refused in words for `rho` outside (0, 1), two of the points at one place (or one point given twice) and `apex` on the line through the ends; see [Conic curves in a sketch](#conic-curves-in-a-sketch) |
| `sketch.set_rho` | `curve` (a conic), `rho` (a number, a parameter's name or an expression; `""` stops it following a parameter) | one undo step `Change Rho in <sketch>`; refused for a curve that is no conic and a value outside (0, 1); see [Conic curves in a sketch](#conic-curves-in-a-sketch) |
| `sketch.equation_curve` | `sketch`; `mode` (`explicit`, the default, `parametric` or `polar`); the mode's formulas as texts: `y` (explicit, of `x`), `x` and `y` (parametric, of `t`), `r` (polar, of the angle `t`); `start`, `end` (the range: an expression, or a number as commands give values: an explicit curve's `x` in mm, a polar curve's angle in radians, a parametric curve's `t` plain); `tolerance` (mm, 0.01 when left out, from 0.000001 to 10); `construction` (false); `variable_unit` (`none`, the default, `length` or `angle`: [a variable with a unit](#equation-curve-variables-with-a-unit)) | a fit point spline through points the formulas place, following the parameters; one undo step `Add Equation Curve to <sketch>`; result: the editing commands' fields, `made` (the curve), `curve`, `points` (its points in order), `point_count`, `closed`, `deviation` (the largest distance of the spline from the formulas found, mm), `capped` (the points reached the most a curve takes with the deviation still above the tolerance); see [Equation curves in a sketch](#equation-curves-in-a-sketch) |
| `sketch.edit_equation_curve` | `sketch`, `curve`; any of `mode`, `x`, `y`, `r`, `start`, `end`, `tolerance`, `construction`, `variable_unit` (each left out stays as it is; the formulas a new mode does not use are dropped) | one undo step `Edit Equation Curve in <sketch>`; result as `sketch.equation_curve`'s, without `made`; the start point keeps its id (an open curve's end point too); see [Equation curves in a sketch](#equation-curves-in-a-sketch) |
| `sketch.insert_spline_point` | `curve` (a `spline` or a `fitted_spline`), `at` [x, y] (a place on or near the curve) | a point on the spline where it is nearest `at`: a fit point between its neighbours, or a control point by knot insertion that keeps the shape exactly; one undo step `Insert Spline Point in <sketch>`; result `made`: the new point; see [Insert Point on a spline](#insert-point-on-a-spline) |
| `sketch.remove_spline_point` | `curve` (a `spline` or a `fitted_spline`), `point` (one of its fit or control points) | the point leaves the spline, which stays and keeps its id: a fitted spline is fitted again through the rest, a spline by control points loses the point and one interior knot; constraints and dimensions on the point, and on a tangent handle the spline then no longer has, go with it (unlike `sketch.remove`, which deletes the spline with its point); one undo step `Remove Spline Point in <sketch>`, result `removed`; refused in words where too few points would remain, for a point another curve uses, a projected or derived offset's curve, and the point where a spline by control points closes; see [Remove Point on a spline](#remove-point-on-a-spline) |
| `sketch.set_spline_tangent` | `curve` (a `fitted_spline`), `point` (one of its fit points), and one of `tangent` [dx, dy] (its own tangent), `to` [x, y] with `side` (`after`, the default, or `before`: that handle's tip dragged to the place) or `automatic`: true (automatic again) | one undo step `Change Spline Tangent in <sketch>`; the point stays; refused for an equation curve, a projected or derived offset's spline, a point that is no fit point of the curve, a side without a tip, a tangent of no length, an end a `smooth` constraint holds and a handle whose length and direction its dimensions or relations hold (its `drag` is `fixed`); a `turn` handle keeps its length, a `length` one its direction; see [Tangent handles of fit point splines](#tangent-handles-of-fit-point-splines) |
| `sketch.add_constraint` | `constraint`: as in the definition, without `id` (a point of `coincident`, `horizontal_points`, `vertical_points` and `symmetric` may be a line's or an arc's midpoint `c<n>:mid`, see [Midpoints as constraint points](sketch-constraints.md#midpoints-as-constraint-points)); `auto` (default false); `check` (default false); `near` (`[x, y]`, optional, a position only) | adds the constraint; the result's `constraints` has its id; undo step `Add Constraint to Sketch1`. A curve of a kind the constraint does not take is refused in words before the solve. A `coincident` between the end points of two curves merges them into one point (see [Points that become one](#points-that-become-one)): the result has no new constraint, `removed` lists the removed point (and what the merge dropped), and `merged` is `{"kept": "p3", "removed": "p7"}`. A constraint the others already imply is refused ("the new constraint would over-constrain the sketch: …"); one they imply in part replaces the older geometric constraints it makes redundant: `removed` lists them and `implied_removed` is `[{"constraint": "k1", "type": "horizontal"}]` (see [A constraint replacing a redundant one](sketch-constraints.md#a-constraint-replacing-a-redundant-one)). `auto`: added only when safe, nothing else changes, else refused (see [Automatic drawing constraints](sketch-constraints.md#automatic-drawing-constraints)). `check`: nothing changes; the answer `{"check": true}` (with the `merged` and `implied_removed` the command would give) says it would be added, else it is refused as it would be (see [A constraint only checked](sketch-constraints.md#a-constraint-only-checked)). `near`: where the curves were picked, for a `perpendicular` of a line and a spline or a curve a derived offset computes; ignored for any other constraint (see [Perpendicular to a spline at the picked place](#perpendicular-to-a-spline-at-the-picked-place)) |
| `sketch.add_dimension` | `dimension`: as in the definition, without `id`, `value`, `driven`; `value` (a number, a parameter's name or an expression; default: what it measures), `driven` (default false), `text` [x, y] (a position only: where the value is shown), `scale_sketch` (default false: the first driving dimension scales the sketch to itself, see [Scaling a sketch](#scaling-a-sketch)), `tolerance` (see [Tolerances of dimensions](sketch-constraints.md#tolerances-of-dimensions)) | adds the dimension, driving (with a parameter of its own) or driven; the result's `dimensions` has its id; undo step `Add Dimension to Sketch1`. A driving dimension the others already imply is refused ("the new dimension would over-constrain the sketch: … (it can be added as a driven dimension)"); one that conflicts is refused naming what blocks it (see [Sketch conflict messages as whole messages](#sketch-conflict-messages-as-whole-messages)). The point slots of `distance`, `horizontal_distance`, `vertical_distance` and `point_line_distance` take a line's or an arc's midpoint `c<n>:mid` (see [Sketch dimensions from midpoints](#sketch-dimensions-from-midpoints)) |
| `sketch.set_dimension` | `dimension` (`k3`), `value`, `tolerance` (one of the two at least; `tolerance` `null`: none, left out: kept) | a `tolerance` alone leaves the value, the parameter and a driven dimension as they are (undo step `Change Tolerance in Sketch1`), and an offset's distance label takes none; a number or an expression changes the dimension's own parameter; a parameter name makes the dimension use that parameter; `name = expression` renames its parameter and sets it (see [Values](core.md#values)); a value that uses the dimension's own parameter keeps that parameter as a user parameter, and its bare name only moves it there (result `user_parameters`; see [Values](core.md#values)); a driven dimension becomes driving (its reference parameter becomes its parameter, under the same name); a radius or diameter's `switched` mark is cleared (see [Radius and diameter switched in place](sketch-constraints.md#radius-and-diameter-switched-in-place)); an offset's distance label sets that offset's distance (see [One sketch dimension label per offset distance](#one-sketch-dimension-label-per-offset-distance)); a value the others already fix is refused ("the new value would over-constrain the sketch: …"); undo step `Change Dimension in Sketch1` |
| `sketch.set_driven` | `dimension`, `driven` (default true) | driven: it only measures, and its own parameter becomes its reference parameter under the same name; driving again: it takes the value it measures, and a driving dimension that would over-constrain the sketch is refused in words and stays driven; asking for the state it has changes nothing; undo step `Make Driven in Sketch1` (with `driven` true) or `Make Driving in Sketch1` (see [Make Driven and Make Driving](#make-driven-and-make-driving)) |
| `sketch.set_signed` | `dimension` (a `horizontal_distance` or `vertical_distance`), `signed` (default true) | kept for older scripts: every horizontal and vertical distance keeps its stored direction, so the dimension, its value and its point stay as they are; another dimension type is refused (see [Signed point dimensions](sketch-constraints.md#signed-point-dimensions)) |
| `sketch.set_diameter` | `dimension` (a `radius` or `diameter`), `diameter` (default true; false: a radius) | in place: the dimension keeps its id, curve, `text` and whether it drives, the sketch keeps its size; what uses its parameter keeps its value; any other kind of dimension is refused ("the dimension is not a radius or a diameter"); switching to what it is changes nothing; undo step `Make Diameter in Sketch1` / `Make Radius in Sketch1` (see [Radius and diameter switched in place](sketch-constraints.md#radius-and-diameter-switched-in-place)) |
| `sketch.set_dimension_text` | `dimension` (`k3`), `text` [x, y] (a position only) | where the value is shown; undo step `Move Dimension in Sketch1`. A placed value moves with its geometry in drags and moves (see [Placed values follow translated geometry](sketch-constraints.md#placed-values-follow-translated-geometry)) |
| `sketch.set_active` | `items` (constraints and dimensions, `k3`), `active` (default true), `reason` (optional, with `active` false: stored as `inactive_reason`) | inactive ones are kept but left out of the solve; activating is refused, the sketch left as it was, when the sketch then does not solve ("the activated constraints can't hold with other constraints of the sketch (in conflict: 1)") or an activated one is implied by the others; an equal spacing and its spacing dimension go together (activating the dimension activates its equal spacing; deactivating the dimension alone leaves the equal spacing); `made` lists the items whose state changed; undo step `Activate in Sketch1` / `Deactivate in Sketch1` (see [Inactive constraints and dimensions](sketch-constraints.md#inactive-constraints-and-dimensions)) |
| `sketch.remove` | `items`: `p3`, `c4`, `t5`, `k6` | a point takes the curves that use it, a curve its points no other curve uses, except a point a projection made for itself ([A projection's own point stays](#a-projections-own-point-stays)); constraints and dimensions on removed entities go too; a curve or point a derived offset computes (a spline or ellipse chain's) is refused alone (`… follows offset k6; select all of the offset's curves to delete them together, or use Convert to Unlinked Sketch Geometry`), its source goes with the offset; all of a derived offset's curves (its results and round corners) picked, with or without their points, go with its record, so that nothing makes them again ([Deleting a derived offset's whole result](#deleting-a-derived-offsets-whole-result)); an offset (`k8`) removed leaves its curves as plain sketch geometry, not tied to its source (see `offsets` in [the sketch definition](#sketch)); a pattern (`k5`) removed leaves its originals and copies where they are as plain sketch geometry (Free Pattern), and a pattern's copy removed leaves its instance out of the pattern (`skipped`, see `patterns` in [the sketch definition](#sketch)); a projected point that a curve of the sketch's own uses (its end, its centre or another of its points) stays as an ordinary point of that curve, only its projection goes ([Deleting a projected point a curve uses](sketch-projections.md#deleting-a-projected-point-a-curve-uses)) |
| `sketch.set_construction` | `curves`, `construction` (default true) | makes the curves construction curves (not in profiles) or ordinary ones |
| `sketch.set_centerline` | `lines`, `centerline` (default true) | makes the lines centre lines or not |
| `sketch.set_fixed` | `entities` (points and curves), `fixed` (default true) | fixes them where they are, or frees them |
| `sketch.trim` | `curve`, `at` [x, y] (a position only) | removes the piece around `at` between its cuts: where other curves cross it and at every lone point and other curve's end lying on it (not another curve's centre, an ellipse's major point, a conic's shoulder or a spline's inner point; within a millionth of the sketch's size, the diagonal of its curves' bounds taken as at least 1 mm; never its own ends, centre or fit points, and no cut at an open curve's own end), the piece the application's Trim and Break preview; a curve with no cut, a closed one with fewer than two, is deleted; a cut at a point lying on the curve ends there in that point, whose point-on-curve constraint on the curve goes; a cut end on an existing point becomes that point, so that both curves of a crossing trimmed there share one end; a projected or computed point holds it with a point-to-point `coincident` instead, and elsewhere (a T) the end is a new point on the crossing curve ([Points that become one](#points-that-become-one)); a joined end that meets a curve there tangentially gets a `tangent` to it, and a `tangent` that held the cut-off end to a curve the trimmed curve then misses goes; a curve trimmed in the middle falls into two, a line's pieces `collinear` and an arc's or an elliptical arc's `equal`, so that they stay on one line or curve; of a closed spline the rest becomes a spline by control points; the solve starts from the sketch as shown; a `symmetric` of the whole curve (Mirror's) keeps holding the curve as it was; refusals and the curves first freed: see [Trim, Extend and Break](#trim-extend-and-break) |
| `sketch.extend` | `curve`, `at` [x, y] (a position only) | extends the end nearest `at` (a line or an arc) to the next curve; an arc extended all the way round becomes a circle; reaching an existing point joins it (a shared end; a projected or computed point holds the end with a point-to-point `coincident` instead), elsewhere the end lies on the curve; result `joined`: the point reached, when it joined one ([Points that become one](#points-that-become-one)); the solve starts from the sketch as shown, and a `symmetric` of the whole curve keeps holding the curve as it was ([Trim, Extend and Break](#trim-extend-and-break)) |
| `sketch.extend_to_meet` | `a`, `at_a` [x, y], `b`, `at_b` [x, y] (lines and arcs, each picked on the part that stays; the picks are positions only), `result` (an integer, which result, nearest the picks first: 0, the default; counted round) | extends or shortens both curves to a point where their whole lines and circles meet, the two ends becoming one point; constraints and dimensions on the curves keep their meaning (a length or an arc length takes the new value); refused in words where they never meet; result: the editing commands' fields, `joined` (the shared point), `results` (how many there were), `result` (the one taken); one undo step `Extend to Meet in <sketch>`; see [Extend to Meet in a sketch](#extend-to-meet-in-a-sketch) |
| `sketch.break` | `curve`, `at` [x, y] (with `mode` `point` also an existing point id), `mode` (`crossings`, the default, or `point`) | splits a curve into pieces that all stay, sharing one point at each split: `crossings` (Break) at the cuts that bound the piece around `at`, on one side or both, found as `sketch.trim` finds them; `point` (Split at Point) at the curve point nearest `at`, or at the existing point `at` names, which becomes the pieces' shared end; constraints and dimensions of the curve go to the piece they belong to; result: `made` (the pieces in order along the curve, the curve first), `notes`; one undo step `Break` (`Split at Point` for `point`), and a work step `break` (`split`); the pieces, the hand-over and the refusals: see [Break and Split at Point](#break-and-split-at-point) |
| `sketch.fillet` | `a`, `b` (lines, circular arcs, elliptical arcs or conics, ending together when either is curved), or `curves` and/or `points` (corners) for several corners; `radius` (value) | a tangent arc with a radius dimension; the old corner stays as a point on both curves, a length dimension of either line becomes a distance to it, and its Midpoint, midpoint references and Equal length move to the line's full side between the kept corners; a conic or an elliptical arc is trimmed to its exact piece with Coincident and Tangent at the join; several corners: one arc each, one radius dimension and the others Equal to the first; one undo step `Fillet in <sketch>`; see [Sketch Fillet](#sketch-fillet) |
| `sketch.chamfer` | `a`, `b` (lines), or `curves` and/or `points` (corners of lines) for several corners; `distance`, and `distance2` or `angle` (values); `flip` (with `curves` or `points`: corners, each by its two lines, whose lines swap) | a line across each corner and its distance (and distance or angle) dimensions from the kept corner, the corners after the first dimensioned by expressions of the first one's parameters; a trimmed line's Midpoint, midpoint references and Equal length move to its full side between the kept corners; result `made` (the chamfer lines), `parameters`; one undo step `Chamfer in <sketch>`; see [Sketch Chamfer](#sketch-chamfer) |
| `sketch.drag` | `entity`: a point with `to` [x, y], or a curve with `by` [dx, dy], `radius` (a circle's or an arc's target radius, mm), or `from` [x, y] (the grabbed point of it) and `to`; or `entities` (points and curves) with `by` only, not together with `entity` (an empty list is refused) | pulls as far as the constraints allow; a derived offset's curve or point pulls its source chain by as much; `entities` drags a selection together in one solve (see [Dragging a selection](#dragging-a-selection)); an ellipse's rim by `from` and `to` changes the radii its held points leave free (see [Dragging an ellipse's rim](#dragging-an-ellipses-rim)); one undo step `Drag in Sketch1` |
| `sketch.move` | `entities` and/or `texts` (texts and QR codes moved or copied with them; either list may be empty, not both; see [Moving and copying texts](#moving-and-copying-texts)), and one of: `by` [dx, dy], `from` and `to` (point inputs: Point to Point, by `to` − `from`, both read before the move), `rotate` {`center` (point input; left out: the entities' middle), `angle` (radians)}; `copy` (default false); `hold` (constraints added after the move where it was dropped, a moved entity standing for its copy; see [Holding moved geometry where it was dropped](#holding-moved-geometry-where-it-was-dropped)); a move is read once: a coordinate written as an expression in `by`, `from`, `to` or `rotate`'s `center` is refused in words | a move keeps the constraints (the points are dragged); a copy copies the constraints among the entities, not the dimensions, and a turned copy leaves out the horizontal and vertical ones; a derived offset's curves move their source chain, their copies are ordinary curves; `made` lists the copies, then the copied texts; a rotation turns what holds the moved geometry to the axes, see [Rotating sketch geometry](#rotating-sketch-geometry) and [Moving and copying sketch geometry](#moving-and-copying-sketch-geometry) |
| `sketch.mirror` | `entities`, `axis` (a line `c4`, or the sketch's own axis `"x"` or `"y"`, made in the same undo step when the sketch has none, see [Sketch axes and origin as entities](#sketch-axes-and-origin-as-entities)) | copies tied to their originals by symmetric constraints, each point of the copies held once (see [Mirror holds each point once](#mirror-holds-each-point-once)); an ellipse copy also keeps an equal minor radius, a conic copy its original's Rho; points on the axis are not copied and are held on it; the axis line among `entities` is left out (refused only when nothing else is left), and a point whose curve is mirrored too (a circle's centre picked with the circle) gets no symmetry of its own |
| `sketch.circular_pattern` | `entities`, `center` (point input; a new point is fixed, or, with a coordinate written as an expression, held by signed dimensions from the origin in both coordinates so that it follows the parameters), `count` (originals included), `angle` (value, default a full turn; negative: clockwise), `symmetric` (bool, default false: the originals are the middle instance of an odd `count`, the others turned to both sides, over `angle` in all), `radial_count` (default 1: rows outward along each turned direction, the first row included) and `radial_spacing` (value, positive, needed for more than one row: the distance between rows along the line from `center` through the middle of the originals' points) | a `patterns` record (see [Sketch patterns](#sketch-patterns)); 2 to 1000 instances in all (`count` times `radial_count`); radial rows need the originals' middle away from the centre; result `constraints` [the pattern's id] |
| `sketch.rectangular_pattern` | `entities`, `direction` (default [1, 0]), `direction2` (the second direction, at any angle to the first but not parallel; left out: a quarter turn counter-clockwise from the first), `count` [n1, n2], `spacing` [s1, s2] (values, signed: a negative spacing goes against its direction; not zero), `symmetric` ([bool, bool], default none: per direction the originals are the middle instance, an odd count, and the copies lie on both sides), `guide` and `size_increment` (see [Guided copies and size increments of sketch rectangular patterns](#guided-copies-and-size-increments-of-sketch-rectangular-patterns)), `distance_type` ([t1, t2], each `"spacing"` (default), `"extent"` or `"fit"`) and `gap` ([g1, g2], Fit to Extent's Minimum Gaps) (see [Sketch Rectangular Pattern's Distance Type](#sketch-rectangular-patterns-distance-type)) | a `patterns` record; 2 to 1000 instances in all; result `constraints` [the pattern's id] |
| `sketch.edit_pattern` | `pattern` (`k5`), and any of `count` (n, or [n1, n2]), `angle`, `spacing`, `direction`, `direction2` (`null`: back to a quarter turn from the first; left out: kept), `center` (as `sketch.circular_pattern`'s), `entities` (the originals), `symmetric` (a circular pattern's bool, a rectangular one's [b1, b2]), `radial_count` and `radial_spacing` (a circular pattern's; a spacing stays stored when the rows go back to one), `guide` and `size_increment` (a rectangular pattern's, `null` takes one away, left out: kept; a circular pattern refuses them), `distance_type` and `gap` (a rectangular pattern's; left out: as stored) | the copies follow (the stored record and what a new count keeps: [sketch](#sketch), `patterns`); see [Sketch patterns](#sketch-patterns) |
| `sketch.paste` | `fragment` (a `sketch_fragment` answer's `fragment`), `at` [x, y] (where its base point goes; where it was when left out) | adds the copied geometry with new ids, `made` in the fragment's order; result also `kept`, `left_out`, `values` and `warnings` (dimensions that took their values, constraints dropped); one undo step `Paste into Sketch2`; refuses a 3D sketch's copy, a newer `version`, curves using points the fragment lacks, an empty fragment, a place that is not finite; see [Copy and paste of sketch geometry](#copy-and-paste-of-sketch-geometry) |
| `paste_sketch` | `sketch` (the planar sketch's uid) | a copy of the sketch as a sketch feature of its own at the timeline marker, with parameters of its own; result `uid`, `name` (the next free `Sketch<n>`), `parameters` (the names made for the copy), `status` (as the `feature` query's), `warnings` (when any), and as every command's answer `error` (null, or the failure, with `failed_features`); undo step `Paste Sketch3` (the copy's name); see [Paste a sketch as a new sketch](#paste-a-sketch-as-a-new-sketch) |
| `sketch.offset` | `curves` (a chain of joined curves, or one closed curve), `distance` (value, not zero; its sign picks the side), `corners` (`"sharp"`, default, or `"round"`), `direction` (`"one_side"`, default, `"two_sides"` or `"symmetric"`), `distance2` (with `two_sides` only, and required there: the other side's distance, above zero), `keep_construction` (default `false`), `constrained` (default `true`), `construction` (default `false`) | offsets the chain to the right of its direction (a closed curve: a positive distance is out), held to the source by constraints on one parameter for the distance, as an `offsets` record of the sketch (derived, computed after every solve, when the chain has an ellipse, an elliptical arc or a spline); result `made` (the curves, the first side's then the second's), `constraints` [the offset's id; both sides' with `direction`], `warnings` and `notes`; a curve the same as another counts once; curves that vanish at the distance are left out and their neighbours trimmed to meet, named in the record's `dropped` and the result's `notes`; lines on one line across them are one result (`merged`), and a closed chain may fall into several outlines in one record (`outlines`); curves that are no chain are refused with the reason and its places; `constrained: false` makes the same curves as plain sketch geometry, `construction: true` makes them construction curves; `sketch.trim`, `sketch.extend`, `sketch.fillet`, `sketch.chamfer` or `sketch.convert_projected` on one of its curves, or `sketch.remove` of the offset, frees its curves from the source as plain sketch geometry; one undo step; see [Sketch offsets](#sketch-offsets) |
| `sketch.edit_offset` | `offset` (`k8`), `distance` (value; a negative number is refused: flip the side instead), `flip`, `corners` (`"sharp"` or `"round"`; left out, as they are), `direction` (`"one_side"`, `"two_sides"` or `"symmetric"`; left out, as it is), `distance2` (the other side's distance, Two Sides) | the distance changes, `flip` moves the offset to the other side, other `corners` make it again with them; of an offset with a pair, both sides; `direction` turns an offset to one side into a pair and a pair into an offset to one side; the curves keep their ids; when curves vanish or come back at the new distance the offset is made again, kept curves keeping their ids and a curve that comes back getting a new one; result `made` (the picked side's curves, then the other side's); one undo step; see [Sketch offsets to both sides](#sketch-offsets-to-both-sides) and [Edit Offset between One Side and a pair](#edit-offset-between-one-side-and-a-pair) |
| `sketch.blend_curve` | `curve1`, `at1`; `curve2`, `at2` (each a curve of the sketch, `"c3"`, with `at` [x, y] in sketch coordinates; or a model edge, named `{"body", "edge"}` or an open edge of a surface body `{"body", "free_edges": {"opening", "at"}}`, with `at` [x, y, z] where it was picked, in its component's coordinates; the end of each curve nearest its pick is joined; `curve2` may be `curve1`, its two ends then joined across the gap), `continuity` (`tangent`, the default, or `curvature`), `occurrence1` / `occurrence2` (another component's edge: the occurrence path that shows it), `linked` (default true: a model edge's projection follows the edge; false: a fixed copy whose source is remembered) | Blend Curve: a spline from one curve end to the other, its ends the curves' end points, held by a `tangent` (degree 3) or `smooth` (degree 5) constraint at each end; a model edge is projected into the sketch first, as `sketch.project` makes it; refused for closed curves, a curve a derived offset computes, one end picked twice and ends that already meet; the editing commands' fields, `made` (the spline) and `constraints`; undo step `Blend Curve in <sketch>`; see [Blend Curve in a sketch](#blend-curve-in-a-sketch) |
| `sketch.convert_to_curve` | `curves` (two or more joined pieces, any order), `tolerance` (mm, default 5 % of the median nonzero piece length), `keep_originals` (default false), `linked` (default false; needs `keep_originals`), `max_control_points` (a whole number 4–60), `keep_corners` (default false), `corner_angle` (degrees 0–180, default 30), `endpoint_conditions` (`[{"point", "condition": "position" or "tangent"}]`) | Convert to Curve: one open path or simple closed loop of lines, arcs, elliptical arcs, open splines and conics replaced by (or, with Keep Originals, drawn beside) smooth cubic splines within the tolerance; refused with nothing changed when the path forks or does not join, a piece is kept or computed by something else, or the fit misses the tolerance; the editing commands' fields, `made`, `replaced`, `removed_points`, `dropped`, `moved`, `closed`, `tolerance`, `deviation`, `control_points`, `kept_originals`, `end_conditions`, `stretches` and `fit` (the linked record, else null); undo step `Convert to Curve in <sketch>`; see [Convert to Curve](#convert-to-curve) |
| `sketch.edit_convert_to_curve` | `fit` (`k<n>`, a linked conversion's record), and any of `tolerance` (mm or `"auto"`), `max_control_points` (4–60 or `"auto"`), `keep_corners`, `corner_angle` (degrees 0–180, or null: 30), `start`, `end` (`"position"` or `"tangent"`) | Edit Convert to Curve: the record takes the settings given (the others as stored) and its splines are fitted again, keeping their ids; an out-of-date record becomes current; refused with nothing changed as [Linked and edited Convert to Curve](#linked-and-edited-convert-to-curve) says; result `fit`, `made`, `splines`, `tolerance`, `deviation`, `control_points`, `settings`; undo step `Edit Convert to Curve in <sketch>` |
| `sketch.convert_projected` | `entities`: curves and points; `profiles` (optional, region keys of the sketch: the projected curves of their boundaries, and the face's edges that bound them projected first; see [The face's outline in a sketch on a face](sketch-projections.md#the-faces-outline-in-a-sketch-on-a-face)) | Convert to Unlinked Sketch Geometry: the projected ones become ordinary free sketch geometry; a curve an offset made frees all of that offset's curves from its source; a spline that follows its original pieces drops its record; an [airfoil](#airfoils-in-a-sketch) drops its values; as other edits, and `converted` (the entities converted, an offset's curves and a record's splines too), `kept` (their points that stay projected), `offsets` (the offsets freed, when any; a note says `the offset is no longer linked to its source`), `curve_fits` (the records dropped), `airfoils` (the airfoils made ordinary) and `warnings`; undo step `Convert to Unlinked Sketch Geometry in Sketch1`; see [Convert to Unlinked Sketch Geometry](#convert-to-unlinked-sketch-geometry) |
| `sketch.project` | `source`: an edge, a face (its outline seen along the sketch's normal: its boundary edges without the seams off the outline, and its silhouettes; see [Projecting a curved face](sketch-projections.md#projecting-a-curved-face)) or a vertex of the bodies before the sketch (left out for a whole `body`: its outline seen along the sketch's normal, see [Projecting a whole body](sketch-projections.md#projecting-a-whole-body), or its section), or a curve or point of an earlier sketch, `{"sketch": "F1", "curve": "c4"}` / `{"point": "p3"}`, or `{"sketch": "F1"}` for all its curves (see [Projecting another sketch](sketch-projections.md#projecting-another-sketch)), or a curve feature's curve `{"feature": "F5"}`, or an open edge of a surface body `{"body", "free_edges": {"opening", "at"}}` (see [Project and Blend Curve take open edges of surface bodies](sketch-projections.md#projecting-an-open-edge-of-a-surface-body)), or a construction plane, axis or point or an origin datum, `{"datum": "F5"}` / `{"datum": "z"}` (a guide line or a point, see [Construction planes, axes and points as sketch references](construction-measure.md#construction-planes-axes-and-points-as-sketch-references)); `body` (optional; none for a sketch's geometry or a datum); `linked` (default false); `occurrence` and `context` (optional: geometry of another component, see [Geometry of other components](sketch-projections.md#geometry-of-other-components)); `section` (default false: a face's or a body's section curves, or the crossing points of an edge or of another sketch's curves, instead; see [Section curves in sketches](sketch-projections.md#section-curves-in-sketches)); `construction` (default false: the new curves are construction geometry, see [Projected curves as construction geometry](sketch-projections.md#projected-curves-as-construction-geometry)); `keep_source` (default false: without `linked`, the source is remembered so that the projection can be linked later; not for a section; see [Projection Link of projected geometry](sketch-projections.md#projection-link-and-reused-geometry)); `unlink_if_moved` (default false: with `linked`, geometry that a later feature moves relative to the sketch's component is projected where a sketch edit shows it, without the link, instead of refused; see [Geometry a later feature moves](sketch-projections.md#geometry-a-later-feature-moves)); `assembly_link` (default false: while the design is edited in place, a pick of the assembly around it stays linked to the assembly's file; implies `linked`; see [Assembly projections and Freeze Projection](sketch-projections.md#assembly-projections-and-freeze-projection)); `position` (a saved assembly Position, by name or id: another component's geometry picked with `occurrence` is seen where that Position puts it; implies `linked`; see [Positions of an assembly](assemblies.md#positions-of-an-assembly)) | fixed reference entities, a curve or point the same as another of the source once; a planar B-spline seen edge on is the line between its extreme points, as a conic is; a linked projection follows its source when the model changes, each entity the fresh curve of its kind most like it (`by_geometry` in its record); a projection without `by_geometry` (imports, files written before it was kept) follows only a source whose curves come back of the same kinds, in the same order and joined the same way, or the same curves listed in another order or from another start, only moved or resized (each pairs with one of its kind, none is left over and nothing tears), and otherwise keeps its geometry and warns; one that cannot follow is repaired by [Project Again](sketch-projections.md#project-again); joined to the projected geometry already in the sketch, see [Projected outlines and their offsets](sketch-projections.md#projected-outlines-and-their-offsets) |
| `sketch.project_again` | `projection` (optional: its index in the sketch's `projections`, an entity of it such as `"c4"`, or its source's name; all the sketch's linked projections that do not follow when left out), `successor` (optional: for one whose source edge is gone, one of its `candidates`, the edge on its curve that took its place, which becomes its source; the projection with that candidate when `projection` is left out) | as other edits, and `again` (one per projection: `{"source", "carried": [{"from", "to"}], "kept": [{"entity", "held_by"}], "left": [constraints and dimensions]}`: the old entities and the new ones that took their place, the old ones kept as construction references with the constraints, dimensions, patterns, offsets, texts and curves that hold them, and the constraints and dimensions that stay on them) and `warnings` (what was kept and why, curves the same as another projection's, regions later features use that change their names); undo step `Project Again in Sketch1`; refused for a projection that follows its source and for one whose source is gone (one with `candidates` asks for a `successor`); see [Project Again](sketch-projections.md#project-again) |
| `sketch.clean_up_projections` | `merge` (default true: also lines on or overlapping a collinear one) | as other edits, and `cleaned` (`[{"curve", "kept", "how", "link"}]`; `how`: `same`, `on` or `joined`; `link`: the source the removed curve followed when the kept one does not) and `warnings` (what it removed, links lost, regions later features use that change their names); undo step `Clean Up Projections in Sketch1`; see [Clean Up Projections](sketch-projections.md#clean-up-projections) |
| `sketch.clean_up_stale_projections` | none | as other edits, and `stale` (`{"removed": [curves], "trimmed": [lines], "unlinked": [sources], "kept": [{"curve", "why"}], "preview": {"removed": [{"curve", "type", "geometry"}], "cut": [{"line", "start", "end"}]}}`; `why`: `region`, `user_curve`, `constrained` or `used`; `preview`: the removed curves as they were, geometry as the `sketch` query gives it, and the pieces trimmed off lines, from the old end to the new one, for a preview to draw) and `warnings` (the same in words, and regions later features use that change their names); undo step `Clean Up Stale Projections in Sketch1`; see [Clean Up Stale Projections](sketch-projections.md#clean-up-stale-projections) |
| `sketch.insert_block` | `block` (a name or a number), `at` ([x, y] or a point, default the origin), `angle` (radians, default 0) | Insert Block: an instance, its base point at `at`; refused into the block being edited or a block that holds it; the editing commands' fields, `block`, `name`, `instance`; see [Sketch blocks](#sketch-blocks) |
| `sketch.explode_block` | `instance` (`k9`) | Explode Block: the instance becomes plain sketch geometry with its block's constraints and dimensions; see [Sketch blocks](#sketch-blocks) |
| `add_sketch_block` | `sketch`, `items` (points and curves), `name` (default `Block<n>`), `base` [x, y] (default the first item's first point), `angle` (radians, default 0) | Create Block: the selection becomes block `name` and an instance of it in place, keeping its ids and the sketch's constraints that place it (dropped when the sketch would not solve with them); undo step `Create Block Slot`; result as a sketch edit, with `block`, `name`, `sketch`, `instance`; see [Sketch blocks](#sketch-blocks) |
| `edit_sketch_block` | `block`, `sketch` and `instance` (in place) | Edit Block: opens it; result with the `sketch` it is open in and the `instance` |
| `finish_sketch_block` | `cancel` (default false) | Finish Block: the open block taken (every instance follows; `warnings` count lost constraints) or left as it was |
| `remove_sketch_block` | `block` | refused in words while it has instances in sketches or blocks |
| `rename_sketch_block` | `block` (a name or a number), `name` | a name another block has is refused |
| `sketch.axis` | `axis`: `"x"`, `"y"` or `"origin"` (anything else is refused: `unknown axis “z” (x, y or origin)`) | the entity that stands for the sketch's own axis or origin, made on demand: `entity` (its id) and `new`; one that is there is returned with `"new": false` and nothing changes (no undo step); a new one is one undo step `Axis in Sketch1` and the result also has the editing commands' fields (`entities`, `status`, …); see [Sketch axes and origin as entities](#sketch-axes-and-origin-as-entities) |
| `sketch.import_dxf` | `path` (.dxf), `unit` (of a drawing that names none: `mm` default, `cm`, `m`, `in`, `ft`), `at` (the sketch point the drawing's origin goes to, default [0, 0]), `layers` (only the entities on these layers; all when left out; a layer with nothing on it is refused) | as other edits, and `curves`, `points` (shared points made), `text_count`, `warnings`, `region_count` (the profiles the sketch has after the import); one work step `import_dxf`; undo step `Insert DXF into Sketch1`; see [DXF](import-export.md#dxf-into-sketches) |
| `sketch.import_svg` | `path` (.svg), `scale`, `at`, `angle`, `flip_x`, `flip_y`, `stroke_outline` | one work step `import_svg`; see [SVG](import-export.md#svg-into-sketches) |

### Sketch queries > The sketch query

`{"query": "sketch", "uid": "F1"}` answers:

- `warnings`: the sketch evaluation's (as the timeline's), such as linked
  projections that could not follow their sources; then the solve's
  redundant constraints, one warning per offset, pattern and the
  sketch's own for each kind it has (dimensions, constraints, fixed
  entities), counted, without ids: `An offset: 2 dimensions follow from
  the others`, `A pattern: 1 constraint follows from the others`,
  `Redundant: 1 dimension follows from the others`, `Redundant: 1 fixed
  entity follows from the others` (an offset's own are its lines'
  distances and parallels, its helpers' lengths and point-on-curve
  constraints, and its held corners; a pattern's its bindings). The
  entries are strings, the same strings as the `timeline` and `feature`
  queries'. `warning_messages` beside them says each in plain words, as
  the application shows it;

## A sketch's plane, read alone

The `sketch_plane_def` query gives what a 2D sketch's definition stores of
where it lies, and nothing of its geometry: what the selection card, the
Timeline's and the Browser's tooltips and the Sketch Palette need to say
what the sketch lies on. The `feature` query gives the same fields inside
its `def`, with every entity, constraint and dimension of the sketch: for
a dense drawing that is written out and read again at each selection of
the sketch and each entry into sketch mode.

| Query | Fields | Result |
|---|---|---|
| `sketch_plane_def` | `uid` (a 2D sketch) | `uid`, `type` (`"sketch"`), `plane` (an origin plane, a construction plane, a face), and where the definition has them `plane_link` (a plane of another component), `frame` (the sketch's own frame), `origin` (the origin chosen on the plane) and `placement` (`offset`, `x`, `y`, `angle`, `flip`, as Redefine Sketch Plane stores them; a value that follows a parameter by the parameter's name): each as the `feature` query's `def` has it. A 3D sketch, which lies on no plane, and any other feature are refused |

### Airfoils in a sketch > An airfoil from a file

- **Stored** it is `{"type": "file", "name", "points", "deviation", "upper",
  "lower"}` with the curves' control points; the `feature` query and the
  `sketch` query's `airfoils[].section` give it so, and a wing's definition
  is sent back with it unchanged. `airfoils[].values` leaves the curves out.

#### Feature definitions > reference_faces, reference_edges > Linked and detached references

The link is changed by two commands, each one undo step (`Detach <name>`,
`Link <name>`):

| Command | Fields | Result |
| --- | --- | --- |
| `detach_reference` | `feature`: a linked `reference_faces` or `reference_edges` that built at the marker | `feature`, `linked` (false), `status`. Refused in words: another feature (`only a reference of faces or edges is detached`), a detached reference (`the reference is detached already`) and one without a result at the marker (`the reference has no shape to keep: it must build at the timeline marker`) |
| `link_reference` | `feature`: a detached `reference_faces` or `reference_edges` | `feature`, `linked` (true), `status`; the kept shape is dropped and the linked curves are named as they were. Refused in words: another feature (`only a reference of faces or edges is linked to its sources`), a linked reference (`the reference is linked to its sources already`) and a link that would fail (`the reference cannot be linked to its sources: ` with the reason the feature would give); the reference then stays detached. An `edit_feature` with new sources and no `detached` links it to them |

### Profiles > Profile references after a sketch change

The main region (the piece with the most curves in common, by rule 2's
order) carries the referenced key, so that the faces made from it keep
their names (`F2:end(r{…})`); the other pieces carry their own keys. The
feature keeps its definition and succeeds with a warning, shown in the
`timeline` (status `warning`) and the `feature` query's `warnings`, as
renamed faces do ([Names after a sketch
change](core.md#names-after-a-sketch-change)): `region
r{c5[c11,c13],c11[c5,c12],…} found as r{c3[c11,c13],…} + r{c3[c11,c13],…}
after a change in Sketch1` (the current keys, the main one first); its
notice reads "a region found again after a change in Sketch1. MitCad
built from the profile it found in its place; …" ("a region found as 2
regions …" for a split one), the keys its places of kind `region` with
the sketch's uid and the stored key its `picks` ([Notices](core.md#notices)). A loft
section, one region, lofts the main piece and warns that the section was
split. Reverting the edit restores the keys and removes the warning.

### Geometry of other components > Sketch profiles of another component

`source` is the occurrence path the region was picked at (one of the
sketch's component), `target` the one the feature's component is seen at;
an empty path (the root) is left out, as in other links. The sketch is
evaluated in its own component and its frame moved into the feature's
coordinates by `T = placement(target)⁻¹ · placement(source)` at the
feature's point of the timeline, so the feature follows the sketch's edits
and both occurrences' placements. The feature and its bodies stay in the
feature's component (the active one for `add_feature`), the sketch in its
own. Without `link` a profile is its own component's, and a sketch of
another component is refused (`Sketch1 is in Support; a feature of Avant
cannot use it`); only a Sweep's or a Loft's region beside a path linked to
the same sketch gets the path's link ([Paths on another
component](linked-designs.md#paths-on-another-component)). The
`feature` query and the design file keep the link as given.

#### Feature definitions > construction_plane, construction_axis, construction_point > Display size and Keep Screen Size

- The `feature` query lists a construction plane's or axis's
  `display_size` and `display_offset` (left out when none) and
  `"screen_size": true` (left out
  when off): an edit panel reads them while the timeline is rolled back.
  The `datums` and `datum` queries list `"screen_size": true` too.

### Feature definitions > measured_parameter

- **`parameter`**: the feature's own parameter. A new one is given as
  `name = value` (or a plain value, which names it `d<n>`); the value is
  only its start, the recompute sets the measured one. Edits name it
  (`"total_length1"`, as the `feature` query's `def` gives it); another
  parameter is refused (`parameter: a measured parameter sets a parameter
  of its own; …`), and a new value for it is refused as for any
  reference. Its unit is the document's length unit, its square or cube
  for an area or a volume, its angle unit for an angle; an edit to a value
  of another kind (an area instead of a length) gives it the unit of the
  new kind.

## Construction sets

| Query | Fields | Result |
|---|---|---|
| `construction_sets` | | every set in the order added: `name`, `component`, `component_name`, `active`, `members` in the order they joined: each with `kind` (`feature`, `body`), its uid (`feature` or `body`), `name` (its current name), `type` (a feature's: `sketch`, `spatial_sketch`, `construction_plane`, …), `exists` (its item, or the feature that made the body, is in the design) and `active` (false for a feature suppressed or after the timeline marker, and a body not at the marker) |

## Selection sets

A member, in commands, in the query and in the design file:

| Member | Fields |
|---|---|
| a body | `body` (uid `F2.b0`; in commands also its name at the marker), `occurrence` (the path from the root that places it, `O1/O4`; left out in the root) |
| a feature | `feature` (uid `F5`; in commands also its name, refused when several features have it), `occurrence` as for a body |
| a component placed in the design | `occurrence` alone (its path from the root; the root itself is refused) |

| Query | Fields | Result |
|---|---|---|
| `selection_sets` | | every set in the order added: `name`, `members`: each with `kind` (`body`, `component`, `feature`), its reference (`body` or `feature`), `occurrence` (the path, `""` in the root), `path_name` (`Arm:1/Pin:2`, when placed by an occurrence), `component` (the component it is in), `name` (its current name: the body's, the feature's, the occurrence's), `type` (a feature's type: `sketch`, `extrude`, `joint`, …), `exists` (its item is in the design) and `active` (false for a feature suppressed or after the timeline marker, and a body that is not at the marker) |

### Feature definitions > Patterns of components

- `follow` (the three patterns): the copies go to the instances of an
  earlier Rectangular, Circular or Path Pattern or Pattern at Points
  (`feature`), in the component `occurrence` places (`""`: the root;
  omitted: the feature's own): at each active element `T` of it (suppressed elements
  left out, the feature's own `suppressed_elements` too, by the followed
  pattern's numbers) the copy is `W ∘ T ∘ W⁻¹ ∘ P`, `W` that
  occurrence's placement in the feature's component. A fastener set
  grouped at the original hole is so placed at every other hole and
  follows the hole pattern's spacing, quantity, suppressed elements and
  the plate's placement; none lands on the original. The feature's own
  directions, axis or path are kept but unused. A mirror cannot be
  followed, nor a pattern whose copies are scaled (`… scales or mirrors
  its copies`). The followed pattern is not a reference: deleting it is
  allowed, and the feature then fails with `the pattern the components
  follow is no longer in the design` and keeps no copies; it must come
  before the feature in the timeline. Replace Component re-points it to
  the replacement's pattern, or marks it
  ([Replace Component](linked-designs.md#replace-component)).

### Feature definitions > box, cylinder, cone, sphere, torus

- `corner` (box), `center` (the others): each coordinate a number or, like
  the sizes, a value (an expression or a parameter, such as
  `"corner": ["-L/2", "-W/2"]`), which becomes a dimension of the feature
  (slots `corner.x`, `corner.y`, `center.x`, `center.y`) and moves the
  primitive when the parameters it uses change. A plain number stays a
  number without a parameter; the `feature` query gives a value's
  parameter name.

### Commands > clone_body

| Command | Fields | Result |
|---|---|---|
| `clone_body` | `body` (it must exist at the timeline marker, in a component that can be changed) | `feature` (the copy step, a `move` with `copy` and the identity), `body` (the clone, `<feature>.b0`), `body_name`, `component_feature` (the `component_from_bodies` step), `component`, `name`, `occurrence`; undo step `Clone Body1` |

### Commands > paste_bodies

| Command | Fields | Result |
|---|---|---|
| `paste_bodies` | `bodies` (as `copy_bodies` gave them), `source` (a label) | `feature` (the new base feature), `feature_name`, `bodies` (one per copied body, in their order), `names`, `component` (the active one); undo step `Paste Screw` or `Paste 2 Bodies` |

## The tube primitive: tube

The three sizes are values (a number, an expression or a parameter) and
become the feature's dimensions (slots `diameter`, `inner_diameter`,
`height`); the `feature` query gives their parameters' names. Faces:
`<feature>:bottom` (the end disc on the plane), `top`, `side0` (the
outside) and `side1` (the bore); they keep their names when the values
change, so a fillet on the bore's edge `E{<feature>:top|<feature>:side1}`
follows a new inner diameter. Refused in words: an `inner_diameter` of 0
or less or not below `diameter` (*Inner Diameter must be above 0 and below
Outer Diameter.*), a `diameter` of 0 or less and a zero `height`; a
parameter changed into one of these fails the feature with the same words.

## Wing: a solid panel from two airfoils

The angles left out are 0. Every number is a value (a number, an
expression or a parameter) and becomes a dimension of the feature; slots
are the fields' names, the profiles' `root_profile.thickness_ratio`,
`tip_profile.camber_ratio` and so on, and `trailing_edge.thickness`. A
`_ratio` also takes a [percentage](parameters.md#ratios-in-percent). The
`feature` query gives the definition back with the parameters' names.

### Feature definitions > coil

`unsure_names` (optional, set when such a design is opened and the program
does not tell): the names that can be of either kind, a list of `feature`
(the one that holds them; the coil itself for appearances and other settings
outside the features) and `names`. They mean what they find now. Only where
a whole face of that name is another one, the feature warns that it is not
certain which was picked; [Auto Fix](core.md#auto-fix) keeps the one used
and takes the feature off the list, and picking another one ends it too. An
edit without `unsure_names` keeps the list.

### Feature definitions > boundary_surface

A new surface body of one face `<feature>:boundary`, either a filled loop
(`boundary`, Boundary Surface's Type Fill a Loop) or a network (`u` and
`v`, Type Network). Each curve entry is one of:

- the curve of a feature that makes one (`feature`;
  `FeatureDef::makes_curve`: a Blend Curve, an Intersection Curve, a Helix
  Curve, an Isoparametric Curve, a Curve on Face, an Offset Curve, a
  Composite Curve, ...), named as a path names it, one entry per feature
  ([Network curves of curve features](#network-curves-of-curve-features),
  [Fill a Loop through curve features](#fill-a-loop-through-curve-features));

#### Feature definitions > boundary_surface > Network curves of curve features

- Refused: a `feature` beside sketch curves, edges or a point in one entry
  (`a boundary curve is sketch curves, a body's edges, a feature's curve or
  a point, one of them`); a feature that makes no curve (a person reads
  that a curve of the network is a feature that makes no curve, agents
  which feature). A loop and its guides take features' curves too ([Fill a
  Loop through curve features](#fill-a-loop-through-curve-features)).

### Feature definitions > hole

  Holes go against the face, plane or sketch normal, into the material;
  `flip` turns them round (`isDefaultDirection` false). The Hole panel
  edits `face_offsets`, `plane` and `cylinder_offset` placements as they
  are (Placement From Two Edges, On a Plane, Along a Shaft), the
  distances as Edge Offset 1 and 2 or Offset. The `feature` query of a
  hole gives the number of holes it makes ([A hole's number of
  holes](#a-holes-number-of-holes)).

#### Feature definitions > hole > A hole's number of holes

The `feature` query of a hole gives `"holes"`: the number of holes it
makes. A hole on every point of its sketch (`sketch_points` with `all`)
counts the points of that sketch it takes (`placement_points`: its
points no curve uses, without construction, projected and axis points),
so that a point added in Edit Sketch counts at once; listed points count
themselves; a hole at one place counts one. Other features have no
`holes`. The Hole panel's describe line gives it for such a hole
(app/COMMANDS.md).

```json
{"query": "feature", "uid": "F4"}
→ {"uid": "F4", "type": "hole", …, "holes": 4}
```

Code: `Query::Feature` in `core/model-api/src/lib.rs` (`HoleDef::count_with`).
Test: `core/model-tests/features-holes/src/hole_count_4873_tests.rs`.

#### Feature definitions > thread > Thread libraries of one's own

- `thread_library` (`project`): `places` (each `library`, `title`,
  `folder` and `lists`: `name`, `file`, `stamp` and `sizes` as above),
  `problems`, the design's `copies` (`feature`, `name`, `library`, `id`,
  `version`, `declined`, `designation`) and `updates` (`feature`, `name`,
  `library`, `id`, `from_version`, `size`): a newer version at a use's
  origin, not a version declined, not conflicting.

**Commands** (namespace `thread_library.`, class file IO; each that writes
is one undo step that writes the files back; `project` is the project's
folder; `stamp` is a list's `stamp` as `thread_library` gave it: refused
when the file changed outside MitCad since, so it is never overwritten
silently; files are replaced whole or not at all):

- `save_size` (`feature`, `library`, `list`, `designation`): Save as Size…;
  a custom thread's evaluated major diameter and pitch, basis and
  designation (`designation` when the thread has none; refused without
  one); not class, hand, starts or other options; the feature does not
  change.

## Gear Drive

| Command | Fields | Result |
|---|---|---|
| `add_gear_drive` | `drive` (above), `name` (the drive's component; after its type without it, `Planetary Drive`, `Gear Train`, `Rack and Pinion`, `Bevel Pair`, `Worm Drive`, `Crown Drive`), `transform` (its placement in the active component, as `create_component`'s) | `component`, `occurrence`, `name`, `feature` (the first gear), `members` (`name`, `component`, `occurrence`, `feature`), `joints` and `links` (`name`, `uid`), `input` (the joint to drive: the sun's with the ring fixed or the carrier fixed, the ring's with the sun fixed, the first shaft's, the pinion's, the first bevel gear's, the worm's, a crown drive's pinion's), `contact_set`, `made`, `values` (as `gear_drive_values`), `housing` with a housing ([Housing](#housing)); one undo step `Add Gear Drive` |
| `edit_gear_drive` | `component` (the drive's component or one of its members, uid or name), `drive` | as `add_gear_drive`; one undo step `Edit Gear Drive` ([Edit in place](#edit-in-place)) |

| Query | Fields | Result |
|---|---|---|
| `gear_drive_values` | `drive` | `type`; a planetary set's `ring_teeth`, `centre_distance`, `ratios` (`ring_fixed`: sun turns per carrier turn `1 + zr/zs`; `sun_fixed`: ring turns per carrier turn `1 + zs/zr`; `carrier_fixed`: sun turns per ring turn `-zr/zs`, negative as they turn opposite ways), `fixed`, `input`, `output`, `ratio` (the fixed member's), `pitch_diameters` (`sun`, `planet`, `ring`), `outside_diameter` (the ring's); a gear train's `ratio` (input turns per output turn, negative when the output turns the other way), `centre_distances`, `shafts`, `pitch_diameters`; a rack and pinion's `pitch_diameter`, `travel_per_turn`, `rack_teeth`, `rack_length`; a bevel pair's `ratio`, `pitch_angles`, `shaft_angle`, `cone_distance`, `pitch_diameters`; a worm drive's `ratio` (`z2/z1`, worm turns per wheel turn), `centre_distance`, `lead_angle`, `pitch_diameters` (`worm`, `wheel`), `worm_outside_diameter` and `worm_length`; a crown drive's `ratio` (`z2/z1`, pinion turns per crown gear turn), `pitch_diameters` (`pinion`, `crown`), `crown_inside_diameter` and `crown_outside_diameter` (where its teeth begin and end), `max_face_width`, `pinion_axis_height` (above the crown gear's back: rim, dedendum and the pinion's pitch radius) and `pinion_face_width`; with a housing `housing` (`wall`, `clearance`); or `error` with the refusal in words |
| `gear_drive` | `component` (the drive's or a member's, uid or name) | `component`, `name`, `occurrence` (the drive's), `feature` (the first gear), `drive` (the definition), `made`, `contact_set`, `values`; refused for a component in no drive |

### Gear Drive > Housing

The result's `housing`: `name`, `component`, `occurrence`, `feature`,
`inside` and `outside` (`min`, `max`, in the drive's coordinates) and
`bores` (`point`, `axis`, `diameter`, `through`); `gear_drive_values`
gives `housing` (`wall`, `clearance`). `housing_wall` or
`housing_clearance` without `housing` is refused.

### Feature definitions > sheet_rules

It returns `{feature, status, version, rules}` with the resolved numeric
rules (`status` `valid`, `version` hex); an unavailable rule returns
`{feature, status: "unavailable"}`. Omitting `feature` returns every available
rule output as an array. It is part of MCP's read-only query interface.

### Feature definitions > sheet_bead

The body stays a sheet: the bead is kept in the sheet's state
(`sheet_state`'s `overlays`, `{"type":"bead","feature":…,"panel":{…},
"side":"front","chains":[…],"section":{…}}`, the centre lines in the
panel's chart) and pressed again wherever the panel lies, so Unfold,
Refold, a flange or a rules edit keep it. A `sheet_fold` whose line leaves a
bead on its moving side gives the bead to the moving panel (`panel` becomes
the fold's), so it folds with it. The Flat Pattern keeps the blank flat and
lists the beads (`flat_pattern`'s `beads`: `feature`, `direction` `up` when
the bead stands out of the viewed side, `outline` and `centerlines` as
lines and arcs in flat coordinates); the DXF draws them on the layer
`BEAD`.

### Queries > flat_pattern

A valid answer also has:

- `forms`: one per punch (`feature`, `form`, `"component"` for a component's
  form, `flat`, `direction` `up` when the forms stand out of the viewed side,
  `points`, and `curves` as lines, arcs and circles in flat coordinates); empty
  without forms ([sheet_punch](#sheet_punch)).

- `beads`: `feature`, `direction`, `outline` and `centerlines` as lines and
  arcs in flat coordinates ([sheet_bead](#sheet_bead)).

The browser's Flat Pattern row shows that diagnostic. The sheet's stored
diagnostics with the features' ids are its `causes` (`feature`, `message`),
for agents. Every other diagnostic is in words too: the body is "this body",
the walls a failed development names are named by their features as the
timeline names them (`SheetFlange3`, `SheetFlange3 (wall 2)`, `SheetFlange1
(bend)`), the feature of an overlay by its name; the same diagnostics with the
ids (`body F3.b0 has no Flat Pattern`, `panel F6 slot 0 does not develop flat:
…`) are its `details`, given only where they differ.

### Insert Sheet Parts > The Sheet Rules Library

**Queries** (class file IO; `project` is the project's folder):

- `sheet_rules_library` (`project`, `body`): `places` in the order This
  project, My library, Built-in, each with `library`, `title`, `folder` and
  `rules` (`id`, `version`, `name`, `category`, `material`, `rules`,
  `library`, `read_only`, `for_material`, and `file` and `stamp` but for
  built-in ones), by category and name; `problems` (`library`, `file`,
  `message`, `text`); `design`: the design's rules but a standard box's
  (`feature`, `name`, `origin`, `rules` evaluated, and `update`, the newer
  item offered); `material`: the material of `body`, or without it of new
  bodies of the active component, which `for_material` compares with.

**Commands** (namespace `sheet_rules_library.`, class file IO; each that
writes a file or the design is one undo step that takes the file back too;
the values in `rules` may be expressions and are stored evaluated; `stamp`
as the query gave it: refused when the file changed since):

- `save` (`feature`, `library`, `rules`): the design's rules `feature` with
  their values now as a new item, named as the feature or as `rules` says;
  parameters they follow stay the design's. The design's rules then come
  from that item. A standard box's rules are refused.

- `sheet_rules_library.detach` (`feature`), of the class Model, as it reads
  no file: the design's rules forget their origin and are offered no update.

## Solids that are plates: detect_sheet_parts and convert_sheet_parts

A converted body keeps its uid, name and place. It gets its component's Sheet
Rules of the same thickness, or new ones; a thickness made with a parameter
gives rules that follow the parameter. A repeated component is converted
once. The answer lists `converted` (`body`, `name`, `feature`, `rules`),
`failed` (`body`, `name`, `reason`; the others are converted all the same),
`already` (`body`, `name`) and the new `rules`.

### Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `create_component` | `name` (optional; default the next `Component<n>`), `transform` (optional; default the identity), `activate` (default true), `policy` (optional: a preset name, built in (`hybrid`, `part`, `assembly`), stored by the project's design policy or the user's own, or an object of settings over the general defaults; the general defaults when left out; [Design policy](core.md#design-policy)) | `component`, `occurrence`, `name`; `placed_in`, `instead_of`, `placement_warning` when it went beside an active component that takes no components ([Design policy](core.md#design-policy)); `first` (true) when it is the only occurrence of the component it went into ([The first inserted occurrence grounded](#the-first-inserted-occurrence-grounded)) |
| `components_from_bodies` | `bodies` (body uids) | `components`, one per body: `feature` (its `component_from_bodies`), `component`, `name` |
| `activate_component` | `component` (uid or name; `C0` the root), `opening` (default false: one undo step; true: as the document opens, with no undo step and no new revision, see [Activating and renaming components](#activating-and-renaming-components)) | `component`; with `opening` also `previous`, the component that was active |
| `rename_component` | `component` (uid or name), `name` (unique); or `formula` instead of `name` (not both): a text formula the name follows ([Names by formulas](core.md#names-by-formulas)) | `renamed_body`: `uid`, `name` of the body renamed with it, or null (always null with `formula`); with `formula` also `name` |
| `ground_occurrence` | `occurrence`, `grounded` (default true; false frees it) | none |
| `set_occurrence_visible` | `occurrence`, and `visible` or `expression` (one of the two): `expression` is a condition the occurrence is shown while it holds (`Holes == 'Yes'`, `w > 40 mm`), `""` removes it ([Bindings](core.md#bindings-values-from-expressions)) | none; undo step `Hide Plate:1` / `Show Plate:1`, with `expression` `Show Board:1 When` |
| `set_occurrence_transform` | `occurrence`, `transform`, `capture` (default false: its own placement; true: a `capture_position` feature at the marker) | `feature`: the capture, or null |
| `fold_occurrence_move` | `feature` (a `move_occurrence` feature) | `deleted`: the Move; `occurrences`: each component it moved, `occurrence`, `name`, `transform` (its own placement now, rows); undo step `Keep as Placement: Move1` |
| `copy_occurrence` | `occurrence`, `transform` (optional; default where the copied one is in its parent) | `occurrence`, `name` |
| `paste_new` | `occurrence`, `transform` (optional; default where the copied one is in its parent) | `component`, `occurrence`, `name` |
| `delete_occurrence` | `occurrence` | `deleted`: features; `notices` for the cut-scope exclusions it dropped. What a joint that goes with it placed stays where it is, with what is joined to it, a move of it on the timeline taken into account ([What stays when a joint goes](#occurrences-and-placements-in-commands)) |
| `insert_component` | `path` (a design file) or `library` (a library's component: `id`, `url` (left out: any installed library of that id), `rev` (a tag or a commit; left out: the newest installed), `component`, `config` (the row to start from; left out: the design's default row), `standard` (the standard it is named by when its row names several); [Library parts](linked-designs.md#library-parts)), `link` (default true: linked, read only; false: a copy of its design with its history), `transform` (default at the origin), `name` (default, linked: the design's component name, else the file's name, [The names of linked components](linked-designs.md#the-names-of-linked-components); a copy: the file's name; a library's component: its designation), `base` (directory of relative paths), `mount` (placed by a mount frame instead of `transform`, [Mount frames](linked-designs.md#mount-frames)), `modeled_threads` (default false; a library's component: its threads modeled, [Modeled Threads](linked-designs.md#modeled-threads-of-a-library-component)), `parameters` (linked with options: {option: a number (mm or rad), `true`/`false` for a boolean option (1/0), a text option's text, or an expression of this design's parameters}; `{}` still makes a component whose options can be set later; [Options of inserted components](parameters.md#options-of-inserted-components)), `config` (with `path`, linked: a row of the design's configuration table, alone (as `parameters: {}`) or with `parameters`; an unknown row is refused with the rows; not with `library`, whose row is `library.config`), `parts` (chosen parts of a design file: `occurrences`, paths from the design's root, and `bodies`, uids of its root's bodies; [Linked parts of a design](linked-designs.md#linked-parts-of-a-design); with `"link": false` a copy of those parts, [Copy and Paste of bodies between designs](solid-features.md#paste_bodies)), `copy_into_project` (default false: a linked file outside the project copied into it first, [Linked designs from outside the project](linked-designs.md#linked-designs-from-outside-the-project)), `show_origins` (the new component's origin and joint origins shown; left out: hidden for a library's component, shown for a design file's), `ground_first` (default false; the application's interactive inserts: a free placement into an active component with no occurrences yet is grounded as the base, [The first inserted occurrence grounded](#the-first-inserted-occurrence-grounded)) | `component`, `occurrence`, `name`, `bodies` (the new component's), `frames` (its mount frames: `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `feature` (the joint origin), `occurrence`), `joint` and `joint_name` (a mount placement's, else null), `mount` (what the placement did, as `mount_preview` answers); for a component with options (`parameters` or `config`) also `moves`, `refused` and `reused`; a link to chosen parts also `parts` (`occurrences`, `bodies`, `names`, as [Linked parts of a design](linked-designs.md#linked-parts-of-a-design) gives them); with `copy_into_project` also `copied`; `first` (true) when it is a free placement into an active component that had no occurrences; `grounded` (`occurrence`, `name`) when `ground_first` grounded it; with `modeled_threads` `cosmetic_threads` (how many of its threads stay cosmetic) and, with any, `cosmetic_threads_message` |

#### Components and occurrences > Component commands and queries > Options of inserted components in the components query

- `source_failures` is on a placed part or linked design whose source has
  features that failed while others of its bodies are here: `source`,
  `feature`, `failures` ([Failed features of a placed part's
  source](linked-designs.md#failed-features-of-a-placed-parts-source)).

### Moving items between components > Moving features into components

| Command | Fields | Result |
|---|---|---|
| `move_to_component` | `component` (uid or name; default the root); `bodies` and `features` (one new component), or `groups` (lists of bodies, a component each; not with `bodies` or `features`); none of them: everything; `name` (one component) or `names` (one per group; not both, and neither with `destination`); `together` (default false); `source_occurrence` (only with `destination`: the source's occurrence path from the root, checked against its one placement); `destination` (optional: `{"kind": "existing", "component": "C3", "occurrence": "O2/O4"}` or `{"kind": "new", "parent": "C0", "parent_occurrence": "", "name": "Housing"}`, the name optional) | `components`: per new component `component`, `occurrence`, `name`, `bodies`, `features`; with `destination` one entry, its `occurrence` the full occurrence path from the root (empty for the root), and `created` |
| `move_history_into_component` | `feature`: a `component_from_bodies` | `component`, `name`, `features` |
| `set_hybrid_assembly` | `allowed` (default true; false asks again) | |

| Query | Fields | Result |
|---|---|---|
| `move_to_component` | as the command, without the top-level `name` and `names`: `component`, `bodies`, `features`, `groups`, `together`, `source_occurrence`, `destination` | `component`, `name`, `everything`, `bodies` (the component's at the marker: `uid`, `name`), `hybrid_assembly`, `groups` (`bodies` with names, `features` with `uid`, `name`, `type`), `conflicts` (`feature`, `name`, `groups` (indices), `staying` bodies, `message`), `together` (the expanded groups, or null), `problems` (with `destination`, also its refusal reason), `destinations` (one row per placed component context, the root included: `component`, `name`, `occurrence`, `path`, `parent_occurrence`, `eligible`, `reason`, `can_create`, `create_reason`), `keep_together` (the requested boolean) |
| `feature_references` | `def` (a definition as `add_feature` takes it) | `features` it refers to, `components` they are in |

- **`move_history_into_component`** with `feature`, a
  `component_from_bodies`: the features that made its bodies go into the
  component it made, which then has their history (Paste New copies it),
  and the feature goes. Refused when one of them also works on a body
  that stays.

### Assembly datums and patterns > Freeze a datum in place

| Command | Fields | Result |
|---|---|---|
| `freeze_datum` | `feature`: a construction plane, axis or point that references other components' geometry | `feature` |

## Find Repeated Parts

| Command | Fields | Result |
|---|---|---|
| `find_repeated_parts` | `feature` (a base feature's uid), `tolerance` (mm, optional; greater than zero; default the design's join tolerance, else 0.01 mm) | `components`: `component`, `name`, `feature`, `body`, `occurrences`, `copies`; `kept`; `combines` |

A file whose parts are copies with their placements baked in (a STEP
file without an assembly, a flat export) comes in as one base feature of
many bodies, each its own B-rep. Find Repeated Parts
(`document/repeated_parts.rs`) finds the bodies of a base feature that
are copies of one another moved by a rigid motion and makes each kind
one component placed once per copy:

- **Result:** `components` (per component: `component`, `name`,
  `feature` (the `component_from_bodies`), `body` (the first body),
  `occurrences` (the first body's own, then one per copy), `copies` (the
  bodies the occurrences after the first stand for)), `kept` (the base
  feature's bodies that copy none or that a later feature names),
  `combines` (the combines whose tools it moved into occurrences).

## Joints

Joints connect occurrences and say how they may move against each other.
They are timeline features of the component they are added in (the active
one, or `component`), recomputed in order like `move_occurrence` and
`capture_position`, and edited, suppressed, reordered and deleted like
other features (`edit_feature` takes the `def` the `feature` query gives).
Joint features recompute nothing of the bodies and are never written to
the result store. They are saved as features (design file round trip);
files without them have none.

### Flex items > Flex commands and queries

| Query | Fields | Result |
|---|---|---|
| `flex` | `uid` (needed unless `preview`); `preview` (default false: true reads the previewed definition's evaluation instead, the uid left out for a previewed `add_feature`; refused when no flex item is being previewed); `frames` (default false) | [The flex query's answer](#the-flex-querys-answer) |
| `flex_items` | | every Flex item before the timeline marker, in timeline order: `{"uid", "name", "item" (its name), "type" (its origin's id, when it has one), "body", "length", "length_parameter" (the name of the parameter that holds it), "mass" (grams, when the item has a mass per length: the length in metres times the grams per metre), "warnings" (how many)}`; the rows of a cut list. The `parts_list` query's row of an item's body has the item's name as its `designation`, and `flex` (the item's uid), `length` and `flex_type` (its origin's id) beside it; the body's computed properties have its `Length` |
| `end_ports` | `feature` (optional: only that Pipe's or Flex item's), `body` (optional: only the ports of that body, the one under the pointer; only its faces are looked at), `occurrence` (optional: the path the ports' component was picked at, as a node's `on`), `context` (optional, with `occurrence`: the path `component` is seen at; its first when left out), `component` (optional, with `occurrence`: the component of the item that will use the ports, uid or name; the active one when left out) | [End ports](#end-ports) |

## Component links in copies and moves

```json
{"cmd": "paste_new", "occurrence": "O1"}
{"query": "feature", "uid": "F12"}
→ {"def": {"type": "shaft_spline", "mate": "F9",
           "mate_link": {"source": "O4/O5", "target": "O4/O6"}, …}, …}
```

Code: `core/model/src/features/feature_links.rs` (`FeatureDef::links`,
`links_mut`: one match over every feature type), `document/copy.rs`,
`document/copy/patterns.rs`, `document/copy/unique.rs`,
`document/copy/elsewhere.rs`, `document/copy/brought.rs` and
`document/copy/beside.rs` with `document/copy/beside/joints.rs`,
`document/follow_paths.rs`, `document/follow_placed.rs`,
`document/taken_in.rs`, `document/taken_in/picks.rs`,
`document/analysis_references.rs`,
`document/follow_studies.rs`, `document/held_analyses.rs`,
`document/selectable.rs`, `document/occurrence_origins.rs`,
`document/sketch_places.rs`, `placed_references.rs`, `cam/references.rs`,
`document/spatial_links.rs`. Tests: `copied_links_6459_tests`,
`moved_links_6459_tests`, `unique_links_6485_tests`,
`unique_inside_6502_tests`, `unique_beside_6505_tests`,
`placed_stores_6507_tests`, `display_states_follow_6508_tests`,
`replaced_stores_6512_tests`, `studies_follow_6512_tests`,
`taken_in_parts_6653_tests`,
`moved_analyses_6520_tests`, `display_follows_6520_tests`,
`moved_annotations_6523_tests`, `sketch_places_follow_6523_tests` and
`taken_in_placements_6659_tests` (`core/model-tests/assembly`),
`unique_flexible_6507_tests` (`core/model-tests/joints`),
`placed_picks_6507_tests`, `nest_moved_6512_tests`,
`taken_in_picks_6669_tests` and `taken_in_points_6681_tests`
(`core/model-tests/cam`),
`copied_hatches_links_6507_tests`, `moved_hatches_links_6508_tests` and
`model_refs_6460_tests` (`core/model-tests/drawing`),
`component_pattern_copy_6459_tests` (`core/model-tests/parts`), the mock
kernel.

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

## A design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or `config`
too, [Options](#options-of-a-linked-tree)) keeps the design's structure,
read only, so that its occurrence can be made Flexible
([Flexible subassemblies](assemblies.md#flexible-subassemblies))
and moves as a flexible copy does:

- **The linked component** holds the bodies of the design's root as its
  base feature (the link's `feature`; it may hold none, as the root of an
  assembly often has no bodies of its own: the base feature's
  `linked_tree` is then true), and the design's mount frames (below).

The design file records what was made for what in the link's `tree`
(`components`: `source`, `name`, `component`, `feature`, `gone`;
`occurrences`: `source`, `occurrence`, `gone`; `features`: `source`,
`feature`), by the design's uids, its `envelopes` (`detail`,
`feature`, `occurrences`) and its `options` (below); Save Component as
Design keeps it for a linked component inside the saved one. The
`components` query gives the linked component `"link_tree": true` and each
of its components `"linked_in"` (the linked component's uid). A feature of
one of its components opens the linked design's notice.

## Geometry links in the timeline

A `timeline` feature that uses geometry of another component directly has
`geometry_links`: one entry per used feature and occurrence pair,
`{"feature": "F3", "source": "O1", "target": "O2", "body": "F3.b0"}`.
`feature` is the feature whose geometry is used: for a face the feature
that made it (not the features in its name's key), for an edge or vertex
the features that made its faces, for a sketch's curve the sketch, for a
curve feature or a construction plane, axis or point that feature.
`source` is the occurrence path from the root to the used geometry's
component and `target` the path at which the using feature's component is
seen (the link's own, else the first path to it); `""` is the root.
`body` is there when the reference names the body the geometry is on (a
sketch's face, a projection's source).

## Saving a component as a design

- `references`, in timeline order: `feature` and `feature_name` (the
  feature that refers; for made bodies and joints the one outside),
  `kind` (`sketch_plane`, `projection`, `construction`, `body`,
  `made_bodies`, `cut_target`, `joint`, `point`, `axis`, `profile`,
  `path`, `mate`),
  `target` (where it points: an occurrence path's name such as `Plate:1`,
  or the component a feature outside is in), `frozen` (false: left out)
  and `message`, one line for the user (`Sketch2: its projection of
  Plate:1, frozen at its current geometry`; `Move3: its point on Plate:1,
  frozen at its current geometry`).

## Convert to Features

| Command | Fields | Result |
|---|---|---|
| `convert_derived_part` | `feature` (the `derived_part`) or `component` (the part's component: its derived part); `check` (default false: with true nothing changes, the answer says what it would make, or the refusal why not) | `check`, `component`, `features` (`uid`, `name` of each new feature, in timeline order), `history` (false: the source's bodies have no history, the part became a plain body), `bodies` (each body of the part and the body that took its place), `rewritten` (the features whose references were rewritten, by name) |

## Replace Component

| Command | Fields | Result |
|---|---|---|
| `replace_component` | `occurrence` (uid or path) or `component` (uid or name: its first occurrence); the replacement: `path` (a design file; or a STEP or IGES file, `.step`, `.stp`, `.iges`, `.igs` in any case, with `structure` for a STEP assembly; or a circuit board's `.kicad_pcb`), `library` (a library part, as `insert_component`'s, its row in `config`) or `with` (another component of the design, uid or name); `link` (a design file or library part: default true, linked, else copied with its history; a STEP or IGES file: false only; a board: true only); `parameters` (a design file or library part inserted with options, as `insert_component`'s: an open table's options); `modeled_threads` (a library part's, default false, [Modeled Threads](#modeled-threads-of-a-library-component)); `structure` (a STEP or IGES file only: `components`, the default, or `base`, as `import_file`'s); `all` (default true: every occurrence of the component; false: the one picked); `base` (the folder of relative paths; left out: the design file's); `name` (the inserted replacement's, checked as `insert_component`'s: in all occurrences it keeps its own instead of taking the old one's); `mount_setup` (a mounted component's replacement without a mount setup, [Replacing Build and mounted parts](#replacing-build-and-mounted-parts)) | `component` (the replacement), `name` (its name now), `replaced` (the old component), `removed` (true: it went, no occurrence of it was left), `occurrences` (those that place the replacement now), `references` (each origin or pick that named the old component's geometry, in timeline order: `feature`, `feature_name`, `slot` (a joint's `a`, `b`, `origin`, `from`, `to`, `row 2 (insert): a`, `origin 1`; a joint origin's direction `a: direction`; another feature's field, `projections 1`, `plane`, `bodies 2`), `matched` (`name`, `geometry`, `order`: a mount frame [paired by order](#how-mount-frames-are-paired), to be checked, or null: unmatched) and `message`, in words), `unmatched` (how many found no match), `inserted_name` (the replacement took the old component's name: the name it was inserted with, which `name` gives it; null otherwise, and when that name is only the old one numbered, `Bracket (1)`), `mount_setup_needed` (with `mount_setup: "later"`), `warnings`; with `modeled_threads` `cosmetic_threads` and `cosmetic_threads_message` |

## Mount frames

  `standard` is one of the feature's; `size` (the ring's or the key's
  size) and `length` (a key's only) are optional. A part placed `at` any
  face of a groove, an edge of one or its frame `groove` is placed on that
  frame: a ring against the far wall, on the axis; a key on the keyway's
  bottom, x along the axis. Inserted with `link`, the options named are
  bound to the groove's own parameters (`"Size": "ring_size1"`), so the
  part follows the groove when the shaft changes; an option given in
  `parameters` stays as given, and a copy keeps the design's own values.
  Without `frame`, the frame made for the groove's standard is taken.
  `size` `by_diameter` ([Placing on a hole
  frame](#placing-on-a-hole-frame)) changes nothing there: the groove
  gives the size. A groove of another standard is refused in words, so is
  `flip`. A part without such a frame, and a groove without a standard
  (`custom`), are placed as on any other face. The plan (`mount_preview`,
  `insert_component`'s `mount`) gives `groove`: `feature`, `name`,
  `standard`, `size` and `length` (mm; null without that option), or null
  elsewhere; the preview shows the part in the groove's size.

| Query | Fields | Result |
|---|---|---|
| `mount_frames` | `occurrence` (a path from the active component; empty: its own) | `component`, `frames`: the mount frames at the marker of the component the path ends in and of those placed in it, each `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `height` (when given; the number its value gives now), `system` (a grid's) or `systems` (a foot's), as the names they are now, `feature`, `occurrence` (its path name), `path`, `frame` (`{origin, x_axis, y_axis, z_axis}` in the design; inside a flexible occurrence where its joints stand now, [Frames in flexible occurrences](#frames-in-flexible-occurrences)) |
| `mount_preview` | `insert_component`'s fields (`link`, `name`, `transform` taken, not used; `show_origins` taken, not used; `parameters` and `config` configure the part as the insert does, so that its frames, their cells and its shape follow the options); `looks` (true: also what its bodies show, [What a placed part shows](#what-a-placed-part-shows)); `sizes` (true: also `sizes`, the frames whose size a hole can choose, [Placing on a hole frame](#placing-on-a-hole-frame)); `modeled_threads` (a library's component: as the insert has it, [Modeled Threads](#modeled-threads-of-a-library-component)); `properties` (true: also `volume`, of its bodies together, mm³) | the part's `name` and `frames` (each `frame` in the part's coordinates, in those options; a grid's `system` and a foot's `systems`); with `mount` what the placement would do: `frame` (with `frame_choice`, why it was taken, when that was asked for: [The frame that fits](#the-frame-that-fits)), `kind`, `joint`, `target` (`occurrence`, `path`, `geometry`, `frame_override` and `name`: side `b`), `at` (where the frame goes, in the design), `placement` (rows, in the active component), `world` (4x4, in the design), `grid` (a foot's: `feature`, `occurrence`, `path`, `pitch`, `cells`, `cell`, `footprint`, `turns`, `covers`: its cells, `height`: the grid's free height (the number its value gives now) or null, `part_height`: how high the part reaches above its foot, its foot's `height` or measured, or null), `edge` (an edge placement, [Edge to edge](#edge-to-edge); null for any other), `zones` (a foot aimed at a grid, also when refused: [A foot's cells and the grid's zones](#a-foots-cells-and-the-grids-zones)), or `problems` with the refusal (a part too tall for the grid's `height` too); with `modeled_threads` `cosmetic_threads` and `cosmetic_threads_message`; nothing changes |

### Mount Component > The mounts listed

A feature's place: the `feature` query answers `index`, the feature's
place in the timeline the user sees, as `reorder_feature` takes it.

### Mount Component > Replacing Build and mounted parts

Code: `core/model/src/document/mount_setup.rs` (`mount_setup`,
`mount_holes_on`, `mount_solid_check`, `has_mount_setup`),
`core/model/src/features/joint.rs` (`MountSpec::diameter`),
`core/model/src/build/mod.rs` (`BuildRole::Mounted`, `BuildRecord::mount`),
`core/model/src/build/part_info.rs`, `core/model/src/library.rs`
(`LinkResolver::build_parts`, `LibraryBuildPart`),
`core/model-build/src/mount.rs` (`MountBuild`: `plan_mount_component`,
`build_mount`, `build_mount_again`, `mounts_out_of_date`,
`build_mount_refresh`, `build_follow_replace`, `build_follow_replace_later`,
`build_mount_set_edit`, `build_mount_pattern`, `landing`; `screw_size_for`,
`screw_length`, `slot_nut_for`; `ProfileHole::RivetNut`, `RivetNutInput`,
`MountRivetNut`, `rivet_nut_for`, `plan_hole`, `past_end`,
`copy_refusal`, `rivet_nut_piece`,
`plan_hardware`'s reach, `hole_json`'s `rivet_nut`; `repeat_plans`,
exported as `mount_repeat_plans`), `core/model-build/src/mount_dissolve.rs`,
`core/model-build/src/mount_cell.rs` (`mount_folds`),
`core/model-build/src/cut_list.rs`, `core/model-build/src/connect.rs`
(`plan_remove`), `core/model-api/src/build.rs` (`mounts_json`,
`mount_preview_json`, `build_mount_edit`'s `pattern`),
`core/model-api/src/components.rs` (`replace_component`, `mount_setup`),
`core/model-api/src/lib.rs` (the `feature` query),
`core/vcs/src/library/mounts.rs`, `core/vcs/src/library/api.rs`
(`build_parts`). The mock kernel's `square_tube_walls`
(`core/model-testkit`) reads long boxes as square tubes for
`segment_crossings`. Tests, in `core/model-tests/build-frames/src/`:
`mount_component_4345_tests.rs` (a bracket with four 5.5 mm holes on a 40
mm profile: the joint, linked points and holes in order, the record, the
Cut List; Tapped at M5's tap drill; the preview; an edit that moves the
holes and keeps their uids; Remove; a repeat of three, each with its own
holes, one removed; Replace by a bracket of 6.6 mm holes edits them in
place, by one without a setup refused with nothing changed; screws in
every hole; refusals in words; the screw size and length rules),
`mount_rivet_nut_4373_tests.rs` (a bracket with four 5.5 mm holes on a 40
x 40 tube with 2 mm walls: the preview, 7 mm holes 2 mm deep naming the
rivet nut at points on the tube's face, four `M5 0.5-3 Steel` rivet nuts
seated on the face under the bracket lying on their heads, four M5x20
screws, the mount not out of date; the reduced head and aluminum's rows
and reach; an 8 mm wall refused in words with nothing changed; the screw
lengths), `mount_component_4374_tests.rs` (a bracket of two 6.6 mm holes
over a B8 profile's slot gets the test library's B8 T-nut in M6 under
each, on an I8 profile the screws and the warning; three brackets 100
apart edited to four 120 apart, then two, and a copy's edit of the
distance; Replace by a plate without holes set up later, its holes added
and the mount made again in place, without `later` refused; a Circular
Pattern about a standing p40's axis mounts one bracket on each side, the
holes' middles at (±20, 0) and (0, ±20), 120 up, one undo step, its set
not edited as a repeat; a Mirror across YZ one on the x- side; a Pattern
on Path along the x+ side three 100 apart as Build's repeat, then edited
as one set; a quarter turn about Y refused, nothing changed;
`build_mounts`' joint and eight features, a point moved before the joint
out of date until `build_mount_refresh`), `mount_edit_4533_tests.rs`,
`mount_dissolve_4578_tests.rs`, `mount_cell_4578_tests.rs`,
`mount_repeat_4606_tests.rs` (three from end A at 100, 100 apart: copies
at 200 and 300, each moved 100 more along the standing profile; from end
B at 300: 400 and 500, towards end A, as are the copies of a set's edit and
of a pattern; a set stored with its copies towards end B stays there when
edited; count 1 none; the mount then puts them there; 1001
refused), `mount_past_end_7311_tests.rs` (a plate 69.85 long on a tube
1000 long: ten from end A at 50, 100 apart, and five from the middle, 200
apart, refused with the copy's number by the preview, the mount and the
set's edit; the first past an end; a hole beside the tube),
`mount_face_holes_6095_tests.rs` (a plate with two face frames,
the second with the holes, and a pin's hole frame: mounted, edited and
taken by Replace on the second with its four holes; `face` and `holes`
given win; a component with one face as before; of a hinge's two leaves in
one plane the first with its own holes, all of them when the joint has no
travel);
`cli.build_mount_end_b_sides` (three from end B on each of the four sides
of a tube joined from another's side, the real kernel: centred on the side,
every hole through the near wall) and `cli.mount_end_b_reported` (the
fifth tube of a reported frame);
`cli.pneumatic_cylinders_library` (the library's foot and flange on a
profile without a setup step); `cli.build_mount_mesh_refused`
(`tools/cli/tests/build_mount_mesh_refused.json`, the real kernel: a
block written to STL and read back into a component is a mesh, and its
mount setup is refused in words).

## Paths on another component

A Pipe's path, a Sweep's (and a Surface Sweep's) path, guide rails and
auxiliary curve, and a Loft's centre line, rails and auxiliary curve may
run along curves of another component: a curve feature (`{"feature":
"F12"}`, a linked skeleton's Curve Through Points among them), a 3D
sketch's curves (`{"spatial_sketch": "F8", "curves": [...]}`) or a
sketch's curves. Each such sketch or curve feature is named, with the
occurrence it was picked at, in the feature's `datum_links`, as a Curve
on Face's ends ([Curve on Face's ends at other components'
curves](sketch-3d.md#curve-on-faces-ends-at-other-components-curves)) and
a construction feature's datums are:

- A Sweep's `profiles` region and a Loft's `profile` section of another
  component's sketch, given without a `link` of their own beside a path
  that `datum_links` links to the same sketch, get that link when the
  feature is added or edited, and when a design saved so is opened: the
  region lies where the design shows the sketch, as the path does, a
  surface sweep's `curves` beside it too, and the `feature` query shows the
  `link` on the region. From then on it is the region's own link. A
  region of the feature's own component's sketch gets none and stays where
  it is, also where a path runs along that sketch seen at another
  occurrence of the component. A loft that would have one region as two
  sections so is refused (`section 2: it is listed more than once`); a
  design saved with one opens, both sections at the one place.

### Modeled Threads of a library component > The threads of linked bodies

`{"query": "threads", "linked": true}` gives the cosmetic threads of the
bodies made in other designs (linked designs, library components, also
inside other components), which the query's own list does not have.
`"bodies": ["F3.b0"]` asks for these bodies only; it is refused without
`linked`. The answer is a list of the query's fields: `feature` (the one
that made the body here), `name` (the thread's in its own design), `body`,
`linked` (true), `standard`, `designation`, `class`, `right_handed`,
`modeled` (false), `major_diameter`, `minor_diameter`, `pitch`, `internal`,
`start`, `end`, `radius`, `face` where the thread's face is known here, a
multi-start thread's `starts` and `lead`, and a tapering one's `taper`,
`start_major_diameter`, `start_minor_diameter` and `taper_from_end` (false:
`start` is the end it starts at).

### Mount Component on a flat face > Failed features of a placed part's source

- The feature that holds the placed component's bodies (a derived part, or a
  link's base feature) has a warning for each failed feature: "<feature> in
  <source> could not be built: <reason>". The source is named by the library
  part's designation or name, else by the design file's name without its
  ending. They are among the feature's `notices` in the `timeline` query and
  its `warnings` in the `feature` query, and stay while the source fails.

- The `components` query gives the component's `source_failures`:
  `source`, `feature` (the feature here that warns) and `failures` (each
  `feature`, `message` and, where it says more, `detail` with the source's
  names and ids). Left out when nothing failed.

### Picks on drawing views > What a click takes

Each answer (the click's and each choice) names what it took: `seam: true`
for a seam or a point of one, `rim: true` for a whole circle's rim point,
`feature`, the feature that made the round face (a cylinder or a torus)
the pick is of or bounds (`Hole1` for a hole's circle, centre, rim point
or seam), and, in `choices`, `undrawn`: `hidden` or `tangent` for what
the view leaves out (a hidden tangent line is `tangent` where the view has
no tangent edges; a round face is `hidden` where an outline lies on a
hidden line the view leaves out, also with a tangent line there, else
`tangent`). The application names its hover and its pick list by them
("Hidden edge of Plate", "Tangent edge point of Plate"); [app/COMMANDS.md](../../../../app/COMMANDS-3.md#drawing-picks-a-round-face-only-where-the-view-draws-it-mitcad3615).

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

#### Annotations on drawing views > Picks on drawing views > What a click picks

A plain click takes only what the view draws, for every `type` and
`want` but `snap`:

- **Words in the answer**: `seam: true` for a seam or a point of one,
  `rim: true` for a whole circle's rim point, `undrawn` for what the view
  does not draw (`hidden`, `tangent`, or `left_out` where the view's own
  line choice leaves it out, `shown: false`), `feature`, the name of the
  feature that made the round face (a cylinder or a torus) the pick is of
  or bounds (`Hole1`), so that the application can name a centre and a
  point beside it differently ("Hidden edge of Plate").

### Drawing annotations' commands and queries > `drawing_pick`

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

### Import and export > STEP assemblies as components

A STEP file whose product structure places parts (two placed parts or
more in all) comes in through `import_file` as components unless
`"structure": "base"` (code: `core/model/src/exchange/assembly_import.rs`,
the reader `geometry/io` `read_step_structured`, the kernel's
`read_file_structure`):

- The result: `uid` and `name` of the first part's base feature,
  `bodies` (every part's, once), `"structure": "components"`,
  `components` (in the order they were made: `uid`, `name`,
  `occurrences` (uids), `feature` (the base feature, null for an
  assembly), `bodies` (count)), `occurrences` (the count placed), and
  `warnings` when something was left out. A file without such a
  structure, and `"structure": "base"`, give the result of one base
  feature, without `structure`.

### Import and export > Base features from shapes

An importer that builds bodies itself adds them without files:

- `Document::import_f3d(path, json)` imports the bodies of an .f3d/.f3z
  file without history, one base feature per body (`{"history": true}`
  also takes the `.smbh` blobs, `{"owners": true}` bodies of which only
  faces are saved, `{"text": true}` returns a summary instead of JSON;
  the import with the timeline: [.f3d import with the
  timeline](#f3d-import-with-the-timeline)). The file's mesh bodies come
  in after them, one base feature each, placed as the import with the
  timeline places them, with the physical material and appearance their
  records name; the report's `meshes` lists each: `source` (its
  container), `triangles`, `feature` (and `feature_name`, as the bodies
  in `imported`), `bodies`, `appearance` and `material` (the body's ids,
  null where none came in), or `error` for one that could not be read;
  `mesh_gaps` says what of their materials and appearances did not come
  in. The import is one undo step.
  `mitcad::bridge::f3d_bodies` (`core/cpp/bridge/exchange.hpp`, also
  callable from Rust) builds the bodies of an .f3d file into a
  `ShapeList` with their blob, record and build report.

### Import and export > The import's outcomes on the timeline

A feature with a note has the status `warning` while it builds (the
note first in `error`, before its evaluation's warnings); a placeholder
stays `suppressed` with the note as its `error`; a failed feature shows
its error. The `timeline` and `feature` queries give the note as
`import`. A command that changes the feature's definition or one of its
dimensions (the parameters it owns) clears the note when the feature
then does not fail; renaming, suppressing and moving it do not, and undo
brings the note back. The notes of partial items and fallbacks are in
plain words ([Notes in plain words](#notes-in-plain-words)).

#### Import and export > FreeCAD import (.FCStd) > The FreeCAD import's result

The result: `file`, `design` (the document's label), `items` (objects),
`bodies`, `counts` (objects per outcome: `body`, `component`,
`occurrence`, `parametric`, `partial`, `fallback`, `included`,
`skipped`) and `report`:

- `sketches`: per sketch `object`, `label`, `outcome`, `feature`,
  `component`, `plane`, FreeCAD's `geometry` and `constraints` counts,
  MitCad's `entities`, `mitcad_constraints`, `dimensions`, `error` of the
  solved points, `dropped`, `notes`, `dimension_sources`, `expressions`,
  `shape` against the stored shape, and the profile curves' `edges`,
  `length` and world `center`;

#### Import and export > .ipt import > Options and result of the .ipt import

The command's result: `file`, `design` (the part number), `bodies` (the
number imported) and `report`: `format` (`ipt`), `part_number`,
`material`, `mitcad_material` (the material set, or null), `release` (the
release that saved the file, as it says), `units` (the document's new
length unit, or null) and `unit_code`; `records` (each B-rep record:
`source`, `asm_version`, `bodies`, `history_states` (the states of the
ASM history the record carries), `truncated`); `imported` (each body:
`source` `<segment>#<record>/<body>`, `solid`, `valid` (OCCT's checker),
`volume`, `raw_volume` (before the solids were oriented), `area`,
`faces`, `issues`, `messages` (the builder's, with what the checker
finds wrong), `feature` (its uid; with the history the feature that made
the body), `feature_name` (its name for a person, the one the import
report dialog shows), `bodies` with `uid`, `name`, `kind`; with the
history it lists the document's bodies after the replay); `skipped`
(bodies not built: `source`, `error`); `geometry` (the import of the
stored bodies only: `bodies`, or why there are none: `none` in the file,
or listed bodies `not found`); `warnings`; `seconds` {`read`, `build`};
and with `reference`, `reference`: `file`, `step_solids`, `solids`
(pairs: `step_body`, `step_volume`, `step_area`, `body`, `name`,
`volume`, `area`, `volume_difference`, `area_difference`),
`unmatched_step`, `unmatched_bodies`, `max_difference`, `max_relative`,
`valid`, with `deviation` `max_deviation`, and `pass` (every STEP solid
and every imported solid matched, all within `max_relative`, every
imported solid valid).

#### Import and export > .rvt import > The .rvt import's result

The command's result: `file`, `design` (the family's name, else the
file's), `bodies` and `report`: `format` (`rvt` or `rfa`), `kind`
(`project`, `family`), `release` and `build` (from `BasicFileInfo`),
`family` and `family_categories` (a family's `PartAtom`),
`external_files` (linked models and other files by name: `name`, `kind`,
`element`), `preview` (`bytes`, `size`), `schema` (`classes`,
`id_width`, `unknown_encodings`), `elements` (`declared`,
`with_records`, `walked`, `read_in_part`, `not_read`), `levels` (`id`,
`name`, `elevation` mm), `materials` (count), `import` (projects:
`levels` with `id`, `name`, `elevation`, `component`, `feature`, `link`,
`features`, `bodies`, `meshes`, `boxes`; `features` and `built` (elements
built as features, by kind), `fallbacks` (elements of those kinds that
came in as meshes or boxes), `reference`, `reference_agree` (the
reference's solids agreed with, by IFC class) and `reference_unmatched`
(its walls, slabs, roofs, columns, beams and members no feature agrees
with, and why), `bodies`, `meshes`, `oriented_boxes`, `boxes`,
`level_planes`, `grid_axes`, `grid_arcs`, `appearances`, `links` (`id`,
`file`, `found`, `component`, `elements`, `note`), `categories`,
`left_out`, `by_elevation`, `not_built`, `memory_low`, `warnings`, and
`geometry_meshes` and `geometry_triangles` (meshes of the geometry the
file keeps), `reference_bodies`, `hidden_boxes`, `curtain_walls`,
`railings`, `group_copies`, `openings_cut`, `openings_missing`,
`openings_missing_lines`, `times` (where the import's time went: the
seconds of each step it went through, by the step's name: `read`,
`reference`, `linked_models`, `levels_and_grids`, `plans`,
`kept_geometry`, `prepared_items`, `feature_batches` and of it
`feature_evaluation` (summed over the threads, so it may be more than
the batches took), `checks`, `results`, `fallbacks`, `group_copies`,
`base_features`, `properties`, `links`; `mitcad_import_rvt::TIME_STEPS`
says what each holds; `rvt.corpus` prints them, and the application logs
them with its import process's other parts, `Import times of <file>: …`),
and `elements`: a line
per element (`id`, `link`, `global_id`, `kind`, `category`, `name`,
`level`, `outcome` (`features`, `mesh`, `reference body`, `box`,
`parts`, `not built`), `features`, `bodies`, `volume`, `checked_against`,
`reference_volume`, `volume_difference`, `box_difference`, `hidden`,
`notes`)), `warnings` and `seconds`.

#### Import and export > .sldprt and .sldasm import > .sldasm mates as joints

- **Report** (`report.mates`): `read`, `in_joints`, `joints`,
  `not_mapped`, `sides_on_faces` and `sides` (of the joints made), `made`
  (`name`, `kind`, `mates`, `feature`, `on_faces`, `offset` mm when not
  zero, `turn_held`), `items` (per mate: `name`, `kind`, `outcome`
  `joint` or `not mapped`, `joint`, `note`: why not, in words),
  `sub_assemblies` (the same per sub-assembly with mates, with
  `assembly`). The text report's line `mates: N read, M in K joints
  (kinds), L not mapped; frames on faces: F of S sides` and a line per
  mate not mapped.

### Point clouds > Reconstruct a mesh from a point cloud

A closed mesh of a cloud as a new mesh body (a base feature, its body
`<name> Mesh`, `source` the cloud's name) in the cloud's component, of
the points in that component's coordinates (a cloud of more than 500 000
points thinned evenly; a full import's display sample). The mesh tools
then work on it. The steps (`point_cloud_tools/reconstruct.rs`):

| Command | Fields | Result |
|---|---|---|
| `reconstruct_point_cloud` | `name`, `detail` (64, 8 to 256), `neighbors` (12, 3 to 100) | `feature`, `body`, `body_name`, `points` (used), `vertices`, `triangles`, `cell_mm`, `shells`, `dropped_shells` (away from the points), `small_shells` (bubbles under four cubes across), `closed` (every edge shared by two triangles, once each way), `volume_mm3`, `mean_deviation_mm` and `max_deviation_mm` (the cloud's points' distances from the mesh, of at most 20 000). Undo step `Reconstruct PointCloud1` |

### CAM: Drill and holes > The holes of a setup's bodies

- `feature` and `feature_hole`: the Hole feature of this design that made it
  (by its faces' names, a copy's or a thread's piece's too) and the hole's
  index there; left out for a linked or library part's hole. `thread`: the
  thread the design has on it ([The threads CAM reads from the
  design](#the-threads-cam-reads-from-the-design)) `{designation ("M6x1 - 6H",
  " LH" when left handed), major, minor, pitch, hand: right|left,
  modelled, depth (from the hole's start; null: the whole wall), tapers}`,
  else null. A hole whose thread (a Hole or a Thread feature's) took all or
  a part of its drilled wall (a modelled thread, a cosmetic one that
  tapers, an undercut) is found by the bore measured before the thread: one
  step from its start to its bottom at the drilled diameter. `faces` names
  the piece of the wall that is left, or the wall it was when none is. So
  are the copies: those of a pattern or a mirror of the hole and its Thread
  feature, and those a pattern, a mirror, a copying `move` or a `derive`
  makes of the hole with its body, a scaled one at its own size
  (`Document::threaded_bores`). The bore goes with its body through a
  `move`, an `align`, a transfer to another component and a `scale` after
  the thread: wider by the scale across its axis and longer by the one
  along it, left out where it is not round any more. `thread` is the one
  the `threads` query lists there, at the size it has in the scaled body
  ([The thread of a body scaled after
  it](core.md#the-thread-of-a-body-scaled-after-it)). An uneven `scale`
  that puts a face of a body out of round keeps all its faces as splines:
  those that lie on a cylinder or a cone are read as that, so a plain hole
  of a cut circle is found too. A bore
  goes on to the body its body was joined to by a `combine` or another
  feature, a tool of another component where the join read it, and has the
  moves and scales of each body while it was on it. A hole through two bodies
  that were joined is one hole; threaded in the upper one only, its
  `thread` is as deep as that one. A counterbore, a countersink or a
  lower face that a later feature cut over it ends the bore there, and so
  does a joined body that fills its end (a boss sunk into its plate). The bore
  is taken only
  while it is still in the body (empty out to its wall, material around
  it): not after a later feature filled it or cut a wider hole all along it,
  nor when the kernel cannot tell.

### BUILD: profile assemblies > End caps

- `build_end_caps` lists the design's end `caps`: `component`,
  `feature`, `member`, `end`, `direction`, `thickness`, `inset`, `ratio`,
  `chamfer`, `designation`. With `ends` and a `thickness` (and the other
  fields of `build_end_cap`) it also previews them without changing the
  design: `plates` (`component` and `end` of each member's end, `cap`:
  the cap there already or null, `outline`: the plate's points round its
  start face in the design's coordinates, arcs in short lines; `along`:
  the vector across its thickness; `size`, `thickness`, `area`, `disc`)
  and `problems` (`component`, `problem`: each refusal in words, with the
  member it is about).

## Living Hinge

- **What it says.** The remarks (`remarks` of the preview, the `timeline`
  and the `feature` query): `95 slits (rows: 27, whole: 41, shortened: 26, run
  out: 28)` (`1 slit (rows: 1, …)` for one), and where the slits go through a
  plate of one thickness `t`,
  `the slits close at an inside radius of 9.75 mm and an angle of 206.3°`:
  the radius `t pitch / (2 slit_width) - t / 2` at which the two sides of a
  slit meet, and the angle `2 rows slit_width / t` they all close at. That
  is the slits' geometry, not what the material takes.

## Piping

- `build_piping_ends`: the pipe ends in the active component and in what
  is placed in it, a mount frame with a pipe thread and no `port` among
  them: `ends`, a list of `occurrence`, `path_name`,
  `component`, `frame`, `feature`, `free`, `size`, `joint`, `side`,
  `wall`, `class`, `standard`, `diameter`, `shape`, `material` and `at`.
  An end is not free when a joint is on it or on another joint origin of the
  same end (on its axis, pointing the same way, from the rim to its insertion
  depth: a socket joined at its stop), when a pipe runs to it, or when it is
  such a pipe's far end. The ends of a component made of several have the
  path to the one they are in.

## Another part for placed profiles

The answer:

| Field | |
|---|---|
| `changed` | `part`, `config`, `parameters`, and what the other fields changed |
| `components` | each component: `component`, `name`, `changed`, `warnings` (a length outside the new part's limits, an option its rules moved) |
| `unmatched` | what has no counterpart: `feature`, `name`, `field` (which of its references; `length` for a bound length that no longer ends on anything) and `reason`, in words. The feature stays and fails until it is given other geometry; it is never moved to another face unasked |
| `warnings` | about what is on the profiles: a connector, a fastener or a cap whose `build` block does not list the new part's system stays where it is and is named here |

## Deleting Build operations

- With `occurrence` (a path, a uid or a name), `feature`, `point` (in the
  component's coordinates) or `end` (`a`, `b`): the operations there, the
  most particular first (what made the thing, an end's treatment, what a
  picked component belongs to) and a whole of several members last. Empty for
  a plain profile.

- `delete`: what goes, in the order it is deleted; `kind` is `component`,
  `member` (a Build part), `body`, `feature` or `operation`, and a frame along
  sketch lines has `profiles`, how many. `with` is the
  place in this list of another that takes it along: it is not deleted a
  second time.

- `stays`: the parts that stay and change: `freed` (no longer placed on
  `of`), `length` (its length no longer follows `of`), `squared` (its end
  `end` is square), `unmounted`, `hole` (another connection needs `feature`).

## Frame plates

**Queries.** `build_frame_plates` lists the design's `plates`:
`component`, `feature`, `lead` (the plate a second one goes with), `kind`,
`member`, `end`, `other`, `other_end`, `designation` (`Plate 120 x 120 x
10`), `size`, `area`, `holes_text`, `thickness_mm`, `fields` (the
command's fields, lengths as their expressions), `given` (its `bolts`,
`fit`, `offset`, `spacing` and `standards_region` as they were given) and
`bolts`. With
`input` (the fields of `build_frame_plate`) it also previews without
changing the design: `preview`, each place with `component`, `name`,
`end`, `other`, `existing`, its `plates` (`outline` and `holes` as points
in the design's coordinates, `along` the vector across the thickness,
`size`, `thickness`, `area`), `warnings`, `hole_problems` (`text` and the
point `at`) and `bolts` (`size`, `length`); and `problems`, each refusal
with the `component` it is about and its `text`.

## Copes

`build_end_meets` gives each end its `cope`, null when it comes to no
member: `components` (what it is or would be cut to), `coped`, `gap`,
`angle` (between the two, radians) and `problem` (why it cannot be coped,
in words, else null); its joint's `condition` is then `cope`.
`build_parts` gives a member its `copes` (`{"a", "b"}`: `feature`, `to`,
`gap`, `angle`). `build_cut_list` gives a coped member's row `coped`
(`{"a", "b"}`: the angles, radians) and as its `length` the one to saw:
the longest side.

## Folders of sketches and construction

- The `timeline` and `feature` queries list `"folder"` for a feature in one
  (left out otherwise), `datums` and `datum` for construction geometry.

## Topology studies

| Command | Fields | Result |
|---|---|---|
| `make_simulation_topology_body` | `name` (the study), `threshold`, `smoothing` (the study's when left out) | `mesh_feature`, `feature`, `body`, `body_name`, `triangles`, `volume`, `dropped`; undo step `Make Body from Arm` |

## Linked wings

`simulation_surfaces` gives each surface's `linked`: null, or `feature`, `name`
and `type`, `occurrence`, `controls`, and `bodies`, those that weigh as this
surface now.
