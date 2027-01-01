{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sketch.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sketch.json)

Sketch queries

## Native reference text

Sketch queries

| Query | Fields | Result |
|---|---|---|
| `sketch` | `uid` | the sketch's definition with its last solve: `uid`, `name`, `plane`, `frame`, `solved`, `error`, `warnings`, `entities` with solved geometry, `constraints`, `dimensions`, `texts`, `patterns`, `offsets`, `regions`, `dof`, `fully_constrained`, `redundant`, `conflicts`, `order`, `steps` and more; see [The sketch query](#the-sketch-query) |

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

## Failed features in command results

- `edited`: the command added the feature or edited it: its definition,
  suppression or component changed, or it is the `uid` of
  `edit_feature`, `suppress_feature` or `reorder_feature` or the `sketch`
  of a sketch command (an edit of a dimension's value changes no
  definition);

## Queries

| Query | Fields | Result |
|---|---|---|
| `document` | | `features`, `marker`, `bodies` (count), `undo`, `redo` (labels or null), `redo_revision` (the revision of the state Redo brings back, which no other state had, or null), `undo_depth`, `pose_undo` and `pose_redo` (a drag's pose that comes first, only while there is one: [The history of drag poses](assemblies.md#the-history-of-drag-poses)), `units` {`length`, `angle`, `length_display` ([Fractional inch display and input](#fractional-inch-display-and-input)), `sketch_length_decimals` (the places of sketch lengths in the design's unit), `sketch_length_decimals_by_unit` (the places of every length unit by its symbol, 4 for one without a choice), `sketch_length_trim`, `sketch_angle_decimals`, `sketch_angle_trim` (`set_units`)}, `warnings` (what loading the file changed, such as renamed parameters), `revision`, `modified` (not the state last marked saved), `names_replaced` (true, only while the design is modified by nothing but its opening: [`mark_saved`](documents.md#undo-revisions-and-the-saved-state)), `display` {`origin`, `isolated`}, `export_on_save` (the formats a save writes too, only while any is ticked: [Export on Save](import-export.md#export-on-save)); with components `components`, `occurrences` (counts), `active_component` |
| `timeline` | | `marker`, `entries` and `marker_entries` (when any: when components were made and copied, [When components were made and copied](assemblies.md#when-components-were-made-and-copied)), `groups` (when any: `name`, `features` in timeline order, `folded` true for one the timeline shows folded at first, a frame along sketch lines' ([A frame along sketch lines](build.md#a-frame-along-sketch-lines))) and `features`: `uid`, `name`, `type`, `suppressed`, `status` (`ok`, `warning`, `error`, `suppressed`, `rolled_back`, `pending` before the first recompute), `error` (only the error of a failed feature; null otherwise), `level` (`error`, `warning`, `info` for an import note alone, or null), `acknowledged` (true for a warning the user acknowledged, left out otherwise; see [Acknowledged warnings](app-and-agents.md#acknowledged-warnings)) and `notices` (when any: the error, the warnings and the import note with their levels; see [Notices](#notices)), `import` (what the importer said about it, when it did: a fallback, a partial item, a placeholder; see [The import's outcomes on the timeline](import-export.md#the-imports-outcomes-on-the-timeline)), `component` (when not the root), `made_component` (for a feature that makes a component, a new-component operation or Component from Bodies: that component, which its bodies are in; the timeline marks the feature in its colour; see [Features that follow an operation change](#features-that-follow-an-operation-change)), `made_components` (all the components the feature makes, a list also of one; `made_component` is left out when there are several, [New Bodies and New Components](solid-features.md#new-bodies-and-new-components)), for a sketch before the marker `dof` (0 when fully constrained) and `project_again` (how many of its linked projections [Project Again](sketch-projections.md#project-again) repairs; left out when none), for a sketch or construction feature `visible` and `visible_set` (its light bulb was set) and `folder` (when [in one](app-and-agents.md#folders-of-sketches-and-construction)), for a feature that uses sketches `sketches` (their uids in timeline order: profiles, paths, guides, curves or points it refers to, also while it is suppressed or after the marker; the browser lists the feature under each), for a [curve feature](sketch-3d.md#curve-features) `curve_feature` (true; left out otherwise) |
| `feature` | `uid`, `brief` (optional, false: a sketch's `def` without what it draws, see [A sketch's brief definition](#a-sketchs-brief-definition); a base feature's without its bodies' geometry data and control cages, see [A base feature's brief definition](#a-base-features-brief-definition)) | `uid`, `name`, `type`, `suppressed`, `status`, `error` (only a failure), `level`, `notices` (when any), `visible`, `visible_set`, `folder` (a sketch's or construction feature's, when [in one](app-and-agents.md#folders-of-sketches-and-construction)), `warnings` (when any; also as notices), `import` (the import note, when any), `missing_profiles` (when any: the `profiles` references of its definition that no region of their sketch shares a curve with any more, `{"sketch", "region"}`; an edit panel leaves them out), `def` (parameters by name) |
| `parameters` | | `name`, `expression`, `unit` (`""` for unitless), `value` (mm or rad), `text` (the value in its unit, `"12.5 mm"`), `number_text` (the same without the unit, `"12.5"`; a text parameter's text), `shown_expression` (the expression as the parameters table shows it: the number alone when the expression is one literal in the parameter's own unit, `"10"` for `10 mm` in a millimeter parameter, else the expression as written), `comment`, `kind` (`user`, `model`, `reference`: a driven dimension's, read-only, `linked`: a linked skeleton's, read-only), `owner` (the feature of a model or reference parameter), `dependencies` (names its expression and its limits use), `favorite` and `published`, `type`, and when set `published_own`, `type_set`, the form fields, `overridden` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)), `group` (a user parameter's group, only when it is in one; [Parameter groups](parameters.md#parameter-groups)); for a user parameter something uses `used_by` (what keeps `delete_parameter` from deleting it, in words: features, bindings, CAM setups and operations, `a sketch dimension of the drawing <name>` and `a dimensional constraint of the drawing <name>` (of a component's drawing with ` in <component>`), `the rule <name>`, `the configurations`, and the parameters whose expressions use it, a feature's as `d1 of the feature Extrude1`); with limits also `limits`, `unclamped`, `unclamped_text`, `unclamped_number_text` (without the unit), `limited`, `limit_message`, `limit_references`, and `intrinsic` for a feature's own limits ([Parameter limits](parameters.md#parameter-limits)); for a driven dimension of a linked projection of a linked design's circle or arc `source_parameter` and `source_component` (the parameter that drives that curve there and the linked component's name; [Linked parameter of a driven dimension](linked-designs.md#linked-parameter-of-a-driven-dimension)); for a `linked` one `source_parameter`, `source_component` and `source_gone`, and `group` under the component's name ([A linked skeleton's parameters](linked-designs.md#a-linked-skeletons-parameters)) |
| `parameter_groups` | | `groups`: every group of user parameters, a parent before its subgroups, in the order they were made: `path`, `name` (its own), `parent` (`""` at the top), `parameters` (the names in it, not in its subgroups), its form fields ([Parameter groups](parameters.md#parameter-groups)); `order`: the top level's |
| `form` | none: the design's own form; or `values` alone: the design's own form with these values tried, as the `configure` command takes them (`null`: the formula back); or `component` (or `occurrence`): an inserted component's, with optional `parameters` (values to try, as `set_component_parameters` takes them; null: the row's value) and `config` (a row of its source to try instead of its own); or `library` and `values` (as `insert_component`'s `parameters`): a library part's before it is inserted ([Options of inserted components](parameters.md#options-of-inserted-components)) | the design's form: `fields`, `sections`, `rows`, `row`, `problems` ([Parameter forms](parameters.md#typed-parameters-and-parameter-forms)); with `values` the form they would give, with the cascade's `moves` and `refused` (the rule that refuses them, or null) as `configure` answers them, without computing the design; a component's: the source's form in the component's values, a bound field `driven` with `bound` and `parameter`, and `parameters`, `config`, `row`, `designation`, `error`, `variants`; a library part's: the form with `moves`, `refused`, `library`, `rev`, `component`. Nothing changes |
| `evaluate` | `expression`, `kind`: `length` (default), `angle` or `unitless`; `parameter` (optional, [Parameter limits](parameters.md#parameter-limits)) | `value` (mm or rad), `text` (in the document's unit, `"40 mm"`), `references` (parameter names used), `expression` (with decimal points: `"d1 * 1,5"` gives `"d1 * 1.5"`); with `parameter` also `limited`, `limited_value`, `limited_text` |
| [appearances](app-and-agents.md#appearances) | | the library's and the document's appearances: its entry in [Appearances](app-and-agents.md#appearances) |
| `appearance_image` | `id`, `map` (`base_color` default, `normal`, `roughness`, `metalness`, `occlusion`) | an embedded image of an appearance's texture set: `data` (base64), `format`, `sha256` ([Textures](app-and-agents.md#textures), [Texture map sets](app-and-agents.md#texture-map-sets)) |
| `render_settings` | | the document's render settings, every section and field ([Render settings](app-and-agents.md#render-settings)) |
| `bodies` | `properties`, `volumes`, `versions`, `bbox`, `bbox_known` | `uid`, `name`, `component` (when not the root's), `visible`, `material`, `appearance`, `face_appearances` ([Appearances of faces](app-and-agents.md#appearances-of-faces)) (when set), `print_appearance` ([Print appearances](printing.md#print-appearances)) (when it has one), `kind` (`solid`, `sheet`: a surface body, faces or open shells without a closed solid, `mesh`, `empty`; for every body, by which the Browser draws a body's icon; none from a kernel that cannot tell), `mesh`: true for a mesh body ([Mesh bodies in surface operations](import-export.md#mesh-bodies-in-surface-operations)); with `"properties": true` also `volume`, `area`, `center`, `bbox` {`min`, `max`} (in the component's coordinates), `faces`, `edges` (counts); with `"volumes": true` only `volume` (cheaper); with `"versions": true` also `version`, the shape's version as 32 hexadecimal digits, which changes whenever the body's shape does (MCP's command results list the bodies a command changed); with `"bbox": true` also `bbox` without the other properties (the boxes in MCP's `changes`), measured beside each other, except for the bodies `bbox_known` names ({uid: version}) at their current versions (MCP's snapshot after a command measures only the bodies it added or changed) |
| `profiles` | `hashes`, `sketch` (optional: a sketch's uid or name, as [Feature names are not unique](#feature-names-are-not-unique) reads it; only that sketch's regions; a name or uid no sketch has is refused), `measures` (optional: each region's `area`, `center` and `box`; MCP asks for them), `point` (optional, `[u, v]` in sketch coordinates: only the region that holds it), `texts` (optional, false: which regions are the letters of a sketch text) | `sketch`, `sketch_name`, `component` (the sketch's component, `C0` for the root's; the profile commands take a region by themselves only of the active component), `region`, `consumed` (an extrude uses it), `face_bounded`: true when an implicit supporting-face boundary participates; `outline` (whether the region is in its sketch's outline set, false for a hole's disc; left out for a face-bounded region and for a sketch whose closed curves cross) and `curves_cross` (true on every region of a sketch whose closed curves cross, see [The outline set](sketch-projections.md#the-outline-set)); with `"hashes": true` also `hash` (16 hex digits of the region's geometry and sketch frame: the same while the profile's face would be the same); with `"measures": true` also `area` (mm², the outer loop less the holes, exact on its curves: lines, arcs, circles, ellipses, elliptical arcs and splines) and `center` (its centre of area, `[u, v]`, exact too) and `box` (`[[u, v], [u, v]]`, its least and greatest corner; a curved edge's from points along it); with `"texts": true` also `text_ink` (the ids of the texts, `["t5"]`, whose letters' strokes the region is or is a piece of) and `text_openings` (those in whose letters it is an opening), each left out when there is none and for a QR code, see [A whole sketch text as one profile](sketch-projections.md#a-whole-sketch-text-as-one-profile); `point` decides on the curves themselves (a point 1e-6 mm inside a curved edge is found), see [Exact profile measures](sketch-projections.md#exact-profile-measures) |
| `faces` | `body`; `geometry`, filters `surface`, `min_area`, `max_area`, `normal`, `normal_tolerance`, and `offset`, `limit` ([Faces and edges with geometry](#faces-and-edges-with-geometry)) | per face: `names`, `surface` (`plane`, `cylinder`, …), `area`; with `"geometry": true` also its surface's geometry and `bbox`; with a filter, `offset` or `limit` an object: `total`, `offset`, `faces` (each also with `index`) |
| `edges` | `body`; `geometry`, filters `curve`, `min_length`, `max_length`, `radius`, `between`, and `offset`, `limit` ([Faces and edges with geometry](#faces-and-edges-with-geometry)) | per edge: `name`, `curve` (`line`, `circle`, …), `length`; with `"geometry": true` also its curve's geometry and `bbox`; with a filter, `offset` or `limit` an object: `total`, `offset`, `edges` (each also with `index`) |
| `dependents` | `uid` | `dependents`: `uid`, `name` of the features that refer to it, directly or through others, in timeline order (what `delete_feature` with `dependents` deletes too); a cut-scope exclusion is no reference, so a cut that only excludes the feature's component or body is not listed; `cam` (left out when there is none): the CAM's nests, setups and operations that pick the feature or one of those, `{"cam_nest"\|"cam_setup"\|"cam_operation": id, name}`, an operation also with `setup` and `setup_name`: they stay when the features are deleted, without what they picked |
| `can_reorder` | `uid`, `index` | `ok`, and `error` (the reason `reorder_feature` would give) when not |
| `threads` | `cosmetic` (optional, false: only the cosmetic threads, the ones the view draws; a modelled thread is in the geometry, and its faces are not measured then); `linked` (optional, false: the cosmetic threads of linked bodies and library components instead of the design's own, [The threads of linked bodies](linked-designs.md#the-threads-of-linked-bodies)) with `bodies` (optional: of these bodies only) | threads on the bodies (thread features and tapped holes): `feature`, `name`, `body`, `face`, `standard`, `designation`, `class`, `right_handed`, `modeled`, `major_diameter`, `minor_diameter`, `pitch`, a multi-start thread's `starts` and `lead`, a tapped hole's thread along part of its wall its `depth` (mm from the hole's start: its offset and length, as the hole's callout gives it; the drawing sheet's hole callouts write it), and from the face `internal`, `radius`, `start`, `end` (points on the axis where the thread begins and ends; a cosmetic thread's end chamfers move them to where their cones meet the cylinder). A modelled thread whose crest lies on its face leaves pieces of the face between its grooves, and the face at the marker is measured. A modelled thread feature whose crest lies off its face (a class's diameters, a radial clearance) takes or covers all of the face along its part, leaving nothing of it (over the whole face) or only what lies outside the part, which does not show where the thread runs: it is listed with the face measured on the body before the feature, as long as the faces it made from it are on the body, and its end chamfers move `start` and `end` to where their cones meet the crest. A tapped hole's modelled thread whose crest lies off its wall (a radial clearance) is listed on the wall as the hole measured it before cutting the thread, as long as the thread's faces made from it are on the body. A tapped hole's cosmetic thread is listed on every copy of its wall too, whatever feature made the copy: a mirror or a pattern (of the hole, of faces or of bodies), a `move` with `copy` or a `derive` (so on a mirrored component's body too), through copies of copies (`F7:inst1(F3:hole0.wall)`): under the hole's `feature` with the copy's `body` and `face`, its size, class, hand and part as the hole's, measured on the copy's wall from the copy's start; a modelled one's copies are in the geometry and are not listed. A copy a pattern scales (a Size per Step's) is listed at the size it is built with: the size of the thread's series at or below its major diameter times the copy's factor (an M10 hole's copies at 90 %: M9x1.25, M8x1.25, M7x1), with that size's `designation`, diameters and `pitch`, a custom thread's major diameter times the factor at its pitch, named `<major>x<pitch>`; a thread with no size that small is not listed on that copy (the pattern makes no such copy of a hole). Copies that are not scaled are listed at the hole's size. Where a pattern steps the thread's length, its offset, its starts or a custom thread's major diameter or pitch for a copy of the hole, or a table pattern's row sets them, the copy is listed with those values, as its hole callout writes them. Every thread is listed where its body is after later moves and scales, at the size it has there ([The thread of a body scaled after it](#the-thread-of-a-body-scaled-after-it)). A cosmetic thread feature is listed on the copies of its faces the same way (`F6:inst1(F4:side(c1))`): under the thread's `feature` with the copy's `body` and `face`, its size, class, hand, part and end chamfers as the thread's, measured on the copy from the copy's own end, for the copies of a mirror or pattern (a table pattern too, but for a row that leaves the thread out) whose features include the thread (or a mirror or pattern that does), of a mirror or pattern of bodies or faces after the thread, and of a `move` with `copy` or a `derive` after it (so on a mirrored component's body too), through copies of copies; a copy made without the thread (its feature mirrored alone, the body mirrored, moved or derived before the thread) is listed under no thread. A cosmetic thread feature that a pattern or mirror repeats alone is listed on each face it puts the thread on, a face at the place of the thread's own moved there (another hole of an earlier pattern of the plain hole), under the thread's `feature` with that face's `body` and `face`, and on the copies of those that a later mirror or pattern of bodies or faces makes. A copy that a thread feature threads itself (a hole's wall's too) is listed under that feature only, and so are the copies made of it after that feature. Copies are listed in the order of their names |
| `thread_sizes` | `standard` (`iso_metric`, `unified`, `whitworth`, `npt`, `tyre_valve`, `forming_screw`, `trapezoidal`, `iso_taper`, `iso_parallel` or `custom`; all when left out) | `standards`, ISO metric first, then Unified, Whitworth (bolt sizes, then the pipe sizes `G 1/4`), NPT, tyre valve, forming screw and trapezoidal threads (`Tr8x1.5`, the preferred pitch first), ISO 7-1's taper threads (`R`, `Rc`) and its parallel internal ones (`Rp`, `"internal_only": true`: for holes only), and last `custom` (`"custom": true`, no sizes and no classes; its size is given): `standard`, `title` (the thread type's name), `default` (true for ISO metric), `sizes` (smallest first: `size` as the table names it, `10`, `1/4`, `#10`; `major_diameter` mm; `designations`, the coarse pitch or UNC first, each one `thread` and `hole` accept; `"pitch_required": true` where the standard has no coarse pitch, so that the size alone, `M65`, is no designation), `classes_external`, `classes_internal`, `default_class_external` (6g, 2A, Medium, Standard, 7e), `default_class_internal` (6H, 2B, Medium, Standard, 7H); a taper pipe thread's size also `tap_drill` (mm: the minor diameter of the internal thread its effective length into it, NPT's L2 and ISO 7-1's gauge length); a size whose designations name the side (ISO 7-1's taper threads) also `designations_external` (a shaft's: `R 1/4`) and `designations_internal` (a hole's: `Rc 1/4`) |
| `thread_chamfer` | `designation`, `standard` (`iso_metric` when left out), `internal` (false when left out); for `custom` `major` and `pitch` instead of `designation`, and optionally the `diameters` of [a profile of its own](holes-machine-elements.md#a-custom-threads-own-profile-diameters) | the size's default end chamfer ([thread](holes-machine-elements.md#thread)): `diameter` (mm, from the size table), `angle` (45, degrees to the axis) |
| `named_views` | | in the order added: `name`, `eye`, `target`, `up`, `perspective` (when true), `orthographic_faces` (when true), `height`, `display_state` (the [Display State](app-and-agents.md#display-states) the view brings, when set) |
| `recompute_times` | | the features the last recompute evaluated (cache hits left out), in timeline order: `uid`, `name`, `type`, `ms` (wall time of its evaluation); and `ms`, their sum |
| `changes_since_saved` | | `known` (the state last marked saved is on the undo or redo stack, or is this one), `steps`: oldest first, the labels of the undo steps made since (`Change d3`), or `Undo <label>` for those undone since, leaving out those that changed only what is isolated; empty when nothing else changed or not known (never saved, a step dropped by a new command after undo) |
| `report` | | `timeline` and `bodies` with properties; with components also `components` and `instances` (with properties) |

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

## Scripts

A spline in a query's answer (`degree`, `control`, `weights`, `knots`, as
the `sketch` and `plane_geometry` queries give a curve) is compared by
where it runs with `"runs"` in its expected geometry:
`{"geometry": {"runs": {"ends": [[52, 6], [68, 6]], "through": [[60, 10]],
"length": 18.5459}}}`: its two ends in either order, points it passes
through (the nearest point of the curve) and its length, each within the
`"runs"` object's own `"tolerance"` in millimetres (default 1e-6), not the
expectation's relative one. A spline the kernel approximates (where two
surfaces cross) has other control points, knots and parameters on another
platform along the same path, so an expectation names where it runs
instead of pinning those (`cli.plane_geometry_bodies`). Lines, circles,
arcs and vertices are compared by their values.

## References within a command array

MCP's `model_command` runs an array of commands in order as one undo step
(`docs/mcp.md`, "Command arrays"). A later entry uses what an earlier one
made without predicting its ids:

- **Points at the inputs.** A drawing command's result has `inputs`, the
  point at each point input as written ([Sketch
  commands](sketch-geometry.md#sketch-commands)); a first key the result lacks is looked up
  there, so `l1.end` is `l1.inputs.end`, and `outline.points.0` is a
  spline's first point. They are the ends as the caller wrote them,
  whatever the stored orientation: arcs are stored counter-clockwise, so
  a clockwise arc's definition (`start`, `end`) and the `sketch` query's
  `geometry` run from the `end` written to the `start` written, but
  `a1.start` is still the point at the `start` written and `a1.end` the
  point at the `end` written. A centre-mode arc's `end` is a direction
  (a position only), and its `inputs.end` is the end point the arc made
  on that side, so `a1.end` is the arc's end in every mode and either
  turning direction. An open spline's `start` and `end`
  are the points at the curve's own two ends: `outline.start`
  and `outline.end` join a following curve to them, for a spline through
  fit points and for one by control points with a `degree` alike (its
  first and last control points, where the curve ends; the inner ones
  are not on it). A closed spline has no ends and records neither, so
  `outline.end` is refused as a path the result lacks. An input where
  the command makes no point of its own (an arc's `through`) is `null`.

What is checked:

- **Right before its entry:** a path the result lacks (the error lists the
  keys it has and its `inputs`), `null`, and a value of the wrong kind:
  not a point (`"p<n>"` or `[x, y]`) in a drawing command's point input,
  not a text in a sketch command's `sketch`. The entry is refused, and as
  for any refused entry the entries before it are undone and nothing of
  the array stays (`applied` false, `entry`, `undone`). The command a
  reference makes is checked again as MCP checks every command, so a
  reference cannot make one that MCP refuses (a file read).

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

## Notices

- `{"kind": "region", "sketch": "F1", "name": "r{…}"}`: a region of a
  sketch by its key (`sketch` left out where it is not
  known), which the application paints as the profile.

- **Sketches.** The `sketch` query's `notices`: a solve that did not
  converge or conflicting constraints (its `error`) an error, redundant
  constraints a warning per offset, pattern and the sketch's own
  (`An offset: 2 dimensions follow from the others`,
  `Redundant: 1 constraint follows from the others`; also in its
  `warnings`, with their entities in `warning_entities`, and the ids in
  `redundant`), a redundant constraint that still takes freedom away
  information about it (its `target` the constraint: `the
  Symmetry partly repeats the others; it still removes one degree of
  freedom`), unmet inactive constraints
  information (`Inactive constraints the geometry does not meet: k5`); the
  sketch's warnings as warnings.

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

- `sketch_curve`, `sketch_point`: `sketch` and `name`;

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `cam` | left out when nothing of the CAM differs: `setups` (in `to`'s order, deleted ones where they were), `machines`, `nests`, `posts` and `holders`. Each change: the item's id (`cam_setup`, `cam_operation`, `cam_pattern` with one of its operations' ids, `cam_machine` with its name, `cam_tool` with its number, `cam_nest`, `cam_post`, `cam_holder`), `kind` (also `moved`), `name`, `moved`, `place` (`added after Pocket 1`), `fields` (`field`, `label`, `from`, `to`, `from_text`, `to_text`, `text`), `items` (a setup's operations and patterns, a machine's tools), `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

### Parameters > Parameter limits

**Elsewhere.** The `document` query lists the parameters a limit changed in
`limited_parameters` (`name`, `limited`, `text`, `unclamped_text`,
`message`; left out when there are none). The `sketch` query's dimensions
have `limited` and `limit_message` when their parameter's value is
limited. The `evaluate` query with `"parameter": "Width"` evaluates the
expression as that parameter's new expression, in its unit, and adds
`limited`, `limited_value` (mm or rad) and `limited_text`; for a strict
parameter a result outside its limits rejects the query with the reason,
so a client can say at once that a typed value will be clamped or
refused.

### Parameters > Text parameters

- **Sketch text.** A sketch text can follow a text parameter: the sketch
  definition's `text_values`, or `value` in `sketch.add_text` and
  `sketch.edit_text`: a text parameter's name (`"value": "Label"`), or a
  text expression (`"value": "'Box ' & GridX"`), which becomes the
  sketch's own text parameter of the text (the next free `d<n>`, comment
  `Sketch1 t9 text`, deleted with the sketch; a new expression changes
  it). `""` in `sketch.edit_text` stops the text following one; it keeps
  its string. A number parameter or a number expression there is refused.
  The text is laid out with the parameter's text, and so is an emboss or
  an extrusion of it: a change of the parameter (or of what its expression
  uses) lays the sketch out again and recomputes what uses it, and a
  change that leaves its text as it was recomputes nothing. The `sketch`
  query gives such a text its parameter's `text` and `value`:
  `{"parameter": "Label", "expression": "'6qt'", "own": false}` (`own`:
  the sketch's own parameter).

### Parameter commands and queries > Parameters by model location

A path is the list of its places from child to parent, each `{kind,
uid, name, occurrence, feature}`:

- `sketch`: the sketch whose dimension or value it is, or the sketch a
  feature uses (one path per sketch the feature uses);

#### Feature definitions > sketch > Projections stored in a sketch

- `projections`: linked projections, `{"source": "<edge, face or
  vertex>", "body": "F2.b0", "entities": ["p7", "p8", "c9", …]}`; the
  entities follow the source when the model changes (`sketch.project`).
  - The stored positions are those of the last edit of the sketch; the
    evaluation moves them (a large move in steps of a tenth of the
    sketch's size; in steps of less than half its shortest aligned
    distance between two points only when those turn that distance
    round). The `sketch` query shows them moved and the next edit stores
    them.
  - Geometry constrained to them keeps the side it has in the stored
    sketch, whatever the size of the move: the solve takes every
    orientation choice where the stored positions have the geometry (the
    side of a `point_line_distance`, `line_distance` or
    `tangent_distance`, of an offset's distances and of a tangency, an
    angle's quadrant) and starts from the moved projection, so that a
    point 0.5 mm from a projected edge that moved 0.5 mm toward it follows
    the edge instead of ending up on its other side.
  - The entities are listed as `sketch.project` makes them, each curve
    after its points (a line's start and end in the source's direction, an
    arc's centre, start and end); a circle keeps its `start_angle` (an
    import's seam) when it follows. Each entity follows the source's
    current curve of its kind most like it (its points and sizes; in the
    order the kernel lists them when that is as good), so a projection may
    hold only some of its source's curves. An entity that finds none keeps
    its last geometry and the sketch has a warning, as does a projection
    whose source is gone. An entity the same as another of its projection
    follows the same curve.
  - `"section": true` marks section curves: where the sketch's plane cuts
    the source face, or the points where it crosses the source edge or
    another sketch's curve ([Section curves in
    sketches](sketch-projections.md#section-curves-in-sketches)).
  - `"outline": true` marks a face's outline: its entities follow the face
    as the sketch's normal sees it, its silhouettes included ([Projecting a
    curved face](sketch-projections.md#projecting-a-curved-face)).
  - `"source": {"whole_body": true}` is the whole `body`: its entities
    follow the outline of all it covers ([Projecting a whole
    body](sketch-projections.md#projecting-a-whole-body)).
  - `"chain": ["E{…}", …]` (an import's): the edges the source edge
    continues into, in order; the entities are one curve, the projection
    of the edges joined end to end into one B-spline (exactly; a line is
    raised to the splines' degree), for a curve the model splits into
    pieces, such as a thread's helix of an edge per turn. A piece gone, or
    pieces that do not meet within 1e-4 mm, lose the source.
  - `"part": [a, b]` (an import's): the part of the source's curve (or of
    the chain's joined curve) the entities follow ([Projections of a part
    of an
    edge](sketch-projections.md#projections-of-a-part-of-an-edge)).
  - `"after": "F7"` (an import's; with `body` and a face, edge or vertex
    as `source`): the source as the earlier feature F7 left the body (the
    shape the last feature up to and including F7 set), not as the
    features after it changed it before the sketch, as an imported
    document's external geometry names an element of a feature's own
    shape. A body no feature up to F7 set loses the source, and F7 must
    come before the sketch.
  - `"automatic": true` marks the face's outline the sketch got when it
    was made; its `"boundaries": ["c12", …]` are the outline's curves
    chosen to bound profiles as own curves ([Profile
    Boundary](sketch-projections.md#profile-boundary)).

#### Feature definitions > sketch > Texts of a sketch

- `texts`: `{"id": "t9", "text": "…", "at": [x, y], "height": h,
  "angle": a, "font": "…", "bold": false, "italic": false}`, and optional:
  - `align` (`left`, `center`, `right`), `valign` (`baseline`, `bottom`,
    `middle`, `top`), `spacing` (extra character spacing, % of the
    height). Multi-line text breaks at `\n`.
  - `frame` (three point ids: a corner and its neighbours along the
    text's x and y, the corners of a construction rectangle the text
    fills; `at` and `angle` follow it).
  - `path` (`{"curve": "c4", "above": true, "fit": false}`): the text runs
    along the curve, fitted to its length when `fit`. `above` puts its
    baseline on the curve, on the curve's left; `false` hangs it on the
    right from its top (the capitals' top with `cap_height`, else the
    ascender). `valign` in the path (`baseline`, `top`, `middle`,
    `bottom`) says instead which height of the text is on the curve,
    `middle` centring it there (see [Text on a path across the
    curve](#text-on-a-path-across-the-curve)). `align` places it
    from the curve's start, a circle's `start_angle`.
  - `flip_x`, `flip_y`. On a path the flips act in the curve's own frame:
    `flip_y` mirrors the text across the curve, so its baseline, or a
    hanging text's top, stays on the curve and the text moves to the
    curve's other side; `flip_x` mirrors it along the curve about the
    middle of the text block; both turn it half round about that middle
    point, reading from the curve's other end, with `fit`, `align` and
    closed curves alike.
  - `no_kerning`: the characters advance by their own widths, without the
    font's kerning of pairs (the `.f3d` import sets it for a text on a
    path).
  - `cap_height`: `height` is the capital letters' height, measured at the
    top of an A; a frame aligns the first line's capitals to its top and
    the last baseline to its bottom, a line aligns by its outlines, and
    lines are one ascender plus descender apart; several lines in a frame
    align with each other by their advances, and the block by the outlines
    of those of its lines that fit the frame's width.
  - `wrap`: a text in a frame breaks its lines at spaces to the frame's
    width; with `cap_height` and without `pen_align` a line is measured by
    its outlines and kept whole while they overrun the frame by at most a
    twentieth of the em. The `.f3d` import sets `cap_height` and `wrap`.
  - `line_spacing` (mm from one baseline to the next; 0, the default, for
    the font's), `pen_align` (lines align by their pens, from the first pen
    to the end of the last advance, also with `cap_height`) and `ink_top`
    (the top of the lines, a frame's top or `valign` top or middle, is the
    first line's highest outline point instead of the capitals' top or the
    ascender); the `.ipt` import sets all three, Edit Text's Line Spacing
    sets `line_spacing`.
  - `width_scale` (percent of the font's width, default 100 and left out
    of the file at 100): each glyph and its advance scaled along the
    baseline; the wrap, the alignment, `fit` on a path and `spacing` take
    the scaled widths.
  - `frame_margin` (mm, default 0): a text in a frame wraps and aligns in
    the frame less this on each of its four sides; a margin that leaves no
    room is refused in words.
  - `fit_frame`: a text in a frame that is taller than the frame less its
    margin, or has a line wider than it (as the wrap measures lines), is
    laid out smaller until it fits: its `height` and `line_spacing` by the
    same factor, the largest that fits, never more than its own; the
    `sketch` query's text then has `height_used` (mm), the height it is
    laid out at.
  - A driving angle dimension (`sketch.add_dimension`, type `angle`) on a
    side of a text's frame turns the frame and the text: where the frame's
    sides are held Horizontal and Vertical (a frame drawn with
    `{"corner", "diagonal"}` at angle 0), those four constraints become
    three Perpendicular ones first, so the frame stays square and the
    dimension takes its turn.

  **Stored outlines** (`glyphs`): the outlines a file stores for the
  text's characters, `{"text": "…", "font": "…", "bold": false, "italic":
  false, "glyphs": [{"advance": a, "contours": [[piece, …], …]}, …]}`, one
  per character of `text` (newlines included), each piece the control
  points of a line or a quadratic or cubic Bézier curve (`[[x, y], …]`,
  two to four), each piece starting where the one before it ends; lengths
  in units of the text's `height`, from the character's pen on the
  baseline, y up; `advance` to the next character's pen.
  - While the text's font is not installed and its `text`, `font`, `bold`
    and `italic` are still those of its `glyphs`, these outlines and
    advances take the place of the substitute font's: the text is laid
    out from them with all its options (height, frame, alignment, spacing,
    flips, path), so moving or resizing its frame, a new height or
    alignment keep the file's shapes, and the sketch has no font warning.
    The vertical metrics a file does not store (the ascender and
    descender, the font's line spacing) stay the substitute font's,
    relative to its capitals with `cap_height`; `glyphs` may hold them in
    the same units (`ascender`, `descender`, `line_spacing`), which are
    then used instead. On a computer with the font the font is used.
  - A new string, font or style (`sketch.edit_text`) drops `glyphs`: the
    text is laid out in its font, or in Droid Sans with the warning.
  - The `.ipt` import sets `glyphs` from the glyph contours the file
    keeps; `.f3d` files keep none in the text (see `own`).
  - `own: true`: the design's own outlines, the letters the design file
    was made with where the installed version of the font draws them
    otherwise. They are used whether the font is installed or not, while
    the text's `text`, `font`, `bold` and `italic` are still theirs (then
    the `sketch` query's `stored_outlines` is true); a new string, font or
    style drops them as above. The `.f3d` import sets them, with the
    installed font's advances and vertical metrics, for a text whose
    letters in the file (the edges of the file's bodies after the text's
    first extrusion that lie in a plane parallel to the sketch's where the
    extrusion starts or ends) lie beyond the import's geometric tolerance
    from the installed font's.
  - A stored glyph's `runs`: per contour, how many of its pieces in a row
    make one curve (the import's: one of the file's edges, a B-spline of
    several spans); the pieces of a run are laid out as one cubic
    B-spline, so an extrusion of the text has one face per run. Without
    `runs` each piece is a curve.
  - `"as_drawn": true`: the outlines are those the file drew the text
    with, its own widths and spacing, and stand for the font also on a
    computer that has it, while they fit the text (the `.sldprt` import
    sets it: its file lays a text out otherwise than the font would).
  - A stored glyph's `edges`: per contour a list of counts adding up to
    its pieces (`[[2, 1, 3]]`), taking that many pieces at a time as one
    edge of the letter's profile (one curve of them, smooth where they meet
    tangentially, one side face of a solid made from it), where an edge is
    otherwise a piece (the `.sldprt` import sets it to the file's curves,
    which it cuts into pieces). Edges that do not take a contour's pieces
    are refused.

#### Feature definitions > sketch > Offsets of a sketch

  **Both kinds.**
  - A chain is closed by a shared point only, not by ends that lie at the
    same place, when it is made and at every later solve. A curve of it is
    not removed alone: removing the offset leaves its curves as plain
    geometry (below).
  - The distance changes only in `sketch.edit_offset`. The source's
    constraints apply (a fixed source holds its offset). A copy
    (`sketch.move` with `copy`) is an ordinary curve that does not follow
    the source. Each corner's kind is fixed when the offset is made: an
    edit that would change it is refused (as `.f3d` offsets fail
    likewise), but for the curves that vanish (below).
  - **Freed from the source.** `sketch.trim`, `sketch.extend`,
    `sketch.fillet` and `sketch.chamfer` on a curve an offset made (a
    result or a corner arc, of either kind), `sketch.convert_projected`
    with one of them, and `sketch.remove` of the offset (`k8`) first turn
    all of that offset's curves into plain sketch geometry, in the same
    undo step (`SketchEdit::free_offset`): the record goes, with what tied
    the curves to the source (each line's `parallel` and `line_distance`,
    the helper lines with their points, constraints and length
    dimensions); a result arc or circle about its source's centre gets a
    centre point of its own at the same place (an offset of these curves
    goes round the new one too); the curves keep their ids, shapes, shared
    points and the user's constraints, and a tangent corner the solve held
    becomes a `tangent` constraint between them. The source is not
    changed. Trim cuts an exact offset's arc only at the curves it meets,
    not at its helper line. Nothing makes the curves again afterwards: a
    trimmed curve stays cut when the source changes, the distance's
    parameter is set elsewhere or the design is recomputed. The command's
    `notes` say `the offset is no longer linked to its source` (one for
    each offset freed; the agents' text names it, `offset k8 is no longer
    linked to its source`). Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_free_1755_tests.rs`.
  - **What vanishes is left out** (`offset::trim`): an arc whose offset
    radius is not above zero (1e-7 of the chain's size), a curve of
    another kind whose offset folds over (the distance passes its radius
    of curvature), and then, again until none is left, a curve whose
    offset turns inside out because its neighbours' offsets cross beyond
    it (a loop on the source's side). The offsets of the curves on either
    side are cut or run on (lines along themselves, arcs round their
    circles) to where they cross, so the overlap on the source's side is
    trimmed away and the outer outline is kept: a hexagon with 2 mm corner
    arcs offset 2 mm or more inward is a sharp hexagon. The record lists
    those source curves in `dropped` (`"dropped": ["c4", "c7"]`); `results`
    are those of the others in chain order, and the corners of a derived
    offset count their `join` between the results. An offset made by
    constraints joins the two results across a curve that vanished at a
    shared point (a coincidence) where their offset curves cross, which
    the results' own constraints place, so it stays fully constrained when
    its source is. An open chain keeps its free ends. It fails, naming the
    curve, where the curves on either side do not meet (`c2 vanishes at
    this distance, and the offsets of c1 and c3 on either side do not
    meet`: a slot offset inward past its arcs' radius, whose sides are
    parallel), where every curve (of a closed chain, all but one)
    vanishes, and where the point they meet at lies nearer than the
    distance to a curve that folds over (only part of it would vanish:
    `the offset is larger than c2's radius of curvature on that side`).
  - **Nothing left** (closed chains): where no area inside the chain is at
    least the distance from all of its lines and arcs (a triangle past its
    inscribed circle, a rectangle or a slot past half its width), the
    offset is refused with `nothing is left of the outline at this
    distance`; the agents' text adds the reason as above (`…: c2 vanishes
    at this distance, and …`), and the source outline is the error's
    `places` (`{"kind": "segment"}`). It is refused wherever it would
    arise: `sketch.offset` (of a pair, with the side: `the second side
    cannot be offset: …`), `sketch.edit_offset` and any edit that changes
    the source; a parameter set elsewhere, or a design saved with such an
    offset, fails the sketch with that error (`offset k8: nothing is left
    …`) until the distance or the source fits again. A chain that cannot
    be trimmed for another reason is refused with that reason the same way
    where its untrimmed offset would have a curve turned over or would
    cross itself (`offset::exact_vanishing`). Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_nothing_left_8031_tests.rs`.
  - **Notes**: the command's result has `notes` (not `warnings`):
    `corner arcs c4 and c7 vanish at this distance`, which the panel's
    preview shows as information.
  - **Curves that fold over in places** (derived offsets,
    `offset::split_folds`): a spline, ellipse or elliptical arc whose
    radius of curvature on the offset's side is smaller than the distance
    only in places (a tight bend of a short imported piece, an ellipse's
    ends) is cut there: the stretches whose offset folds over vanish, and
    the parts on either side meet where their offsets cross, or vanish in
    turn when their offsets lie in the overlap, as whole curves do. What
    is left of the curve is still its one result, a spline with a corner
    (a triple knot) where its parts meet; a single closed curve so cut is
    trimmed as a closed chain of its parts (an ellipse offset inward past
    the radius at its ends is a lens). The offset fails only when nothing
    is left, where the parts of one curve fall into different outlines
    (`the offset of a curve whose radius of curvature is smaller than the
    distance falls apart where it folds over`), or where a fold ends an
    open chain, where nothing trims it.
  - **What vanishes changes**: when an edit leaves other curves vanishing
    at the distance (`sketch.edit_offset` with a distance, or any edit
    that moves or resizes the source), the offset is made again with the
    curves it needs (`SketchEdit::settle_offsets`; an offset made by
    constraints at once from the source's stored places on a distance
    edit, so that it never solves in a shape that does not fit). The
    result of a source curve that has one before and after keeps its id,
    so constraints, dimensions and profile regions that name it keep
    working; a curve that comes back gets a new id. The user's constraints
    and dimensions on the results move onto the points made again in the
    same place of their curves; one on a result that vanishes is removed
    (`removed`) with a warning, `k12 is removed: it was on c30, which
    vanishes at this distance`.
  - **Outside the sketch**: when a parameter set elsewhere (the parameters
    table, an expression) or a linked projection that follows its source
    at a recompute changes what vanishes, the sketch's evaluation makes
    the offsets again the same way (`offset::retrim_for_evaluation`, from
    the evaluation's solve, or a solve of the sources without the offsets'
    curves when the stale offsets do not solve): kept results keep their
    ids, so the profile regions and the features made from them follow.
    The evaluation's output carries that definition with the stored one it
    was made from (`SketchOutput::retrimmed`); the `sketch` query shows it
    and the next edit of the sketch starts from it and stores it. The
    notes become the feature's information (`infos`) and the warnings its
    warnings. While the stored definition is the one it was made from, an
    evaluation makes it again the same way, with the same ids.
  - **Loops away from the joins**: where two neighbours' offsets do not
    meet, and after the joins are trimmed, a curve whose offset lies
    wholly nearer the source than the distance (sampled inside its range:
    the overlap on the source's side) is left out too, and the curves on
    either side meet instead; for example the walls of a neck narrower
    than twice the distance, whose offsets pass each other, so that the
    sides on either side of the neck meet at a sharp corner. When nothing
    would be left (a slot's two sides) the offset fails as above. Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_vanishing_1234_tests.rs`.
  - **Lines on one line**: two lines whose offsets lie on one line,
    running the same way, across what vanished (a narrow notch in a
    straight side that the offset closes) are one result, that of the
    first along the chain: the later line is listed in `dropped` and in
    `merged` with the line it runs on along (`"merged": [{"curve": "c13",
    "into": "c1"}]`), and the result runs on to where the curve after the
    later line meets it (at an open chain's end, to the later line's end).
    The result is held by the first line's constraints, so the sketch
    stays fully constrained. The note says `c13's offset runs on along
    c1's at this distance`.
  - **Several outlines** (closed chains): across a waist narrower than
    twice the distance between two wider parts, the offsets of the curves
    on either side of the waist do not meet; where each meets the offset
    of a curve on the other side of the waist instead (on one line, or
    crossing no nearer any curve than the distance), the outline falls
    into two there, and so on for each such waist. The one record keeps
    all of them: `results` stay in the source's chain order (with the ids
    of their source curves as above), and `outlines` lists the results of
    each closed outline in order (`"outlines": [["c20", "c21", "c24",
    "c25"], ["c22", "c23", "c26", "c27"]]`, left out for one outline or an
    open chain, whose results follow each other in `results`' order). Each
    outline is joined at shared points like a single one, so each is
    fully constrained when its source is; a derived offset's corner arcs
    count their `join` by the result before them in `results`. The note
    says `the offset falls into 2 outlines at this distance`. A dog-bone
    offset inward past its waist is two outlines, each wall on either side
    of the waist running on along the one across it. Where no such
    pairing is found the offset fails. A design with
    `merged` and `outlines` is saved and read back the same
    (`a_dog_bone_offset_inward_past_its_waist_falls_into_two_outlines`).
  - **Offsets of offsets**: when an offset made by constraints is made
    again (its distance edited, its source changed, or at an evaluation),
    the offsets of its results, and theirs, are made again after it from
    its new results, with their ids, distances and sides and the user's
    constraints as above: an offset of all of its results takes all of the
    new ones (those that come back too), an offset of some keeps those
    that are kept (a result whose source runs on along another's becomes
    that one's) and notes the others (`offset k9 is made again without
    c31, which vanishes at this distance`); one whose curves all vanish is
    removed with a warning. The definition check accepts an offset of an
    offset whose middle arc vanishes. Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_outlines_1244_tests.rs`.
  - **Offsets of derived offsets** (an ellipse's, a spline's or a mixed
    chain's offset offset again): the new offset's `curves` are the first
    offset's results and round corners, and it is `derived` itself, also
    when they are only lines or arcs (the solver knows none of them, so it
    makes no constraints on them; its outer corners are round). It is
    computed after the first one in every solve, so it follows that
    offset's distance, side and source, and is made again after it when
    what vanishes changes, as above; `sketch.remove` of the first offset
    (`k6`) leaves it an offset of the curves that stay. What is held on it
    (a point, a tangent circle, a perpendicular line, as on any derived
    offset) is solved on the exact offset of the first source curve by the
    distances together. Refused in words: a point at a place that follows
    a corner where the first offset is trimmed, such as the second
    offset's round corner about it (`a point cannot be held at this place
    of an offset of another offset: …`), and an offset toward the outside
    of a corner inside one result (an ellipse offset inward past the
    radius at its ends is a lens of one spline): `the curve has a corner
    that this offset would have to go round; offset the curve it was made
    from instead`; toward the inside that corner is trimmed. Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_of_derived_6368_tests.rs`,
    `core/geom2d/src/offset_of_offset_6368_tests.rs`.
  - **Open parts, arcs on one circle, crossing walls, parts too small**
    (`offset::trim`):
    - An open chain falls into parts as a closed one does (a waist whose
      sides meet across it), and where the offsets on either side of what
      vanished do not meet at all and no such pairing is found, it ends on
      both sides, each part keeping its own end there, when those ends lie
      no nearer any curve than the distance (else it fails). The record
      lists every part in `outlines` and the last result of each open one
      in `ends` (`"ends": ["c24", "c29"]`); an outline whose last result is
      not in `ends` closes on its first. An open dog-bone (a dog-bone
      outline without one wall of its waist) offset inward past its waist
      is two open parts. As for any open chain, each part's two free ends
      slide along their curves (two degrees of freedom per part); the rest
      is held as above.
    - Two arcs whose offsets lie on one circle, running the same way,
      across what vanished (a notch in a circle that the offset closes)
      are one result, as two lines on one line are (`merged`): the result
      runs on round the circle to where the curve after the later arc
      meets it. An arc left alone in its outline whose offset circle lies
      no nearer any curve than the distance runs round its whole circle:
      its result is a circle about the arc's centre, held by the helper
      across the arc's middle, so a circle drawn as two arcs with a narrow
      notch, offset outward past it, is one circle, fully constrained.
    - Where the offsets of two curves that do not follow each other cross
      at a point no nearer any curve than the distance, and what runs on
      past the crossing lies nearer the source than the distance (the
      walls of a tapered waist, whose offsets cross on the source's side;
      an outline that merely crosses itself is left as it is), the outline
      is split there as across a waist: the first runs into the crossing
      and on along the second, and the curve before the second goes on to
      the one after the first; the loop between is then trimmed as above.
      A dog-bone whose waist is a trapezoid, offset inward past its narrow
      end, is two outlines with no crossing curves.
    - An outline left with one curve that cannot close, or what is left of
      a part between two neighbours whose offsets do not meet, which
      cannot close on its own while the curves on either side of it meet
      (a lobe narrower than twice the distance beyond a waist that
      vanished), is left out when anything else is left; it is listed in
      `dropped`, and the note says `the offset leaves out c5, a part too
      small for this distance`.

### Sketch-wide behaviour > Sketch axes and origin as entities

Constraints and dimensions refer to the sketch's own x and y axes and its
origin through entities that stand for them, made on demand the first
time something refers to them (`sketch.axis`):

- **An axis** is a fixed construction line from the origin point (made
  first when there is none) to a fixed point 100 mm along the axis
  (`AXIS_LENGTH`). The line and that far end carry `"axis": "x"` (or
  `"y"`) in the sketch definition and the `sketch` query; the origin
  point does not. Only the line's direction counts: constraints and
  dimensions take it as the infinite axis (`coincident` puts a point on
  it, `point_line_distance` is a point's distance from it, `angle` a
  line's angle to it, `symmetric` mirrors about it), and as construction
  geometry it bounds no profile. The app draws the axis across the view
  instead of the line and does not show its far end (`app/COMMANDS.md`,
  Sketch Dimension and the constraint tools).

- **Not redundant:** a fixed line whose both end points are fixed (an
  axis line, a projected line) is held in the solve by its points' fixes
  alone, so the sketch's `redundant` does not list it; the line stays
  `"fixed": true` in the definition and the `sketch` query. So is every
  fixed curve made only of fixed points: an arc with its centre and ends,
  a spline with its control or fit points (as a projection makes them).
  A circle or an ellipse keeps its own fix (its radius), and a set of
  fixes that only repeat each other (a projected arc's three points,
  which its own equation ties; a projected circle's centre) is not listed
  either.

### Sketch-wide behaviour > The order of a sketch's items

The `sketch` query's `order` lists the ids of the sketch's points,
curves, constraints and dimensions (`p1`, `c3`, `k1`, …) in the order
they were made; sketch mode's list of the sketch's work steps in the
timeline's place follows it ([The work steps of a
sketch](#the-work-steps-of-a-sketch);
[app/COMMANDS.md](../../../../app/COMMANDS.md), "The sketch's work steps in
the timeline's place"). Texts, patterns, offsets and projections are not
listed.

### Sketch-wide behaviour > The work steps of a sketch

- **Without steps.** A design saved without recorded steps, an import
  (`.f3d`, FreeCAD, `.ipt`, …), and a sketch added whole with
  `add_feature`, have none; an `.svg` or `.dxf` inserted with
  `sketch.import_svg` or `sketch.import_dxf` is one step. The `sketch`
  query lists each point, curve, constraint and dimension no step holds
  as a step of its own, without `id` and `kind` (a text no step holds is
  not listed). Nothing is migrated: such a sketch's later edits record
  their own steps beside its items.

The `sketch` query's `steps` lists them in the order they were made: each
recorded step where its first item comes in [the
order](#the-order-of-a-sketchs-items), after every recorded step made
before it (a step that made no point, curve, constraint or dimension, a
text's or a trim that only shortened a curve, comes before the next
recorded step, or last), each item no step holds where it comes. Each has
its `items` (made or changed) in that order, then its texts; a step that
changed curves also `changed`:

```json
"steps": [
  {"id": "s1", "kind": "project", "items": ["p1", "p2", "c3", "p4", "c5"]},
  {"id": "s2", "kind": "rectangle", "items": ["c6", "p10", "p11", "k1", "…"]},
  {"id": "s3", "kind": "trim", "items": ["c3"], "changed": ["c3"]},
  {"id": "s4", "kind": "add_text", "items": ["t20"]},
  {"items": ["p21"]}
]
```

### Sketch-wide behaviour > The closed loop of a sketch curve

`{"query": "sketch_loop", "sketch": "F1", "curve": "c3"}`
(`core/model-api/src/sketch_loop.rs`, `mitcad_model::sketch::loops`)
answers `{"curves": ["c3", "c6", "c8", "c10"]}`: the curves of the
smallest closed loop the curve bounds, each once, in the loop's order;
what a double-click on the curve selects in the app (app/COMMANDS.md,
"Chain selection by a double-click"). The curves of the picked one's
kind (construction or not; never both, the sketch's axes and texts left
out) are arranged as profile regions are (`core/sketch/src/regions.rs`):
cut at their crossings, dangling and bridging pieces dropped. Of the
regions whose outer loop runs along the curve, the one whose outer loop
encloses the least area (its holes counted in) gives the loop, so it
passes points where more than two curves meet: on a rectangle with a
line leaving one corner, a side gives the four sides. `curves` is empty
when the curve bounds no loop (that line, an open polyline), and for a
point or an id the sketch's curves lack. The geometry is the `sketch`
query's: the last evaluation's solve, else solved by the query, linked
projections where their sources are; a sketch that does not solve is an
error.

### Sketch-wide behaviour > A sketch's curves in an IGES file

The kernel builds the body with `Kernel::free_curves` (one edge per
curve, `geometry::free_curves` from the sweep family's
`detail::model_edge`) and writes it with `write_file` as an IGES body
without placements. File › Export offers it with IGES and a design that
has sketches: Source Bodies (the default) or Sketch, the sketch, and the
file's Unit ([app/COMMANDS.md](../../../../app/COMMANDS-3.md#a-sketchs-curves-in-an-iges-file-mitcad3540)).
`mitcad-cli export-sketch <design> <sketch> <out.igs>` and the MCP
server's export with `format` `iges` and `sketch` write it too.

## Sketch commands

Ids are given out by two counters per sketch: points,
curves and texts share one numbering (`p3`, `c4` and `t5` are three
different entities, and `"p4"` names nothing when 4 is the curve `c4`),
constraints, dimensions, patterns and offsets another (`k6`). Take the ids
from a command's result (`entities`, `made`, `constraints`, `dimensions`,
in the order they were made) or from the `sketch` query; never predict
the ids a command will make. In one `model_command` array, a later entry
takes an earlier entry's ids from its result by name, `{"ref":
"l1.end"}` ([References within a command
array](core.md#references-within-a-command-array)). A
point id that names a curve is refused saying so. A sketch
definition (`add_feature`, `edit_feature`, a file) in which two of them
have the same number is refused naming both, `entity c1 has the id number
of p1: curves, points and texts share one numbering`; the first one keeps
the number.

Results of editing commands: `entities` (new points and curves),
`constraints`, `dimensions` (new ids), `parameters` (created), `texts`,
`removed` (when anything was removed), `made` (the main curves the tool
made, in order) and `status` (as the `sketch` query: `dof`,
`fully_constrained`, `redundant`, `conflicts`). A drawing command's
result also has `inputs`: each point input field with the
point at it as written (`{"start": "p3", "through": null, "end": "p4"}`;
`null` where the command makes no point of its own; a spline's `points`
as a list, and an open spline's `start` and `end` the points at its own
two ends; a centre-mode arc's `end`, a direction, is the end point the
arc made on its side), and with expression coordinates `coordinates`, see [Point
coordinates as expressions](core.md#point-coordinates-as-expressions).

### Sketch commands > Redefine Sketch Plane

- The `sketch` query's `frame` is the placed frame. Reorient Design turns
  the base frame and keeps the placement.

### Sketch commands > Sketches on round faces

`plane` in `sketch.create` (and `sketch.redefine_plane`) takes
`{"face": "F2:side(c1)", "body": "F2.b0", "developed": {"angle": 0.5}}`
(`body` optional, `angle` radians, default 0) for a cylindrical or conical
face of the bodies before the sketch (faces that are general cones and
cylinders: [Surface Loft to a point from curves or edges; sketches on
general cones and
cylinders](sweeps-surfaces.md#sketches-on-general-cones-and-cylinders)):

- The `sketch` query has `surface` (null on a plane): `kind`
  (`cylinder`, `cone`), `axis` (`origin`, `direction`: a cylinder's at
  the sketch's y = 0 and along its y axis, a cone's at its apex where its
  radius grows), `radius` (a cone's at the sketch's origin), `half_angle`
  and `apex` (a cone), `internal` (the material outside: a bore's wall)
  and `frame`, the *carrier plane*: the sketch's frame (the query's
  `frame` too) is a plane parallel to the axis through the sketch's
  origin, the face's outward normal its normal; a sketch point is wrapped
  from it onto the face as Emboss wraps a sketch
  ([emboss](sweeps-surfaces.md#emboss)). The `profiles` query's regions
  and the sketch's own geometry are in these flat coordinates. The
  `sketch_surface` query maps sketch points onto the face and back
  ([Sketch queries](#sketch-queries)).

### Sketch commands > Where a repeated sketch was made

A component placed several times has one set of sketches, which the
application draws at one of its occurrences: where the sketch was made
(app/COMMANDS.md "A finished sketch stays where it was made"). A sketch
whose plane or projections use another component's geometry finds that
occurrence through its links (the timeline's `geometry_links`). For a
sketch without links (on an origin plane, on its own component's face)
the model keeps it, as display state saved with the design:

- `sketch`: a sketch of either kind (`sketch`, `spatial_sketch`).

#### Sketch commands > Sketch texts and QR codes > Text numbers as parameters

- The `sketch` query's `texts` give the values the parameters give and
  `numbers`: per number that follows a parameter, its `parameter` name,
  `expression`, and `own` (the sketch's own parameter), as `value` tells
  of a text parameter (`{"height": {"parameter": "TextH", "expression":
  "4 mm", "own": false}}`).

Code: `core/sketch/src/text_numbers.rs` (`TextNumber`, `TextNumberKind`,
`SketchDef::apply_text_numbers`, `SketchDef::refresh_text_numbers`,
`SketchEdit::set_text_number`), `core/sketch/src/text_move.rs`
(`move_texts`, `turn_text_frame`), `core/model/src/features/sketch.rs` (the evaluation),
`core/model-api/src/sketch.rs` (`AddText`, `EditText`, `EditCode`, the
`sketch` query's texts), `app/commands/SketchCommands.cpp` (Edit Text,
Edit QR Code, `insertChangedPosition`, `setPosition`),
`app/sketch/SketchPlaces.cpp` (`positionAsExpressions`),
`app/sketch/DrawTools.cpp` (`TextTool::confirm`).
Tests: `core/sketch/src/text_numbers_4328_tests.rs`,
`core/model-tests/sketch-text/src/sketch_text_frame_angle_6990_tests.rs`
(the angle of a text in a frame),
`core/model-tests/files-designs/src/sketch_text_numbers_reported_4328_tests.rs`
(a text whose height and anchor follow parameters, then the parameters
change; Edit Text's angle and spacing; a move; the design file; and a
reported design with a parameter in Height and Position Y and its text
parameter), `tools/ui-sketch-text-formula-test.sh`.

#### Sketch commands > Sketch texts and QR codes > QR codes

`sketch.add_code` takes its `module` (the module size) and each of `at`'s
two coordinates (the lower left corner of its modules) as a number (mm) or
as a parameter's name or an expression of parameters, as
`sketch.edit_code` does ([Text numbers as
parameters](#text-numbers-as-parameters)):

- A parameter's name makes the code follow that parameter; an expression
  becomes the sketch's own parameter of the number (slot
  `texts[t9].height` for the module size, `texts[t9].x`, `texts[t9].y`),
  kept in the sketch's `text_numbers`. A changed parameter changes the
  code's size and place at the next evaluation; the `sketch` query's
  `numbers` tell them, so Edit QR Code shows the formula again.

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

### Sketch commands > Insert Point on a spline

`sketch.insert_spline_point` (`sketch/spline_points.rs`): `sketch`,
`curve` (a `spline` or a `fitted_spline`), `at` [x, y] (a place on or
near the curve). One undo step, `Insert Spline Point in <sketch>`;
result `made`: the new point.

### Sketch commands > Remove Point on a spline

`sketch.remove_spline_point` (`sketch/spline_points.rs`), the pair of
`sketch.insert_spline_point`: `sketch`, `curve` (a `spline` or a
`fitted_spline`), `point` (one of the points it lists). One undo step,
`Remove Spline Point in <sketch>`; the result's `removed` lists the
point and the constraints and dimensions that went with it. The spline
keeps its id. `sketch.remove` of the point is another edit: it deletes
every curve that uses the point, the spline too.

### Sketch commands > Tangent handles of fit point splines

- The `sketch` query adds `handles` to each solved fit point spline, one
  per fit point in its order: `point`, `at`, `tangent` (the solved
  `dC/ds`, own or automatic), `own`, `before` and `after` (the tips:
  the point minus or plus a third of the neighbouring stretch's chord
  times the tangent, its Bezier control point; an open spline's start
  has no `before`, its end no `after`) and `drag`: `free`, `length`
  (a tangent constraint holds the direction, or a driving `handle_angle`
  to a line or a `handle_horizontal`, `handle_vertical`,
  `handle_parallel`, `handle_perpendicular` or `handle_collinear` to a
  line, or a `handle_tangent`), `held` (a smooth constraint holds the
  end), `turn` (a driving `handle_length` holds the length) or `fixed`
  (both the length and the direction are held, or the tip is held on a
  point, or both across and up from points). Relations to another handle
  (an angle or parallel to it), `handle_equal`, a tip on a curve and a
  single distance of it leave the drag to the solve.

`sketch.set_spline_tangent`: `sketch`, `curve` (a `fitted_spline`),
`point` (one of its fit points) and one of `tangent` [dx, dy] (its own
tangent), `to` [x, y] with `side` (`after`, the default, or `before`:
that tip dragged to the place; the tangent is three times the tip's
offset over that side's chord, negated before the point) or `automatic`:
true (automatic again). One undo step, `Change Spline Tangent in
<sketch>`; the application's handle drag sends one per step and merges
them into one. The point stays. Where a tangent constraint holds the
end, only the length along its direction counts (a tip dragged back over
the point is refused). A handle keeps to its own relations as its
`drag` says: `length` keeps the direction, `turn` keeps the length and
takes the direction, and `fixed` is refused. Refused, with the reason in
words: another curve, a projected spline or one a derived offset
computes, an equation curve, a point that is no fit point of it, a side
without a tip, a tangent of no length, an end a smooth constraint holds,
and a handle whose length and direction its dimensions or relations
hold ("dimensions hold this handle's length and direction; change their
values to change the tangent"; for a tip coincident with a point "the
handle's tip is held on a point; move the point or delete the constraint
to change the tangent"). Auto Constrain with `dimensions` holds
every fit point tangent no handle relation frees with a driving
`handle_length` and `handle_angle` ([Auto Constrain holds every fit
point tangent](sketch-constraints.md#auto-constrain-holds-every-fit-point-tangent)).

### Sketch commands > Conic curves in a sketch

- **The `sketch` query** shows a conic with its fields, its spline form
  for a reader that wants one (`degree` 2, `control`: the point ids
  `[start, apex, end]`, `weights` `[1, w, 1]`), `rho_parameter` and
  `rho_expression` when it follows a parameter, and its solved `geometry`
  as a spline's (`degree`, `control` positions, `weights`, empty for a
  parabola, `knots` `[0, 0, 0, 1, 1, 1]`).

### Sketch commands > Equation curves in a sketch

- **The `sketch` query** lists them as `equations`, each record with
  `point_count` and `variable` (`x` or `t`).

#### Sketch commands > Equation curves in a sketch > Equation curve variables with a unit

- **The definition** names `"variable_unit": "length"` (or `"angle"`) in
  the record; a plain variable's record has none. The `sketch` query's
  `equations` give every record's `variable_unit` (`none` too).

### Sketch commands > Sketch conflict messages as whole messages

A sketch's conflict texts ([Conflicting
constraints](sketch-constraints.md#conflicting-constraints)) and its
partly redundant items ([Rounded corners of offsets and partly implied
constraints](#rounded-corners-of-offsets))
are failures' texts (`notice::FeatureError`): what a person reads is one
whole message for each case, with only counts as values, so that the
application translates it as one (`docs/translations.md`); the sentences
that name the constraints and dimensions in words are the text's detail,
which agents, the log and `notice::FeatureError::agent_text` read. The
items themselves are painted: the refusal's `[conflicts: …]` line, the
`sketch` query's `conflicts`, a notice's `target`.

- **A partly redundant item** (`conflict::partly`, information in the
  `sketch` query's `notices`): one message for each kind of constraint and
  dimension and for one or several degrees of freedom (`the Symmetry
  partly repeats the others; it still removes one degree of freedom`, `the
  radius partly repeats the others; it still removes 2 degrees of
  freedom`); its `target` paints it, `partly_redundant` gives its id and
  count.

### Sketch commands > Partly implied and redundant constraints

- **A constraint redundant only in part is information.** The solver
  reports the newest constraint of a dependent set as redundant, also when
  only some of its equations follow from the others: a Symmetry of a
  construction arc's ends about the y axis, the arc's centre on the
  origin, is two equations (the ends' middle on the axis, the ends level),
  and with the ends equally far from the centre one follows from the
  other, while the Symmetry still takes a degree of freedom away. The
  `sketch` query tries each of the sketch's own redundant constraints and
  dimensions (at most eight; none of an offset or a pattern) without it,
  from the solved positions (`SketchDef::freedom_taken`): one whose
  leaving out raises the degrees of freedom stays in `redundant`, is
  listed in `partly_redundant` (`{"k9": 1}`: the degrees of freedom it
  takes away; only when there is one), is no warning, and is information
  about it in `notices` (its `target` the constraint's id): "the Symmetry
  partly repeats the others; it still removes one degree of freedom"
  (several: "… removes 2 degrees of freedom"; `conflict::partly`; one
  whole message for each kind of constraint and dimension). One the others
  imply in full takes nothing away and stays a warning ("Redundant: …
  follows from …").

- **A line distance between lines that are not parallel**: `line_distance`
  holds (and measures) the distance of the middle of the second line from
  the first, which is the lines' distance only where they are parallel.
  The solved sketch lists such dimensions in `not_parallel` (the `sketch`
  query, and an edit's `status`, only when there is one; the ends of the
  second line lie at distances from the first that differ by more than
  1e-5 mm), and warns "a distance between lines that are not parallel: it
  holds the middle of one line, not the lines' distance (the Dimension
  tool gives an angle for such lines)" (several: "2 distances between
  lines that are not parallel: …"), a warning of the sketch's evaluation
  and a notice of the query, whose `warning_entities` are their lines. The
  application draws them as in conflict. The equation of `line_distance`
  is the distance of the middle in every case.

### Sketch commands > Scaling a sketch

`sketch.scale` (`sketch/scale.rs`): `sketch`, `factor` (a
number greater than zero), `center` (a point id or [x, y] of numbers: a
scale is made once, and a coordinate written as an expression is refused
in words; the sketch origin when left out). It scales the whole sketch
about `center`, one undo step `Scale <sketch>`:

```json
{"cmd": "sketch.scale", "sketch": "F1", "factor": 2.5}
```

- Every point of the sketch's own geometry moves away from or towards
  `center` by the factor; circles' radii and ellipses' minor radii, the
  texts' places, heights and line spacings (a QR code's module size) and
  the places of the dimensions' values scale with it. The sketch's origin
  point and axes stay where they are.

- The values of its driving length dimensions (every kind but `angle`),
  of its offsets' distances and of its rectangular patterns' spacings are
  multiplied by the factor, so that the sketch keeps its shape and its
  constraints. Angles stay.

- Refused for a sketch with projected, intersected or linked geometry
  (it follows its source), and when one of those length values is
  another parameter or an expression of one (change that instead).

- Result: as other edits; `made` (the copies, with `copy`).

#### Sketch commands > Sketch patterns > Guided copies and size increments of sketch rectangular patterns

A row of copies that follows a curve, and copies whose size changes by a
step: a sketch `rectangular` pattern takes two optional fields, in
`sketch.rectangular_pattern` and in the stored record (left out when
unset; no new file version, so a MitCad that does not know them refuses
a design with one, as an unknown field):

- **`sketch.edit_pattern`** takes `guide` and `size_increment` of a
  rectangular pattern in the same form, `null` taking either away (left
  out: kept); a circular pattern refuses them. The `sketch` query lists
  both on the pattern, with the step among `values`.

#### Sketch commands > Sketch patterns > Sketch Rectangular Pattern's Distance Type

`sketch.rectangular_pattern` and `sketch.edit_pattern` take, per
direction, what the direction's `spacing` value is:

- **Counts follow.** The count is computed whenever the patterns are
  synced (every sketch edit) and stored in the pattern. An edit whose
  solve gives the originals another width syncs and solves again; an
  evaluation with parameter values set outside the sketch (the extent, a
  dimension of the originals) makes the definition again for that
  evaluation when the count or the width changed, as an offset is made
  again (the `sketch` query and the next edit read that definition). A
  deleted copy's instance stays in `skipped` while it is an instance.

- **Stored:** `distance_type` is written only when a direction is not
  `"spacing"`, `gap` only once made; a pattern without them reads as
  Spacing in both directions. The `sketch` query's patterns carry both,
  and `values` lists the gaps after the spacings and the step.

#### Sketch commands > Sketch offsets > Offset's Maintain Source Construction Mode

- Stored with the offset: the `offsets` record of the sketch definition
  (and of the `sketch` query) has `"keep_construction": true`; an offset
  without it leaves the key out and makes ordinary copies.

#### Sketch commands > Sketch offsets > An outward offset of the automatic face outline bounds a band

`sketch.offset` of a whole closed loop of the face's outline that the
sketch got when it was made (every curve of the chain a curve of a
projection the `sketch` query marks `automatic`, the chain closed) to its
outside also makes that loop's curves bound profiles, as
`sketch.set_profile_boundary` with them would ([Profile
Boundary](sketch-projections.md#profile-boundary)): they are
added to the projection's `boundaries` in the same command (one undo
step). The band between the loop and its offset is then a profile of its
own, with the loop as its hole, and an Extrude of it is a wall around the
face, open in the middle; the face inside the loop is a profile too. The
loop's curves stay the linked outline: the band's inner boundary follows
the face, and the choice is saved with the design. (Without the choice,
the automatic outline does not split an area the sketch's own curves
close, so an offset outward around it gives one profile.)

#### Sketch commands > Sketch offsets > One sketch dimension label per offset distance

An exact offset (of lines, arcs and circles) holds its distance with a
`line_distance` between each source line and its result and a `length` on
a construction helper across the gap at each arc or circle, all on the
offset's parameter. The definition keeps them all and the solve its
equations; the `sketch` query marks each of these distance dimensions
with `offset_label`:

```json
{"id": "k22", "type": "line_distance", "a": "c13", "b": "c21", "value": "d1",
 "offset_label": {"offset": "k20", "rank": 0}}
```

- `offset`: the offset whose distance the dimension shows; of a Symmetric
  pair (both sides on one parameter) the side with the lower id, so the
  pair has one distance. Two Sides has two, one per side.

- `rank`: the order a view takes the label in. 0 is the label; a later
  one is drawn only when those before it cannot be drawn. Of a Symmetric
  pair the first side's come first; on each side the line distances, then
  the lengths, each in the order they were made.

- A distance dimension is one the offset holds (the ownership rule of the
  redundancy groups, `offset::constraints_of`) whose value is the
  offset's parameter. Dimensions the user adds are never marked, also not
  when they use the same parameter or expression, and separate offsets
  with the same expression keep separate distances. Nothing is stored:
  every design is marked when it is read, also one saved with a single
  distance dimension of an offset.

- `sketch.set_dimension` of a distance dimension sets the offset's
  distance as `sketch.edit_offset` with `distance` does (the offset, every
  one of its distance dimensions and a Symmetric pair's other side follow;
  a negative number is refused as Edit Offset refuses it).

- The app draws one label per `offset` in sketch mode, with Show
  Dimensions, on the printed sketch and in the parameter picker
  ([app/COMMANDS.md](../../../../app/COMMANDS-3.md#one-sketch-dimension-label-per-offset-distance-mitcad3468)).

A derived offset (of a chain with an ellipse, an elliptical arc or a
spline, or of another derived offset's curves) has no dimension. While
the sketch solves, the `sketch` query gives the label of each such
distance in `derived_offset_labels` (left out when there is none):

```json
{"derived_offset_labels": [
  {"offset": "k5", "source": "c3", "copy": "c20", "from": [0, -57], "to": [0, -64],
   "value": "d1", "measured": 7.0, "expression": "7 mm", "comment": "Sketch1 offset"}]}
```

- One per distance, in the offsets' order: `offset` is the offset itself,
  of a Symmetric pair the side with the lower id; Two Sides has two.

- `from` and `to`: the label's ends, across the gap from the `source`
  curve to its `copy`, on the chain's first curve that has a copy. The
  first label on a curve stands at the middle of its parameter range; the
  labels of further offsets of it, or of its copies, stand beside that, so
  that their values do not cover each other. Where the copy is trimmed
  short of that place, the label stands at the nearest place it reaches.

- `value`, `measured`, `expression`, `comment`, `parameter_link`,
  `limited` and `limit_message` are the offset's parameter's, as on a
  dimension:
  `measured` is the offset's own distance, also from another offset's copy.

- `sketch.set_dimension` with the offset's id as `dimension` sets its
  distance, as for a distance dimension above. The other dimension
  commands do not take it: the label is worked out when it is read and is
  not stored. `sketch.remove` of that id frees the offset's curves from
  their source, as for any offset.

### Sketch commands > Convert to Curve

`sketch.convert_to_curve` replaces one path of joined sketch pieces with
smooth, editable cubic splines within a tolerance, as one undo step
`Convert to Curve in <sketch>`. The Sketch tab's Modify › Convert to
Curve… runs it on the selected pieces (app/COMMANDS.md). Its fields in
short: its row above; in full:

| Field | Type | Meaning |
|---|---|---|
| `sketch` | feature uid | The sketch. |
| `curves` | curve ids (`c11`, …) | The pieces, in any order: two or more joined lines, arcs, elliptical arcs, open splines (by control points or fitted) and conics in any mix, one open path or one simple closed loop. |
| `tolerance` | mm, optional | How far the spline may be from the path, both ways (the path's samples to the spline and the spline's to the path, along every piece and at the joins). Left out: 5 % of the median nonzero piece length (`to_curve::default_tolerance`), worked out once from all pieces. Zero or less: "the tolerance must be greater than zero". |
| `keep_originals` | bool, default false | Keep Originals: the pieces stay, as construction geometry, with their points, constraints and dimensions. |
| `linked` | bool, default false | The splines follow their original pieces ([Linked and edited Convert to Curve](#linked-and-edited-convert-to-curve)); needs `keep_originals`. |
| `max_control_points` | whole number 4–60, optional | Maximum Control Points: replaces the automatic budget, also to raise it. 3, 61 or 4.5: "Maximum Control Points must be a whole number from 4 to 60". |
| `keep_corners` | bool, default false | Keep Sharp Corners (open paths): a join where the pieces' one-sided directions turn by more than `corner_angle` (+1e-9 rad) stays a corner. |
| `corner_angle` | degrees 0–180, default 30 | The corner angle. |
| `endpoint_conditions` | `[{"point": "p<n>", "condition": "position" \| "tangent"}]`, optional | At the path's end points: Position (on the point) or Tangent (on the point, in the end piece's own direction there, its length free). A point that is not an end, an end named twice, a closed loop or another word is refused. |

Tests: `core/sketch/src/to_curve_3633_tests.rs` (an arc of seven lines in
shuffled order, two lines, a line and an arc in both pick orders, a line
and a spline, a closed 12-gon, attached ends, the fork, joint, disjoint,
single-piece, circle, outside-constraint, dimension, fixed and tolerance
refusals); `core/sketch/src/to_curve_4133_tests.rs` (a base fixture of a
line, an arc and a line, two arcs, the slot, a Tangent tie moved or
refused with Position, Keep Originals with its relations, dimensions and
attachments, kept end points, construction paths, the budget 9 / 4 / 20
on six lines, Maximum Control Points capped or refused, the refusals,
Keep Sharp Corners on six lines and a post ending along (−0.991445,
0.130526), all or nothing, end conditions, the fit's end tangents);
`core/model-tests/sketch-curves/src/sketch_convert_curve_4133_tests.rs`
(the option cases through the api with undo and redo, Keep Originals
after save and reopen, values out of range, the slot extruded, a later
feature's profile refused with Keep Originals);
`cli.sketch_convert_curve_options`
(`tools/cli/tests/sketch_convert_curve_options.json`);
`cli.sketch_convert_curve_reported`
(`tools/cli/sketch-convert-curve-reported-test.py`, the real kernel): an
open path of seven joined lines rebuilt by
`tools/cli/tests/convert_curve_reported_rebuilt.json` and saved as
`seven-line-path-rebuilt.mitcad` (its SHA-256 printed for the private
test files' journal), and, from the reported design's folder under
`MITCAD_MITCAD_REPORTED`, the reported design itself (an open path of
seven joined lines of 32 to 46 mm, a default tolerance of about 1.77
mm), taken out of the report's archive by content id: the path, found from the `sketch` query alone and given in
reverse order, becomes one spline on its two end points within the
default tolerance (measured again both ways by the test), nothing else
in the sketch changes, the spline stays after a save and an open, and
Undo and Redo take it back and again.

### Sketch commands > Linked and edited Convert to Curve

**Out of date.** When the refit fails (a spline misses the tolerance),
the pieces do not join end to end in the stored order, or Keep Sharp
Corners would group them into other splines, the edit stays; the
splines keep their last inner control points and knots, their ends on
the pieces' points where they are; the record turns `out_of_date` with
the reason, and the sketch warns "a spline made by Convert to Curve no
longer follows its original pieces: <reason>" (a feature warning, its
`warning_entities` the splines). The next good refit clears it. Where a
parameter set outside the sketch makes the evaluation's refit fail, the
`sketch` query reports the record out of date from that evaluation.

| Field | Type | Meaning |
|---|---|---|
| `sketch` | feature uid | The sketch. |
| `fit` | `k<n>` | The record. |
| `tolerance` | mm or `"auto"`, optional | Tolerance. |
| `max_control_points` | whole number 4–60 or `"auto"`, optional | Maximum Control Points. |
| `keep_corners` | bool, optional | Keep Sharp Corners (open paths). |
| `corner_angle` | degrees 0–180 or null (30), optional | Corner Angle. |
| `start`, `end` | `"position"` or `"tangent"`, optional | The end conditions (open paths). |

**The `sketch` query** lists `curve_fits` (as stored, `state` and
`reason` from this evaluation, `reason_message` what a person reads) and
marks the splines and their inner control points `"fitted": true` in
`entities`.

### Sketch commands > Sketch blocks

- **Edit Block** (`edit_sketch_block`) opens the block: in place
  (`sketch` and `instance`), its geometry free, the block's constraints
  and dimensions in the sketch (a turned instance has the block's
  horizontals and verticals parallel and perpendicular to its direction
  line; its horizontal and vertical alignments and distances are left
  out, said in a warning), or, without them, in a sketch made for the
  edit ("Block Slot", on XY, the base point at the origin). Everything
  drawn while it is open joins the block (its numbers are never below the
  open instance's `since`, also after the sketch's newest curve or text was
  deleted meanwhile); `finish_sketch_block` takes the
  open geometry, with the constraints and dimensions between it, as the
  block (instances of other blocks among it nest), and every instance
  follows (a text among it is refused: "a text cannot go into a block:
  delete it, or finish the block without it"; so is an airfoil drawn while
  the block is open: "an airfoil cannot go into a block: delete it, or make
  it ordinary geometry first (Convert to Unlinked Sketch Geometry)", which
  is `sketch.convert_projected` with one of its curves; the block stays
  open, and an airfoil that the sketch had before stays the sketch's);
  `cancel` leaves the block as it was. A sketch made for the edit goes when
  it ends. One block is open at a time.

- **What `finish_sketch_block` leaves beside the block:** the pieces that a
  trim or a break made of a curve that is not the block's, the arc or line of
  a fillet or chamfer between two such curves with the corner point it keeps,
  the copies that an older pattern got meanwhile, the curves that an older
  offset was made again with, and the new points of such curves. They stay
  ordinary geometry of the sketch and do not go into the block. A point that
  a curve drawn in the block uses too goes into the block with that curve.
  The `sketch` query lists them while the block is open: `beside` of the open
  instance in `blocks` (`["p12", "c14"]`; null for a closed one). The open
  instance's record keeps `constraints_since` (the constraints and patterns
  numbered from it on were made meanwhile) and `beside` (the pieces, the
  fillets and chamfers, and what a freed older pattern or offset had made)
  beside `since`.

#### Sketch queries > The sketch query > A sketch's own warnings

The `sketch` query tells which of its `warnings` the sketch feature has
itself and whether they are acknowledged, so that a client acknowledges
them where it shows them (the Sketch Palette while the sketch is
edited):

- `feature_warnings`: how many of `warnings` (and `warning_messages`,
  `warning_entities`), from the first, are the feature's own, the ones
  the `timeline` query's notices give it. The rest are the query's own
  (the solve's redundant constraints, one per offset, pattern or the
  sketch). 0 for a sketch without warnings and for one that fails.

- `warnings_acknowledged`: true while those are acknowledged, as the
  `timeline` query's `acknowledged` (false otherwise, also without
  warnings).

## Separating a joint

Where the ends of two or more curves are one point (a `coincident`
between two curve ends merged them, a curve was drawn from another's end,
`sketch.extend`, `sketch.trim` or `sketch.break` joined them), the curves
share that point, and nothing but undo would part them.
`sketch.separate_point` parts them again:

- **The joints.** The `sketch` query lists `joints`: each point where the
  ends of two or more curves meet that `sketch.separate_point` separates,
  `{point, curves}` with the curves in the sketch's order (not the points
  of projected geometry, offsets, patterns or blocks, and not the axes'
  origin alone). Sketch mode draws the Coincident symbol at each; its
  selection item is `joint:<point>`, and Delete (the key or the context
  menu) sends `sketch.separate_point`. Separate ends that a `coincident`
  holds show that constraint's own symbol, whose Delete removes it.

## Simplify Spline

The answer has the editing commands' fields (when points went) and
`simplify`: `curve`, `status` (`simplified` or `unchanged`), `unchanged`
and `reason` (null when points went), `points_before`, `points_after` (a
closed control point spline's closing point counted once),
`removed_points`, `removed_conditions` and `removed_condition_kinds`
(each `{"id", "dimension", "type"}`: what went with the points),
`deviation` and `tolerance` (mm), and `original` (`type` and `geometry`
of the spline as it was, as the `sketch` query gives a curve's; the
panel draws it behind the preview).

## Open ends of profile curves

The `sketch` query's `open_ends` lists each end of a profile curve that no other profile curve meets:
`{"point": [x, y], "curve": "c10"}`, the end in sketch coordinates and the
curve that ends there, in the order of the curves. One such end keeps the
curves round it from closing a region; the Sketch Palette's **Open Ends**
marks each with a hollow red square and counts them (**Open ends: 6**).

Code: `core/sketch/src/regions.rs` (`Layout::open_ends`,
`Arrangement::open_ends`, `Layout::loop_breaks`,
`Arrangement::loop_breaks`, `Arrangement::sorted_around`,
`regions_and_layout`, `own_area_regions`),
`core/model-api/src/sketch.rs` (`sketch_json`). Tests:
`core/sketch/src/tangent_ends_7298_tests.rs` (tangent joins of lines, arcs
and splines, at a spline's end and at its inner knot, and a hair off
tangent; a lost loop's marks), `cli.headstock_profile_reported` (a reported
sketch with the real kernel),
`core/sketch/src/open_ends_5753_tests.rs` (the slot with its gap and two
lines: six, joined four with the region, the slot alone none; a gap within
the tolerance; a line from a circle's centre half and twice the resolution
short of it; open and closed splines, a circle, an ellipse; a chain, a
T-junction, a line drawn twice; a line ending on a face's edge and an
automatic boundary's open line) and
`core/model-tests/api/src/open_ends_5753_tests.rs` (the same through the
`sketch` query: the drag, Undo and Redo; a construction line and a point;
the closed slot alone).

## A sketch's curves, listed alone

The `sketch_curves` query lists a sketch's curves and nothing else: what
the Browser shows under a sketch's row while a command's input takes
sketch curves. The `sketch` query answers far more (the sketch solved,
its regions and dimensions); a sketch with projections is solved again
for it, which takes long for a dense sketch.

- The curves are those of the `sketch` query's `entities` that have
  `geometry` there, with the same `id` and `type`; linked projections
  where their sources are now.

## Airfoils in a sketch

| Command | Fields | Result |
|---|---|---|
| `sketch.airfoil` | `sketch`; `designation` (`NACA 2412`, `0012`, `23012`, `63-212`), `profile` (`type` and the type's values) or both (the designation first, then the values given); `trailing_edge` (`{"type": "standard"}`, the default, `{"type": "sharp"}` or `{"type": "custom", "thickness": 1}`); `chord` (default 100 mm), `incidence_angle` (0), `pivot_ratio` (0: the leading edge), `x`, `y` (0: where the pivot lies) | `made`: the curves; `airfoil`: `id` (`k<n>`) and by name `upper`, `lower`, `trailing_edge` (null when sharp), `chord`, `leading_edge`, `upper_end`, `lower_end`, `chord_end`, `pivot`, `quarter_chord`, `deviation` (mm); `parameters`: those made |
| `sketch.edit_airfoil` | `sketch`, `airfoil` (`k<n>`); any of the fields above, `profile` with only the values that change, or with another `type` for [another family](#an-airfoils-profile-values); `replace_formulas` (default false: the designation's numbers, or with another `type` alone the numbers they give now, in place of formulas) | `airfoil` as above; `kept`: the formulas the designation left although they give another value, `dropped`: the formulas of values that the new family, or an airfoil file, does not have, also with `replace_formulas`; both as `airfoil_profile` lists them and left out when there are none |

- **`sketch` query**: `airfoils`, each with the ids above, `section` (the
  definition, each value its parameter's name), `values` (the same in mm,
  radians and shares), `parameters` (by field: `parameter`, `value`,
  `expression`) and `designation` (null for a profile that is no code's).
  The inner control points are marked `fitted`.

### Airfoils in a sketch > An airfoil from a file

- **Stored** it is `{"type": "file", "name", "points", "deviation", "upper",
  "lower"}` with the curves' control points; the `feature` query and the
  `sketch` query's `airfoils[].section` give it so, and a wing's definition
  is sent back with it unchanged. `airfoils[].values` leaves the curves out.

## Ends touching a curve unattached

An end that touches another curve is no open end: the regions take the two
as joined. Nothing need hold it there, though, and then a drag pulls it
off. The `sketch` query's `touching_ends` lists each such end:
`{"point": [x, y], "curve": "c8", "end": "p6", "touches": "c5"}`, where it
is, the curve that ends there, its end point and the first of the curves it
touches (`curve` itself when only its own other end is there). The Sketch
Palette's **Open Ends** draws a hollow red circle round each and does not
count them.

### Profiles > Profile selections

The `profiles` of extrude, revolve, sweep and helix select an area of
their sketch, the same in a preview and in the feature:

- A sketch whose plane is a planar body face also uses that face's named
  boundary edges in the arrangement. They are transient profile geometry,
  not sketch entities or projections. A line across the face splits it; an
  octagon inside a circular face adds the region between them.
  Construction curves do not split profiles, face holes stay holes, and
  closed sketch regions outside the face remain selectable.
  - Such regions carry `"face_bounded": true` in `profiles` and the
    `sketch` query's `regions`. Their keys use `b{<edge>}` for a boundary
    curve, for example `r{b{E{F2:end(r{c2})|F2:side(c2)}}}`.
  - A one-sided open edge constructed from a sketch profile uses
    `b{O{<source profile face>|<source segment>}}` instead, for example
    `b{O{F2:patch(r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]})|c1[c4,c2]}}`.
    This names the actual source profile segment in its creating face's
    namespace; a profile Patch accepts regions of one sketch only. It is
    not an edge index, a coordinate-derived identity or a fictitious pair
    of adjacent faces. Ordinary face and edge selections keep their names;
    `O{...}` is a profile-boundary reference only.
  - Intersection ends use the same curve names; face edges in a hole also
    participate in the region's key. These are ordinary profile references
    accepted by Extrude, Revolve and the other profile consumers, including
    previews and joins or cuts.
  - Boundaries follow the supporting body on recompute. Redefining the
    sketch onto another plane, or offsetting it off its face, removes them;
    a feature using one then reports `has no profile`, rather than falling
    back to a remaining region sharing only a sketch curve. Source-profile
    boundary provenance follows explicit operation history and survives
    stored results and save/reopen.
  - A boundary without a usable named edge or unambiguous source-profile
    provenance retains the sketch's own regions and reports a warning that
    face-bounded profiles are unavailable. History that merges distinct
    provenance references or splits one into ambiguous boundary pieces is
    diagnosed rather than numbered by geometry.
  - A reference whose key has no boundary curve and is not one of these
    regions (a region of the sketch's own curves that the face's edges cut:
    a design saved without face-bounded regions, or a face that changed
    under the sketch) means the region the sketch's curves bound by
    themselves: it is found exactly, without a warning, not as the
    face-bounded piece most like it.

| Query | Fields | Answer |
|---|---|---|
| `profile` | `sketch`, `region` (a region key of it) | the region a profile reference means in the current state of the sketch: `sketch`, `region` (its current key: the same key, or the main region found when the sketch changed, [Profile references after a sketch change](#profile-references-after-a-sketch-change)), `regions` (the current keys of every region it means, the main one first: more than one when a change split it; a whole text's letters, [A whole sketch text as one profile](#a-whole-sketch-text-as-one-profile)), `exact` (the key is the region's own); null when no region shares a curve with it. `profile_shape` (the bridge) draws all of them |

### Profiles > The outline set

The `sketch` query gives `outline_set` (region keys) and `curves_cross`;
each row of the `profiles` query gives `outline` (true or false) for a
region the sketch's own curves bound in a sketch without crossing curves,
and `curves_cross: true` for every region of a sketch with them. A row with
`"outline": false` is what Show profiles draws without fill.

### Profiles > Profile Boundary

The face's outline a sketch got when it was made (a projection with
`"automatic": true`) is an automatic boundary: it does not split an area
the sketch's own curves close ([Profile selections](#profile-selections)).
With bosses standing on the face, the outline holds their circles, and an
inset of the outline (drawn, or an offset of its lines) is then one profile
with the bosses' footprints inside it. Profile Boundary chooses curves of
the outline that bound profiles as the user's own curves do, while they
stay curves of the linked outline:

| Command | Fields | Result |
|---|---|---|
| `sketch.set_profile_boundary` | `sketch`; `curves` (curves of the sketch's automatic outline, `c12`); `boundary` (default true: they bound profiles; false: they are automatic boundaries again) | the editing commands' fields; one undo step `Profile Boundary in Sketch3`; a curve that is not of the automatic outline (a drawn curve, a projection the user made, which bounds profiles already) is refused in words (`only curves of the face's outline that the sketch got when it was made can be chosen to bound profiles`, the curve's id in the detail) and nothing changes |

- The choice is the projection's `boundaries` (`["c12", "c14"]`, sorted,
  left out when empty), saved with the design and shown in the `sketch`
  query's `projections`.

### Profiles > Autoselect profile groups

| Query | Fields | Answer |
|---|---|---|
| `autoselect_profiles` | none | the current profile groups for Solid mode's Autoselect box: `eligible`, `sketch`, `component`, and the region keys `projected`, `drawn`, `hybrid` and `all` (below) |

Only the final item of the whole history can qualify: an evaluated,
unsuppressed sketch with closed regions, no feature using the sketch and
the timeline marker at the end. A consumer of any of its profiles, curves
or points makes the whole sketch used; suppressed consumers and consumers
beyond the marker count too. The query never searches older sketches.
Otherwise it returns `eligible: false`, null `sketch` and `component`, and
empty group lists. The application controls Solid-mode visibility and maps
the component to its displayed occurrence.

### Projections > The face's outline in a sketch on a face

A sketch on a planar face of a body can start with the face's outline, and
a profile can be converted whole:

- The `sketch` query's `regions` carry `"projected": true` for a region
  whose boundary has projected curves; with `face_bounded` it tells the
  application where Convert to Unlinked Sketch Geometry applies.

### Projections > Projecting another sketch

`sketch.project` takes a curve or a point of an earlier sketch as its
`source`, in the form the [references to
geometry](core.md#references-to-geometry) give sketch entities:

- Linked (`"linked": true`), each entity's projection is recorded in the
  sketch's `projections` with the entity as its `source`: `{"source":
  {"sketch": "F1", "curve": "c3"}, "entities": [...], "by_geometry":
  true}`. Entity ids stay with a sketch's entities across its edits, so the
  record follows the same curve when the source sketch is edited, solved
  again or its parameters change: at every evaluation its entities take the
  fresh geometry, each the fresh curve of its kind most like it. A source
  entity removed from its sketch makes the projection lost, as a body edge
  that is gone: its entities keep their last geometry, the `sketch` query
  marks the record `"lost": true`, and the sketch warns `the projection of
  F1/c3 does not follow it: it is gone, ...` (messages name the entity
  `F1/c3`). Unlinked, the entities are fixed copies with no record.

### Projections > Projection Link and reused geometry

| Command | Fields | Result |
|---|---|---|
| `sketch.set_projection_link` | `sketch`; `entities` (curves and points of the projections, `c<n>`, `p<n>`); `linked` (required: true follows the source again, false keeps the geometry where it is) | the sketch edit's report with `changed` (the entities of the projections that changed), `projections` (how many) and `linked`; one undo step, `Projection Link Off in <sketch>` or `Projection Link On in <sketch>` |

- Deleting or converting an entity takes it out of its remembered record,
  which goes with its last entity, as with `projections`. Save Component
  and reparenting rewrite the records' links as the linked ones'; a copy of
  the sketch into another component remembers no sources. The `sketch`
  query lists `unlinked_projections` when there are any.

### Projections > Clean Up Stale Projections

`sketch.clean_up_stale_projections` (`sketch/stale.rs`) tidies a sketch
whose linked projections stopped following their sources (the source
changed shape after the projection was made: an imported projection, a
face edited upstream). It
works on the curves the last evaluation found stale (the `sketch` query's
`stale` of each projection), so the sketch must have evaluated:

- a stale curve goes when it matters to nothing: it bounds no region a
  later feature uses (the profiles later features sweep, as they find
  them, and the regions their definitions name) and names no segment of one
  (a curve at a segment's end), no pattern, offset or text uses it, no
  constraint or dimension ties it, or a point that goes with it, to
  geometry that stays, and no curve of the user's ends on it; the others
  stay, listed in `kept` with why;

- a stale line that stays because it bounds a used region, and runs past
  the region, is trimmed to where the region's last segment on it ends (the
  user's line that closes the profile, the new outline's corner); only an
  end that nothing else holds moves (an old corner that only other stale
  lines share gets a point of its own), only when the points constrained
  onto the line stay on what is left and no dimension measures it, and
  only when every used region keeps its name and area;

- a projection that would still not follow (kept, lost, or with stale or
  unfollowed entities left) is unlinked: its entities stay as fixed
  references and the sketch stops warning; one whose entities all go goes
  with them. A projection is never linked again by geometry
  (`by_geometry`): following by geometry moves its entities to the nearest
  curves of the source, which can change the profiles and faces later
  features and other sketches see;

- a region whose name changes and that a later feature uses is a warning;
  the whole is one undo step, and it is refused when there is nothing to
  clean up.

### Projections > Project Sketch Again

| Command | Fields | Result |
|---|---|---|
| `sketch.project_sketch_again` | `sketch` (the sketch with the projection); `source` (the projected sketch); `replacement` (optional: another earlier sketch of the same component as `source`, followed in its place); `occurrence` (optional: the occurrence path the source is projected through, `""` for the sketch's own component) | the editing commands' fields and `sketch_again`: `source` (the sketch followed now), `added` (`{source, entities}` by the source's curve), `updated` and `missing` (`{source, carried, kept, left}` as `sketch.project_again` lists them), `unchanged` and `unsure` (curve ids); `notes` and `warnings` (below); one undo step (`Project Sketch Again in Sketch3`) |

## Geometry of other components

The `sketch` query shows `plane_link`. Other features take geometry of
another component the same way: a combine's tools (tools in occurrences or
`tool_links`, [combine](solid-features.md#combine)), an extrusion's and a
revolution's objects (`object_links`, [extrude](solid-features.md#extrude),
[revolve](solid-features.md#revolve)), a sweep's path and guide surfaces
(`body_links`, [sweep](sweeps-surfaces.md#sweep)), a pulley's or gear's
shaft (a seat's `link`, [Seats on
shafts](holes-machine-elements.md#seats-on-shafts)), an Isoparametric
Curve's face, its picked point moved with it (`links`, the Isoparametric
Curve in [sketch-3d.md](sketch-3d.md)), a [derive](#derive)'s bodies, a
[Reference Geometry](#reference_faces-reference_edges)'s sources and a
profile reference ([Sketch profiles of another
component](#sketch-profiles-of-another-component)). Tests:
`core/model-tests/links/src/link_tests.rs`, `core/model/src/links.rs`.

### Geometry of other components > Assembly projections and Freeze Projection

| Query | Fields | Answer |
|---|---|---|
| `assembly_projections` | `design` (optional: the design's file, which the assembly must link), `base` (optional: the design's folder; left out, the one it was read from) | (query of the design) `assemblies`, one per assembly file: `assembly` (the recorded path), `file` (where it is followed to, null when it is not there), `problem` (why not, in words: moved or deleted, outside the project), `sketches`, and `requests`, what each projection needs: `sketch`, `index`, the record's places, `direction` (the sketch's normal in the design) and `design` |
| `assembly_projection_sources` | `requests` (the `requests` of `assembly_projections`); `check_names` (default false; a repair: the placements must have the names they had) | (query of the assembly's document) `sources`, for each request in its order: `sketch`, `index`, `curves` in the design's coordinates (`{"line": …}`, `{"conic": …}`, `{"point": …}`, as `Curve3` serializes), `transform`, or `problem` in words: the linked component or its placement gone, the design not linked there any more, the placement, body, face or edge gone, a circular reference (below); with `check_names` also placements of other names |

| Command | Fields | Result |
|---|---|---|
| `update_assembly_projections` | `assembly` (the assembly's path as the projections record it); `file` (the file the assembly's document was read from; with `repair`, the file that takes its place); `sources` (the `sources` of `assembly_projection_sources`); `repair` (default false); `base` (optional: the design's folder; left out, the design file's) | (command of the design) `updated` (sketches), `messages`, `label`, `kept`; one undo step `Update Assembly Projections`, none when nothing moved |
| `sketch.freeze_projection` | `sketch`; `entities` (curves and points of the projections, `c<n>`, `p<n>`) | the sketch edit's report with `frozen`, `linked` and `assembly` (how many of each went); one undo step `Freeze Projection in <sketch>`, which Undo takes back |

- The `sketch` query lists a sketch's `assembly_projections`.

## Body geometry in a sketch's plane

`{"query": "plane_geometry", "sketch": "F3"}`
(`document/plane_geometry.rs`) lists the edges and vertices of the visible
bodies before the sketch that lie in its plane, in sketch coordinates:
what the sketch Dimension tool picks and the drawing tools snap to, each
projected (`sketch.project`, linked) only when a dimension or a point is
made from it. The answer is an array:

- `kind`: `vertex` (`geometry.at`), or the sketch entity type the edge
  projects to ([Projected edges stored as
  splines](#projected-edges-stored-as-splines)), `line`, `circle`, `arc`, `ellipse`, `elliptical_arc` or
  `spline`, with `geometry` as the `sketch` query gives a curve's (a
  circle's or an arc's `center` is where a centre pick lies).

# Sketch constraints and dimensions

The commands that add, change and remove constraints and dimensions
(`sketch.add_constraint`, `sketch.add_dimension`, `sketch.set_dimension`,
`sketch.set_driven`, `sketch.set_signed`, `sketch.set_diameter`,
`sketch.set_active`, `sketch.remove`) and the `sketch` query that reports
the degrees of freedom have their entries in
[sketch-geometry.md](sketch-geometry.md). This file has the rules those
commands follow, the kinds of constraints and dimensions with more to say
than a line of the definition, and the entries of Equal Spacing, Auto
Constrain and Show Dimensions.

### Adding constraints and dimensions > A constraint replacing a redundant one

A new constraint the others imply in full (it raises the solve's
redundant count and takes no degree of freedom away) is refused: "the new
constraint would over-constrain the sketch: it takes no freedom away, the
others already fix all it constrains"; a new driving dimension "the new
dimension …". When it is implied only in part, `sketch.add_constraint`
first removes the older constraints it makes redundant, as the user's last
intent (`SketchEdit::drop_implied` in `core/sketch/src/edit.rs`): a
rectangle standing on a projected line, its bottom `horizontal` and its
left corner `coincident` with the line's left end; a `coincident` of its
right corner with the line's right end fixes the corner's x, which
nothing else does, and its height, which the left corner and the
`horizontal` already fix. The `horizontal` goes and the `coincident` is
added:

- Never removed: a dimension, a fixed entity, an `equal_spacing` and a
  constraint on projected geometry (the links that hold the sketch to the
  model). When nothing can be removed, the new constraint is added as long
  as it takes at least one degree of freedom away; its redundant part is
  listed in the `sketch` query's `redundant` and `partly_redundant`, as
  information (see "Rounded corners of offsets and partly implied
  constraints" in [sketch-geometry.md](sketch-geometry.md)). A constraint
  that contradicts the others (a dimension of another length) fails the
  solve and is refused (see [Conflicting
  constraints](#conflicting-constraints)).

### Adding constraints and dimensions > Conflicting constraints

- A sketch that does not solve (its `error`, the timeline's): every
  constraint and dimension of the conflict, "conflicting constraints: the
  Equal between two lines, the 2.00 mm distance and 3 more can't all
  hold with projected geometry". The ids are the `sketch` query's
  `conflicts`.

### Adding constraints and dimensions > Inactive constraints and dimensions

In the definition, an inactive constraint or dimension has
`"active": false` and an optional `inactive_reason`, both written only
for an inactive one:

- The `sketch` query: each constraint and dimension with its `active` and
  `inactive_reason` as in the definition; an inactive driving dimension's
  `measured` is its value. A spacing dimension the solve does not apply
  (its equal spacing inactive) has `"active": false` and the equal
  spacing's `inactive_reason` there, so that it is drawn as it acts.
  `unmet_inactive` (only when not empty) lists the inactive ones the
  solved geometry does not meet (1e-4 mm): those whose activation would
  move it.

### Kinds of sketch dimensions > Angle dimensions

- Without either field (a sketch that has neither, `sketch.chamfer`'s
  angle, commands that give neither), the dimension measures the angle
  between the directions when driven, and a driving one the angle between
  the directions or its supplement, whichever is closer to its value
  where the lines are when the sketch is solved. One field alone counts
  as the other false. The `sketch` query and saved files give the fields
  only when the dimension has them.

### Kinds of sketch dimensions > Signed point dimensions

- A driving dimension's `measured` in the `sketch` query is its value; a
  driven one measures in its direction (`b - a`, or `a - b` when
  `reversed`), as does a driving one added without a value (then the
  size). The app shows every horizontal and vertical distance as its size.

- The `sketch` query and saved files give `"signed": true` on every one
  (its direction is stored) and `"reversed": true` on one that measures
  `a - b`.

### Kinds of sketch dimensions > Tangent dimensions between circles

Driving ones move the geometry to the value (the solver's
`TangentCircleDistance` and `TangentPointDistance` constraints, equations
`CircleGap` and `CirclePointGap` in `core/solver/src/equations.rs`, with
their derivatives by forward differentiation); a driven one (`"driven":
true`) only measures, and the `sketch` query gives its `measured` value.

### Kinds of sketch dimensions > Tolerances of dimensions

`sketch.add_dimension` and `sketch.set_dimension` take it; `null` in the
second takes it off. It never moves the sketch, and the distance label of
an offset has none. Copies, pasted dimensions and blocks keep it, a radius
and diameter switch scales it with the value ([Radius and diameter
switched in place](#radius-and-diameter-switched-in-place)), and a
conversion to a 3D sketch leaves it out and says so. The `sketch` query
gives it with `tolerance_text`, its words in the design's length unit, and
a drawing view that retrieves the dimension writes it ([The model's items
in drawing views](drawing-views.md#the-models-items-in-drawing-views)).
A view retrieves `distance`, `horizontal_distance`, `vertical_distance`,
`length`, `radius` and `diameter`, and, only with a tolerance,
`linear_diameter` (`Ø`, to the mirror image across the axis),
`line_distance` and `point_line_distance`. It retrieves no other kind, with
a tolerance or without (angles, `arc_length`, `tangent_distance` and the
other tangent distances, `concentric_distance`, `major_radius`,
`minor_radius`, `spacing`, those of spline handles and polygon segments).

## Equal spacing in sketches

| Command | Fields | Notes |
|---|---|---|
| `sketch.add_equal_spacing` | `sketch`, `anchors`, `mode`, `direction` (a line, for `along` only), `keep_order` (default false), `dimension` (default false), `spacing` (a value), `driven` (default false), `text` [x, y] (where the dimension's value is shown) | the constraint and, with `dimension`, `spacing` or `driven`, its common spacing dimension (driven with `driven`; else driving, with `spacing` or the mean of the current intervals), in one undo step `Equal Spacing in Sketch1`; result as other edits, `made` [the constraint's id]. Refused with nothing changed when it or its dimension is implied by the others, even in part, or contradicts them |
| `sketch.edit_equal_spacing` | `sketch`, `constraint` (`k4`), and any of `anchors`, `mode`, `direction`, `keep_order` | the members, their order, the mode or the direction; what is not given stays (a mode other than `along` drops the direction), a directional spacing is sorted again unless `keep_order`; its dimension stays and keeps driving; undo step `Edit Equal Spacing in Sketch1`; `made` [the constraint's id]. Refused as `sketch.add_equal_spacing` is, and for a constraint that is no equal spacing (`k3 is not an equal spacing`) |

## Auto Constrain of a sketch

| Command | Fields | Notes |
|---|---|---|
| `sketch.auto_constrain` | `sketch`; `entities` (optional: the curves and points to constrain, `c3`, `p4`; the whole sketch when left out); `relations` (default true), `dimensions` (default true; not both false); `length_tolerance` (mm, greater than 0, default 0.01), `angle_tolerance` (degrees, greater than 0 and less than 45, default 0.5) | the editing commands' fields, and `added` (how many of each constraint and dimension type, `{"coincident": 4, "horizontal": 2, "length": 2}`), `relations` (constraints added plus ends joined), `joined` (curve ends that became one point), `dof` (the sketch's degrees of freedom afterwards) and `summary` (`"8 constraints, 4 dimensions; the sketch is fully constrained"`, or `"…; 4 degrees of freedom left"`) |

### Auto Constrain of a sketch > Auto Constrain holds every fit point tangent

- A handle whose length and direction the new dimensions hold does not
  move when dragged: its `drag` in the `sketch` query is `fixed` and
  `sketch.set_spline_tangent` refuses it in words ("Tangent handles of
  fit point splines" in [sketch-geometry.md](sketch-geometry.md)).

## Show Dimensions of a sketch

| Command | Fields | Result |
|---|---|---|
| `set_sketch_dimensions_shown` | `sketch` (a planar sketch, `F3`), `shown` | undo step `Show Dimensions of Sketch1` / `Hide Dimensions of Sketch1` unless nothing changes; nothing recomputed; a feature that is not there, or one that is not a planar sketch (a 3D sketch, a plane), is refused |

## Dimensions linked to a parameter

A dimension's `value` in a command may be a parameter's name alone
(`"Width"`, `"d10"`). The dimension then has that parameter for its value
and none of its own, so its `expression` in the `sketch` query is that
parameter's (`20 mm`) and reads like a number typed for the dimension.
The query marks such a driving dimension with `"parameter_link": true`:

```json
{"id": "k2", "type": "length", "line": "c4", "value": "Width",
 "measured": 20.0, "expression": "20 mm", "parameter_link": true}
```

- Marked: a dimension on a user parameter, on another feature's or another
  sketch's parameter, or on a driven dimension's reference.

- Marked too: every dimension of the sketch whose parameter another value
  of the sketch has as well (a dimension, an offset's distance, a
  pattern's spacing). Which of them the parameter was made for is not
  stored, so the first one is marked with those linked to it, until the
  others have values of their own again. A chamfer of equal distances
  holds both with one parameter: both are marked.

- An offset's distance is one value, however many dimensions hold it: they
  are marked only when something else has the parameter too, or when it is
  not the sketch's own.

- Left out for a number or a formula of the dimension's own, also under a
  name (`Leg = 25 mm`: every parameter has a name, so a name is no sign of
  a link), and for a driven dimension.

- Nothing is stored: every design is marked when it is read.

### Feature definitions > spatial_sketch

A 3D sketch holds points with three coordinates and lines, arcs, circles,
splines, ellipses and texts through them, in a frame that follows its
support. Its own commands (`sketch3d.*`) and query (`sketch3d`) edit and
read it: the planar `sketch.*` commands and the `sketch` query refuse a 3D
sketch (`3DSketch1 (F2) is a 3D sketch: the sketch3d.* commands edit it`),
and the `sketch3d` commands and query refuse a planar one. The model side
is `core/sketch/src/spatial.rs` (definition, solver adapter, output),
`spatial_edit.rs` (its edits) and
`core/model/src/document/spatial_sketches.rs`; `docs/architecture.md`, "3D
sketches", says how they fit together.

### 3D sketch commands > Editing 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.remove` | `items` (`p3`, `c4`, `t5`, `k5`), `dependents` (default false) | relations and dimensions, then curves (with their own relations; their points stay where another curve or relation uses them), then points; a point that a curve or relation not listed uses is refused naming them, unless `dependents`; a relation that only lists a point in a plane (`on_sketch_plane`, `on_plane`, a plane-bound shape's) is no use of it: the point leaves its list and the others stay. A text goes by its id (its frame stays); a pattern's `k<n>` removes the pattern and leaves its copies, unbound; deleting a pattern's original deletes its copies ([Mirrors and patterns](#mirrors-and-patterns-in-a-3d-sketch)); deleting a curve a later feature's path lists is refused (`Pipe1 would no longer work: ...`); `Delete` |
| `sketch3d.drag` | `points` [{`point`, `to` [x, y, z]}], `tangents` [{`curve` (an open fit-point spline), `end` (`start` or `end`), `to` [x, y, z]: the wanted end tangent C'(t), the spline's parameter running from 0 to 1}] (a tangent handle's drag, at an end that is free or held by a tangency; a natural end is refused), at least one of the two; `preview` (default false; the command's own field, also inside a script step) | pulls the points and the end tangents toward the targets as far as the relations allow (soft goals: no relation is stored; a tangent reached is kept with the spline as its `tangents`), one undo step `Drag in 3DSketch1`; `preview`: only `points` (every point where it would go), `curves` (each curve's `geometry` as the query gives it, where the drag would take it) and `status`, nothing changes and no step is left |
| `sketch3d.fillet` | `sketch`; `a`, `b` (two lines that share an end: their corner) and/or `points` (corners: points where exactly two ordinary lines end; construction lines are rounded by naming them); `radius` (value: a number, a parameter's name or an expression) | one undo step `Fillet in 3DSketch1` for all the corners; `made` the arcs, `fillets` [{`corner`, `lines` [first, second], `arc`, `center`, `tangent_points` [on the first line, on the second], `corner_lines` (the two construction lines to the corner), `full_lines` (construction lines that took the lines' segment relations)}], `dimension` (the radius dimension), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |
| `sketch3d.trim` | `sketch`; `curve` and `at` ([x, y, z], a place on or near the piece), or `pieces` [{`curve`, `at`}]; `preview` | removes each piece up to the nearest cuts on either side, one undo step `Trim in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |
| `sketch3d.extend` | `sketch`, `curve`, `at` (nearest to the end); `to` (`{"construction": "F3"}`, `{"face": {"body", "face"}}`, `{"sketch": "F4"}` or `{"frame": "z"}`; the next curve when left out); `preview` | `Extend in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |
| `sketch3d.break` | `sketch`, `curve`, `at` ([x, y, z] or a point `p3`); `mode` (`crossings`, the default, or `point`); `preview` | splits it and keeps every piece, `Break in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |
| `sketch3d.offset` | `sketch`, `curves`, `distance` (value); `toward` ([x, y, z]), `corners` (`sharp`, the default, or `round`); `preview` | a copy of a chain in its plane, `Offset in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |

### 3D sketch commands > Mirrors and patterns in a 3D sketch

| Command | Fields | Result |
|---|---|---|
| `sketch3d.mirror` | `sketch`; `entities` (points and lines, arcs, circles and splines, `p<n>`, `c<n>`: a curve's points go with it); `plane` (below; the sketch's YZ plane, `{"frame": "x"}`, when left out) | one undo step `Mirror in 3DSketch1`; `pattern` (its id `k<n>`), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |
| `sketch3d.rectangular_pattern` | `sketch`; `entities`; `directions`: one to three of {`along` (below; the sketch's X, Y and Z axis for the first, second and third when left out), `count` (instances along it, the originals' included), `distance` (value: the spacing, or with `extent` true the distance from the first instance to the last; negative against the direction), `extent`, `symmetric` (the originals in the middle of an odd count)} | as `sketch3d.mirror`'s, `Rectangular Pattern in 3DSketch1` |
| `sketch3d.circular_pattern` | `sketch`; `entities`; `axes`: one or two of {`axis` (below; the sketch's Z axis for the first when left out; the second is needed), `count`, `angle` (value: the total angle; a full turn spreads the instances evenly, a smaller one puts the last at the angle; a full turn when left out), `symmetric`} | as `sketch3d.mirror`'s, `Circular Pattern in 3DSketch1` |
| `sketch3d.edit_pattern` | `sketch`; `pattern` (`k<n>`); a Mirror's `plane`, or a rectangular pattern's `directions`, or a circular pattern's `axes`, as they are to be (a `distance` or `angle` left out keeps its parameter; nothing given changes nothing) | one undo step `Edit Pattern in 3DSketch1`: instances that stay keep their copies and ids (a deleted copy stays out, below), new ones get theirs, those gone take theirs with them |

### 3D sketch commands > Copy and paste of 3D sketch geometry

| Command | Fields | Result |
|---|---|---|
| `sketch3d.paste` | `sketch`; `fragment` (a `sketch_fragment` answer's, of a 3D or a planar sketch); `at` [x, y, z] (where the base point goes: where it was for a 3D sketch's copy, the origin for a planar one); `plane` (`xy`, `yz` or `zx`: a planar copy's plane through `at`, `xy` by default) | one undo step `Paste in 3DSketch2`; `made` (new points, curves and texts in the fragment's order), `kept`, `left_out`, `dropped` (linked references left out), `values`, `warnings` (in words), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |

- **The fragment** has `curves` and no `entities` (a planar fragment always
  has `entities`): that tells the two apart. `sketch` is the sketch it was
  copied from; `base` the first selected item's first point (a line's or
  an arc's start, a circle's centre, a spline's first point, a text's
  anchor) in local coordinates.

### 3D sketch commands > Planar sketch to 3D sketch

| Command | Fields | Result |
|---|---|---|
| `sketch3d.convert` | `sketch` (a planar sketch) | the same feature as a 3D sketch with its ids kept: `uid`, `name`, `type` (`spatial_sketch`), `kept` {`points`, `curves`, `texts`, `constraints`, `dimensions`} (the planar ids kept), `in_plane` (the constraints and dimensions kept in plane), `coincident` (kept as 3D coincidences), `fixes` (the new in-plane fixes), `on_sketch_plane` {`relation`, `points`}, `attachments` (made for linked projections), `references` (projected curves made reference curves), `dropped` (points of those curves that nothing else used), `rewritten` [{`uid`, `name`}], `planar` (what it keeps in the plane, below), `warnings` (what it does not keep, below; left out when nothing), `midpoints` (points made at midpoints, below; left out when none) and `status` (as an edit's); refused as a whole, naming the features in the way |

### 3D sketch commands > Turning a 3D sketch back into 2D

| Command | Fields | Result |
|---|---|---|
| `sketch3d.convert_to_2d` | `sketch` (a 3D sketch) | the same feature as a planar sketch with its ids kept: `uid`, `name`, `type` (`sketch`), `kept` {`points`, `curves`, `texts`, `constraints`, `dimensions`}, `dropped`, `projected`, `notes`, `rewritten` [{`uid`, `name`}] and `dof`; refused naming what lies out of the plane or the features in the way |

## Moving and copying 3D sketch geometry

| Command | Fields | Result |
|---|---|---|
| `sketch3d.move` | `sketch`; `entities` (points and lines, arcs, circles and splines, `p<n>`, `c<n>`: a curve's points go with it); one of `by` ([dx, dy, dz] in the sketch's frame, mm), `from` and `to` (Point to Point: each `"p3"` or [x, y, z]) or `rotate` {`axis` (below; the sketch's Z axis when left out), `angle` (radians, right-handed about the axis)}; `copy` (default false) | one undo step `Move in 3DSketch1`, with `copy` `Copy in 3DSketch1`; the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status`; `made` (with `copy`: the copy of each entity, in order); `held` and a warning when a relation kept geometry from where the move takes it (below) |

## Profiles out of the sketch plane

| Query | Fields | Result |
|---|---|---|
| `spatial_profiles` | `sketch` (optional: a 3D sketch's uid; another feature is refused, `Sketch1 is not a 3D sketch`); or `profile_curves` (optional: a feature's, whose loops are listed) | `[{"sketch", "sketch_name", "component", "region", "profile_curves", "frame", "area", "hash"}]`, a sketch's together, in timeline order |

## Construction sets

| Query | Fields | Result |
|---|---|---|
| `construction_sets` | | every set in the order added: `name`, `component`, `component_name`, `active`, `members` in the order they joined: each with `kind` (`feature`, `body`), its uid (`feature` or `body`), `name` (its current name), `type` (a feature's: `sketch`, `spatial_sketch`, `construction_plane`, …), `exists` (its item, or the feature that made the body, is in the design) and `active` (false for a feature suppressed or after the timeline marker, and a body not at the marker) |

## Selection sets

| Query | Fields | Result |
|---|---|---|
| `selection_sets` | | every set in the order added: `name`, `members`: each with `kind` (`body`, `component`, `feature`), its reference (`body` or `feature`), `occurrence` (the path, `""` in the root), `path_name` (`Arm:1/Pin:2`, when placed by an occurrence), `component` (the component it is in), `name` (its current name: the body's, the feature's, the occurrence's), `type` (a feature's type: `sketch`, `extrude`, `joint`, …), `exists` (its item is in the design) and `active` (false for a feature suppressed or after the timeline marker, and a body that is not at the marker) |

### Measure > Selections by names and as entities

They take what an agent has at hand without looking up ids first, and
every refusal names the values that would be taken (`api::analysis`
`resolve_selection`, `occurrence_path`, `selection_transform`):

- **The entity form.** A selection can be an entity as `ui_state` lists
  the selection and `ui_select` takes it: `kind`, `owner`, `name`,
  `occurrence` (its `geometry`, `reference` and `text` are taken and not
  used, so an entity can be passed on unchanged). `face`, `edge` and
  `vertex` are `{"body": owner, kind: name}`, `body` is `{"body":
  owner}`, `plane`, `axis` and `point` are `{"datum": owner}` (`name`
  empty), each with the entity's `occurrence`; so `{"kind": "point",
  "owner": "origin", "name": "", "occurrence": "O1/O3"}` is that
  occurrence's origin point. `sketch_curve` and
  `sketch_point` are `{"sketch": owner, "curve" | "point": name}`. Other
  kinds (profiles, components, sketches, features) are refused (`a sketch
  entity cannot be
  measured: …`), as is an entity that also gives `body`, `face`, `edge`,
  `vertex`, `datum`, `opening`, `at`, `sketch`, `curve` or `point`.

## Curvature comb

An item is one of:

- a sketch curve, `{"sketch": "F1", "curve": "c3", "occurrence": "O1"}`:
  the curve as the sketch solves now (the evaluation's solve when it is
  of the definition and values there are now, else solved as the
  `sketch` query solves), placed in the design by the sketch's frame and
  its component's occurrence (left out: its only placement). With
  `in_sketch` it stays in the sketch's coordinates (z = 0). A sketch on a
  cylindrical or conical face has its combs in its flat coordinates only
  (`in_sketch`); placed, its item answers an error;

- `{"geometry": {...}}`: a sketch curve's geometry as the `sketch` query
  writes it (a line's `start` and `end`; `center` and `radius`, an arc's
  also `start_angle` and `end_angle`; an ellipse's `major_radius`,
  `minor_radius`, `rotation`; a spline's `degree`, `control`, `weights`,
  `knots`), combed in those coordinates: sketch mode sends the curves it
  has just read, so that a drag's steps are combed without solving the
  sketch again;

#### Feature definitions > combine > Joins that touch only another component's body

The `sketch` query's `frame` is in the sketch's component's coordinates
(as the bodies of the component are); a client that draws a direction from
it in the design moves it by the `world` placement of the occurrence it
shows the sketch at (the `components` query).

### Sketch commands > A source edge merged or split

A model change can make one edge of several that lay on one curve (a disc's
rim that the corners of a prism touching it split into arcs, the corners
moved off it) or split one edge into several (a new face across it). A
linked projection of such an edge follows the edges on the same carrier of
its curve's kind, a circle or arc about one centre (its radius may change,
as for a resize) or a line on one line:

- an arc of what has become one whole circle becomes that circle when its
  ends are used by nothing (no constraint, dimension, curve, pattern or
  text) and nothing on the arc needs an arc (an arc length, a pattern, an
  offset or a text on it; Coincident, Tangent, Equal, Concentric,
  Symmetric, radius, diameter and the distances to a circle hold a circle
  as they hold it); its id and centre stay, and the sketch as it evaluated
  (what the `sketch` query shows and edits start from) has the circle
  without the arc's ends, so the next edit keeps it as a circle; with an
  end used, or something on it that needs an arc, it keeps its span on the
  circle. In a 3D sketch's kept projections (below) an arc always keeps its
  span: a 3D sketch's curves take only their points' places and radii from
  what they follow;

## Copies placed by their parameter steps

- **A Pipe** along a sketch's curves (`path` of `sketch` and `curves`, a
  `sketch_curve` or `sketch_curves`) is built again along the copy's
  solved curves where a pattern's copy steps its values or a Table
  Pattern's row sets them (`PipeDef::placed_tool`): parallel arches whose
  feet the sketch holds on a base circle (the arch's radius an expression
  of the circle's and of the stepped row offset) change span copy by copy,
  the section the same; the warning `Pipe1 cannot be built again with
  stepped values` is gone for them. A path of edges, of a 3D sketch, of a
  curve feature or of another component's sketch, and a mirror's
  reflection, move the finished pipe as before.

## New Bodies and New Components

**Answers.** `add_feature`, `edit_feature` and `preview` list the areas in
`areas`, one row each: `area` (its number), `profiles` (`sketch`,
`region`), `curves` (`sketch`, `curve`) or `edges` (`body`, `edge`),
`bodies` (uids; none for an area the sketch has no more), and with
`new_components` `component` and `occurrence`. The `timeline` query lists
the components in `made_components`.

#### Wing edges, skins, joints > Edge stock

| Field of `edges[]` | Meaning |
|---|---|
| `id`, `name` | `e1` to `e499`, each once; left out: Leading Edge or Trailing Edge |
| `side` | `leading` or `trailing` |
| `section` | `fitted` (`width`, `end_width`: the wing's own front or rear part), `triangular` (the same at the trailing edge), `rectangle` (`width` along the chord, `height`), `round` (`diameter`) or `sketch` (`profile`: a closed profile with its origin at the edge, x into the wing and y up) |
| `start`, `end` | over which part of the span |
| `clearance` | between the stock and the ribs; left out: 0 |
| `machining_allowance` | left on every side of the blank it is cut from; the finished part and the ribs do not change. Left out: 0 |
| `material`, `grain` | a material's id; `span` (left out), `chord` or `diagonal` |

#### Wing edges, skins, joints > Lightening openings

| Field of `lightening[]` | Meaning |
|---|---|
| `id`, `name` | `l1` to `l499` |
| `ribs`, `exclude` | the rib groups' ids (left out: all); ribs without them, by their keys (`r1:root`) |
| `shape` | `round`, `ellipse`, `rounded_rectangle` (`corner_radius`), `outline` (`corner_radius`: along the rib's outline between two upright sides) or `sketch` (`profile`, put into the middle of each bay) |
| `chord_start_ratio`, `chord_end_ratio` | the part of the chord they are in |
| `kept` | parts of the chord that stay whole: `id` (`x1`), `start_ratio`, `end_ratio` |
| `edge_width` | the least distance to the rib's outline |
| `web_width` | the least distance to any other opening |
| `maximum_width`, `maximum_height` | of one opening; a longer bay gets several |
| `minimum_size` | one that would be smaller is left out; left out: 3 mm |

### Feature definitions > boundary_surface

A new surface body of one face `<feature>:boundary`, either a filled loop
(`boundary`, Boundary Surface's Type Fill a Loop) or a network (`u` and
`v`, Type Network). Each curve entry is one of:

- a chain of sketch curves (`sketch`, `curves`, `chain`; a planar or a 3D
  sketch, projected curves too);

Refused when added, in words:

- an entry of none or several kinds (`a boundary curve is sketch curves, a
  body's edges, a feature's curve or a point, one of them`); `curves`,
  `chain` or `portions` without `sketch` (`sketch curves of a boundary need
  their sketch`); `edges`, `openings` or `face` without `body` (`edges of a
  boundary need their body`); a feature that makes no curve;

### Surface modelling > Sketches on general cones and cylinders

The `sketch` and `sketch_surface` queries' `surface` has `kind`
`general_cone` or `general_cylinder`, `axis` the face's line at the
origin, `radius` the face's size and a `lattice`: `{"from": [x, y], "to":
[x, y], "count": n, "points": […], "normals": […]}`, `n` by `n` sketch
points from `from` to `to`, row by row along `x`, with their points on the
face and outward normals, which the view draws between. The rays and the
curves' polylines are the model's exact map.

#### Feature definitions > hole > A hole's placement sketch

In one undo step, named as the hole's add, the model adds a sketch on
that face (`plane: {"face", "body"}`, in the command's `component`) with
a point where each place puts its hole (the `place_frame` origin), each
place's lines projected into it once, linked (a body's edge by its
name, a sketch line as it is, an origin or construction axis as a
datum), and each point's two distances as driving `point_line_distance`
dimensions to them (a number's size, an expression as it is); then the
hole with its placement replaced by `{"type": "sketch_points", "sketch":
<the sketch>, "all": true}`. The reply is `add_feature`'s with `sketch`,
the sketch's uid. All or nothing: a place that does not resolve, a
projection or dimension refused, or the hole refused leaves the design
and its undo history as they were. Refused before anything is added: an
empty list (`placement_sketch lists the places of the holes: one at
least`), a place off a face of a body (`the holes of a placement sketch
are placed on a face of a body`), places on two faces (`... are placed
on one face`), another feature than a hole (`a placement sketch is a
hole's: placement_sketch goes with a hole only`), and `uid`, `after`,
`index` or `fit_faces` with it (both are added at the marker). The
preview takes the field too and shows the definition as it is: the
application gives the holes at the clicked points as a `face` placement,
so the preview makes no sketch and Cancel leaves none.

### Feature definitions > sheet_contour

| Field | Meaning |
|---|---|
| `rules` | The `sheet_rules` feature (or its definition inline, above). |
| `sketch`, `curves` | Sketch lines joined end to end, in the order the chain runs: the first line runs away from the second; a single line runs from its start. A line touching none of the chain before it starts a further chain (below). An arc between two lines is the bend there ([Arcs in a Contour Flange's chain](#arcs-in-a-contour-flanges-chain)). |
| `width` | The sheet's extent along the sketch's normal (against it with `reverse`); with `symmetric`, its whole width. Above 0. |
| `side` | `right` (the default) or `left` of travel, seen from the sketch's front: the material's side of the chain; `center`: the lines are the sheet's middle (below). |
| `reverse` | The width runs against the sketch's normal (with `width2`, both widths turn). |
| `radius` | The bends' inside radius for this feature only (default: the rules'; the rules keep theirs). Above 0. |
| `width2` | Two Sides: the sheet also runs that far on the other side of the sketch plane, against `width`'s way; 0 or more. |
| `symmetric` | Symmetric: `width` is the whole width, split evenly about the sketch plane. Not with `width2`. |
| `new_component` | New Component (below). |
| `length`, `lines` | Measured: what the lines' lengths are, virtual sharp to virtual sharp or the finished straights ([Contour Flange by Tangent Length](#contour-flange-by-tangent-length)). |

### Feature definitions > sheet_contour_flange

- `sketch` and `curves`: the cross-section, sketch lines joined end to end
  into one open chain, listed in any order. The sketch lies in a plane at
  right angles to the edge that crosses it, and the chain starts on the edge:
  on its corner line on the panel's front surface or on its back surface
  (within 0.001 mm). That surface is the one the chain stands for, carried on
  through the bends: each corner, the first one where the chain leaves the
  panel among them, is the virtual sharp of a bend of the rules' radius (or
  `radius`), and the material stays on the panel's side of the chain. A bend
  towards the panel's back has its front outside: on the front the chain is
  set back from its corners by the outer setback `(r+t) tan(a/2)`, on the
  back by the inner one `r tan(a/2)`, and the other way round for a bend
  towards the front. Line `k`'s wall is its length less the setbacks at its
  two ends; the first bend's tangent line lies its setback inside the panel,
  which is cut back to it, as Flange's position Inside (outer setback) or
  Outside (inner setback) cuts.

### Feature definitions > sheet_contour_roll

- `curves`: lines and arcs of `sketch` joined end to end, in the order the
  profile runs (the first runs away from the second; a single one runs from
  its start), each picked once. They are the sheet's surface on the rules'
  reference side, as a `sheet_contour`'s chain is; the material lies the
  rules' thickness to the right of the profile seen from the sketch's front
  (`side: "left"`: to its left; `center` is refused: `a contour roll's
  material lies on one side of its profile, right or left`). A corner between
  two lines is the virtual sharp of a bend of the rules' bend radius
  (`radius`: the bends' inside radius), the lines set back from it as a
  Contour Flange's are; arcs are taken as drawn and must run on tangent to
  the curves beside them (`the profile turns a corner beside an arc: …`). An
  arc whose inside radius would be 0 or less is refused (`an arc of the
  profile is tighter than the sheet's thickness: …`).

### Feature definitions > sheet_punch

| Field | Meaning |
|---|---|
| `body` | the sheet-metal body |
| `sketch` | a sketch on the front or back surface of one of its flat faces; may be left out when the points are all `vertices`: the first vertex then decides the face and the surface the forms stand out of, and `angle` turns the forms from the face's own x axis (the axis a sketch made on the face gets) |
| `points` | the sketch's points (`"p3"`) or the centres of its circles and arcs (`"c5"`), or coordinates in it (`[x, y]`): one form at each; all on the face holding the first |
| `vertices` | optional: vertices (`{"body", "vertex"}`) of bodies of the punch's component lying on the panel's front or back surface (within 0.00001 mm) and on its material: one form at each too, after the sketch's points |
| `form` | `louver`, `dimple`, `knockout`, `lance`, `flanged_hole` or `component` (a form of the user's own) |
| `tool` | with `component`, needed: the body pressed into the sheet, the form's outside, read in its own component's coordinates, standing on that component's XY plane (the face) and rising along its Z axis (out of the face, as `direction` says); its X axis is the form's length (`angle` turns it) |
| `cutter` | with `component`, optional: a body cut through the sheet as it is, in the same coordinates (a hole, a slot, a louver's opening) |
| `length`, `width` | a louver's or a lance's length (along the form, at `angle`) and width (across), on the face |
| `height` | how far a louver, a lance or a flanged hole's collar stands out of the face |
| `diameter` | a dimple's diameter on the face (its lips' virtual sharps), a knockout's disc, a flanged hole's hole (at the collar's top) |
| `depth` | how far a dimple stands out of the face (its top) |
| `draft` | a dimple's wall (default 30 degrees) or a flanged hole's collar (default 0) slanted from square to the face; a slanted collar is a countersunk form |
| `radius` | the inside radius of a dimple's bends (default: the rules' bend radius) |
| `tabs`, `tab_width`, `slot` | a knockout's tabs holding its disc (1 to 12, default 2), each tab's width on the disc's rim (default twice the thickness) and the slots' width (default the thickness) |
| `open_side` | a louver's open side, `left` (default) or `right` of its length seen from the side it stands out of |
| `direction` | `out` (default): the forms stand out of the sketch's face; `in`: out of the other surface (the face pressed in) |
| `angle` | the forms' length from the sketch's x axis (default 0) |
| `clearance` | how far every form keeps clear of the face's bends (default twice the thickness and the rules' bend radius) |
| `flat` | how the Flat Pattern draws the forms: `formed` (default: the outline on the face and the inner lines, a louver's or a lance's creases where its ends reach the top, a dimple's top, a knockout's slots, a flanged hole's hole and collar), `footprint` (the outer outline only) or `mark` (a cross at each point, along the form's axes) |

`tool`, `cutter`, `vertices` and `sketch` are left out of the saved
definition when not used. A built-in form takes only its own sizes
(`length`, `width`, `height` for a louver or a lance; `diameter`, `depth`,
`draft`, `radius` for a dimple; `diameter`, `tabs`, `tab_width`, `slot` for
a knockout; `diameter`, `height`, `draft` for a flanged hole) and needs the
ones without a default; another is refused (`a dimple takes a diameter, a
depth, a draft and a bend radius`). Sizes are measured on the side the form
stands out of.

Code: `core/model/src/features/sheet_punch.rs` (the definition; `tool`,
`cutter`, `vertices`, the optional `sketch`), `core/model-leaves/src/sheet/punch.rs`
(the forms' sections, footprints and drawings; `PunchShape::Component`,
`SheetPunch::outline`), `core/model/src/sheet/folded/punch.rs` (the solids,
the checks, the rebuild, Fold; `place`, `component_tools`),
`core/model/src/sheet/flat.rs` (`FlatForm`),
`core/model/src/sheet/flat_dxf.rs` (`FORM`), `app/commands/SheetCommands.cpp`
(Punch), `app/MainWindowSheet.cpp` (`showFlatForms`), `app/OcctViewer.cpp`
(`setFlatForms`). Tests: `core.model` (`sheet/punch_tests.rs`: each form's
surfaces a thickness apart, the louver's opening, the knockout's slots,
footprints, outlines and marks, a component's form's footprint, outline and
mark, the refusals), `core.model.sheet` (`sheet_punch_tests.rs`: the state,
save and reopen, a size and a point edited, the Flat Pattern's forms in the
three ways and the DXF layer following them, a sheet without forms, the
refusals; `sheet_punch_form_tests.rs`: a library part with options as a
form at four points, kept, saved and reopened, following its option, the
Flat Pattern's three ways; a dimple at a vertex without a sketch; the
refusals), `cli.sheet_punch` (louvers and dimples at four points of plates
and of their flanges with OCCT, each a thickness thick, a later cut
rebuilding them, the DXF's form layer in the three ways, a form near a bend
and one off its face refused), `cli.sheet_punch_form` (OCCT: a component's
boss and pin at four points, the volumes, the boss's height changed), the UI
test `tools/ui-sheet-punch-test.sh` (dimples picked at four points, the
plate shown flat with the forms formed, as footprints and as center marks,
the form changed to a component's).

### Feature definitions > sheet_bead

| Field | Meaning |
|---|---|
| `body` | the sheet-metal body |
| `sketch` | a sketch on the front or back surface of one of its flat faces (the bead's face) |
| `curves` | the sketch's lines, arcs and circles: the centre lines. Those meeting end to end make one bead; separate chains are separate beads of the feature |
| `profile` | `round` (default: a circular arc across, at most half as deep as it is wide), `u` (flanks normal to the face, a bottom of radius `width / 2`), `v`, `trapezoid` (flanks at `angle`, a flat crown) |
| `width` | across the bead on its face, between the lips' virtual sharps |
| `depth` | from the face to the crown's virtual sharp |
| `direction` | `out` (default): the face stands out, a rib on its side; `in`: the face is pressed in, the rib on the other side |
| `ends` | `round` (default: the section turned half a turn about the end) or `run_out` (a straight ramp from the face up to the crown) |
| `run_out` | a run-out's length along the centre line between its virtual sharps (default: the width) |
| `angle` | a trapezoid's flank angle to the face (default 60 degrees) |
| `radius` | the inside radius of the bead's bends (default: the rules' bend radius) |

### Queries > contour_roll_join

Which sheet body a [sheet_contour_roll](#sheet_contour_roll) with this
profile (`sketch`, `curves`) would join: `{"body": "F3.b0"}`, or `{"body":
null}` when the profile is not one line or lies along no free straight edge
of a flat face of a valid sheet, on the edge's end face from one end of the
edge to the other (a sheet of a contour roll or a lofted flange is not
offered). The Contour Roll panel asks it when the profile is picked and gives
the roll that `body`.

### Flat Pattern > DXF export

The layers of the table are declared even when empty. Coordinates are the pattern's frame
([Seen From and the drawing's frame](#seen-from-and-the-drawings-frame)), so
the drawing stays put when the body is edited, and are written in `units`
(the design's length unit when left out; `mm`, `cm`, `m`, `in`, `ft` and the
other units `set_units` reads; `unit` is an older name of it) with `$INSUNITS`
and `$MEASUREMENT` set
([DXF units](import-export.md#the-length-unit-of-dxf-files)).
`version` is `r2000` (default) or `r12`. The answer has `path`, `body`, `unit`
and `units` (both the unit written), `stationary`, `reference_side`,
`entities`, `layers` (`name`, `entities`), `bends` (`up`, `down`) and `bounds`
(in the unit). `mitcad-cli export-flat` runs it; MCP's `model_export` takes
`format: "dxf"` with `flat_pattern` (the body) instead of `sketch`. It is a
file IO command.

### Sheet process profiles > sheet_bump_bend

Bump Bending makes a smooth turn on a press brake as a series of small
bends (hits), every bend line straight and parallel across the whole width
of one continuous sheet. The
designer gives the turn wanted; MitCad works out the number of hits, each
hit's angle, the bend lines' places and spacing, the flats between them
and the developed lengths. The target is one of two sources, kept as a
live reference (an edit of it rebuilds the hits):

- **A sketched profile** (`rules`, `sketch`, `curves`, `width`, `side`,
  `reverse`, as a standalone [sheet_contour](#sheet_contour)'s): lines
  joined end to end, and between two of them a curve tangent to both: an
  arc, or another open curve that turns one way (an elliptical arc, a
  spline). The result is a new sheet body (`b0`) whose every such curve is
  a series of hits; a corner where two lines meet stays a single bend of
  the rules' radius.

| Field | Meaning |
|---|---|
| `body`, `bend` | An existing bend's sheet body and the bend (`{feature, slot}`). |
| `rules`, `sketch`, `curves`, `width`, `side`, `reverse` | A profile's rules, sketch, curves (in the order the chain runs: the first runs away from the second), the sheet's extent along the sketch normal, the material's side (`right`, default; `left`; `center`) and the width against the normal. |
| `tooling_radius` | **Tooling Radius**: every hit's inside radius; none: the rules' bend radius. |
| `min_radius` | **Minimum Inside Radius**: the smallest the tooling makes; a Tooling Radius below it is refused. |
| `count` | Manual: the **Number of Bends** of each turn, a whole number from 1 to 1000; none: Automatic. |
| `max_angle` | Automatic: the **Maximum Angle per Bend**, above 0 and below 180 degrees. |
| `deviation` | **Maximum Deviation** of the formed inside profile from the target's, mm; none: 0.5. |
| `compare` | Keeps the target's and the formed inside sections as two polylines (the [feature_inputs](core.md#feature-inputs) query's `edges`), shown while the feature is selected or hovered on the timeline. Off by default. |

## Insert Sheet Parts

Insert Sheet Parts (the Sheet Parts tab's **Insert Sheet Parts…**) makes
sheet parts, each in a component of its own, from a 2D drawing (DXF, DWG or
SVG) of flat parts: a cut sheet of a laser, a router's or a boat builder's
panels. It is two commands, so that the closed profiles can be chosen by
hand in between, as Extrude's profiles are picked in a sketch:

| Command | Fields | Result |
| --- | --- | --- |
| `sheet.insert_source` | `path` (a `.dxf`, `.dwg` or `.svg` file), `plane`, `occurrence`, `context` (as `sketch.create`'s), `unit` (of a DXF or DWG drawing that names none: `mm` by default, `cm`, `m`, `in`, `ft`), `scale` (an SVG drawing's, 1 by default), `at` (where the drawing's origin goes in the sketch, [0, 0] by default), `layers` (the layers read; all when left out), `bend_layers` (layers of bend lines: read as construction lines), `gap_tolerance` (mm, 0 to 10, 0.01 by default), `name` (the sketch's; `<file> Sheet` by default) | `sketch`, `name`, `format`, `unitless`, `curves`, `record`, `layers`, `regions`, `automatic`, `bend_lines`, `texts`, `open_ends`, `duplicates_removed`, `gaps_closed`, `warnings`; undo step `Insert Sheet Parts from <file>` |
| `sheet.parts_from_sketch` | `sketch` (the source sketch), `profiles`, `layers`, `thickness`, `material`, `process`, `bend_radius`, `bend_lines`, `texts`, `keep_layout` (false), `layout_margin` (mm, 10), `same_shapes` (true), `with_source_step` (false) | `components`, `parts`, `parameters`, `layout`, `source`, `warnings`; undo step `Insert Sheet Parts` (with `with_source_step` the source step's) |

### Insert Sheet Parts > Insert Sheet Parts: the parts

| Field | Meaning |
| --- | --- |
| `profiles` | the chosen profiles of the source sketch, as a Face takes them (`{"sketch", "region"}`, `sketch` may be left out), each with its `layer` and optionally its own `name`, `thickness` and `material` |
| `layers` | `{name, thickness, material, process, bend_radius}` per layer: `process` `metal`, `board` or `laser_sheet` (left out, the material decides: wood and plastics are Laser Sheet), `bend_radius` the inside radius (the thickness when left out) |
| `thickness`, `material`, `process`, `bend_radius` | for the parts whose layer gives none |
| `bend_lines` | `{curve, stationary_side, angle}`: a straight line of the source sketch inside a part (a bend layer's, or any line picked), the side of the directed line that stays (`left` by default) and the signed angle (90 degrees by default) |
| `texts` | the source's `texts`: a part is named by the text inside it |
| `keep_layout` | a cut sheet and nests with the parts where the drawing has them (below) |
| `same_shapes` | parts of one shape as occurrences of one component (below) |
| `with_source_step` | when the last undo step is the source sketch's, this command joins it: one undo takes back the sketch and the parts |

### Insert Sheet Parts > sheet_swept_flange

- `sketch`, `curves`: the flange profile, sketch lines and arcs joined end
  to end, in a plane square to the path at one of its ends. It starts on
  the edge's corner there, on the face's front or back, and is that surface
  of the sheet carried on. A corner between two lines is a bend. Where the
  first line leaves the face at an angle the bend starts at the edge.

### Components and occurrences > Selectable of a whole occurrence

`set_selectable` ([Selectable bodies and
sketches](app-and-agents.md#selectable-bodies-sketches-and-occurrences)) also takes an
occurrence alone, with neither `body` nor `sketch`: `{"cmd":
"set_selectable", "occurrence": "O1", "selectable": false}`, a component
row's **Selectable**. Undo step `Make Part:1 Unselectable` / `Make Part:1
Selectable` (the occurrence's name) unless nothing changes; nothing
recomputed; an empty path or one that is not placed is refused.

### Assembly poses and positions > Positions of an assembly

| Command | Fields | Result |
|---|---|---|
| `capture_assembly_position` | `name` (`Position1`, `Position2`, … when left out; a name another Position has is refused), `parameters` (the parameters it keeps, by name; the configuration's options when left out; `[]` for none) | the Position (below); Capture Position (the Assemble group): a new Position of the joints' values and the parameters; one undo step `Capture Low` that recomputes nothing |
| `recapture_assembly_position` | `position` (required), `parameters` (those it kept when left out) | the Position; captured again where the design stands, its id and name kept, so the projections made in it follow; one undo step `Capture Low Again` |
| `rename_assembly_position` | `position`, `new_name` (both required; not empty, not another Position's) | the Position; the projections keep it (they name its id); one undo step `Rename Low` |
| `delete_assembly_position` | `position` | `deleted` (its id), `users` (the sketches that still name it); their projections keep their last geometry and warn that the saved position is gone; one undo step `Delete Low` |
| `show_assembly_position` | `position` | the Position; Show Position: the design's joints driven to the Position's values (within their limits, the motions linked to them following, as Play Study keeps a step) and its parameters set; one undo step `Show Low`. Projections made in Positions do not move |
| `set_projection_position` | `sketch` (F<n>), `projection` (the index in the `sketch` query's `projections`, from 0) (both required), `position` (null or left out: the design as it is) | `sketch`, `projection`, `position`, `warnings`; the Position a linked projection of another component's body sees its source in, picked again; one undo step, the projected curves follow |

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

**What is copied.** `copy_drawing_items` gives the selected items as the
design file keeps them: whole views (with their annotations, the lines,
arcs, texts and hatches drawn in them and their local sections), linked
views ([Linked drawing views](#linked-drawing-views)) under `linked`,
annotations and drawn items of views not copied (`view_items`, each with
its view's id), text notes (`notes`) and what is drawn on the sheet
(`sketch`), with `anchor`, the middle of their places (views' places,
tables' corners, notes' and drawn items' points). An id the sheet does not
have, or nothing at all, is refused.

### Local sections > Adding and editing local sections

`edit_drawing_view` takes:

- `add_local_section: {"boundary": [[x, y], …], "depth": d}`: the
  boundary's corners as sheet points (at least three, the last not
  repeated, its sides not crossing, enclosing an area), `depth` model mm
  above 0. Kept in the view's own coordinates, so it moves, scales and
  turns with the view (a turn on the sheet turns it), and follows the
  model. Its other fields: `shape`, `sketch_at` or `sketch`
  ([Boundaries](#boundaries)) and `depth_from` ([A local section's picked
  depth](#a-local-sections-picked-depth)).

- `edit_local_section: {"index": k, …}`: the `k`-th local section changed
  in place, what is left out kept:
  - `boundary` with `shape`, or `sketch_at`, or `sketch` (as
    `add_local_section` takes them): its boundary drawn again; its depth
    value and its depth's pick kept. `shape` alone: the same corners run
    another way (not to or from `sketched`).
  - `depth`: its depth value.
  - `depth_from`: a new pick; `null` gives the pick up (the depth value
    cuts again).

The `drawing` query lists each view's `local_sections` (`boundary` in the
view's coordinates, `depth`, and `shape`, `sides`, `sketch` and
`depth_from` as below). In files a view stores them as `local_sections`
(left out when it has none).

### Local sections > Boundaries

`add_local_section` (and each entry of `local_sections`) also takes:

- `sketch_at: [x, y]`: a sheet point on a line or arc drawn in the view
  (`add_drawing_annotation` `type` `line` or `arc` with `view`), within
  3 mm of paper: the boundary is the closed loop of the view's drawn lines
  and arcs through the nearest one whose ends lie within 0.5 mm of paper
  of each other (drawn lines' ends meet only as near as they were
  clicked), made to meet exactly by moving a line's end to the other's
  (two arcs must meet within 0.00001 mm), or a whole circle alone. Its
  shape is `sketched`; the loop is kept in the local section (`sides`) and
  linked to the lines and arcs (`sketch`, [Linked sketched
  boundaries](#linked-sketched-boundaries)). The lines stay drawn as they
  are. No `boundary` with it.

### Local sections > Linked sketched boundaries

A sketched boundary is linked to the lines and arcs drawn in the view that
it runs along: the local section keeps their ids as `sketch` (in the
loop's order, the line clicked on first, run the way it is drawn) beside
its `sides`, in the `drawing` query and in files.

- **Given again:** `add_local_section` and each entry of `local_sections`
  take `sketch: [id, …]`, the ids of lines and arcs drawn in the view (as
  the query lists a linked one's `sketch`), in place of `sketch_at`: the
  closed loop of those, from the first, linked. So `local_sections` can
  give an existing sketched boundary again (with another depth, beside the
  others). Refused in words: an id that is no line or arc drawn in the
  view, one given twice, lines and arcs that do not close a boundary,
  branch or close before the last one, `sketch` with `sketch_at`, corners
  or another `shape`.

- A sketched boundary without `sketch` in a file is a copy, which edits of
  the lines do not move.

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

## Inserted drawings of many segments

A drawing inserted with `sketch.import_dxf` keeps every polyline segment
as its own line or arc (nothing fitted, joined or simplified), so a
detailed drawing is tens of thousands of points and curves, and an
extrusion of a long outline gives names that spell every segment of the
outline (its caps, and each edge and vertex on them). What keeps such
sketches and names quick:

- **Entity lookups.** Entities are in the order of their ids as made, so
  `SketchDef::entity` (`core/sketch/src/def.rs`) halves them first and
  goes through them only for an entity elsewhere; the `sketch` query
  gathers the projected curves once, not per segment of each region.

- **The insert's answer.** `sketch.import_dxf` and `sketch.import_svg`
  answer `region_count`, the profiles the sketch has after the insert, so
  the window's log line needs no whole `sketch` query.

Each stage is timed with the real kernel by `cli.dense_dxf_timing`
(`tools/cli/dense-dxf-timing-test.py`, label `timing`): a generated
drawing of 22 571 polyline vertices inserted (Insert DXF at most 3 s, the
`sketch` and `profiles` queries at most 1 s each; exactly its 22 571 lines
and arcs, 27 621 sketch points (the shared vertices and the 5050 arc
centers) and 203 profiles); a generated design of a 777-segment outline
with two pockets: each pocket's depth edited (at most 3 s each), a new
sketch on XZ and one on XY (at most 1 s each), a line in the first (at
most 1 s) and the top face's outline projected into the second (at most
3 s; exactly its 777 curves). With the reported files under
`MITCAD_MITCAD_REPORTED` (found by content id, never committed) the same
stages on them. Every stage's time is printed before the limits are
checked.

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

### Annotations on drawing views > Lines, arcs, texts, rectangles and hatches

- **`line`** (`points`: its two ends), **`arc`** (`points`: its centre,
  its start and its end, counter-clockwise from the start; an end the way
  the start lies makes a whole circle) and **`text`** (`at`, `text`,
  `height`), each with a `view` or, instead, a `sheet` (0): points are
  sheet millimetres. On the sheet they are kept in sheet millimetres (a
  text on the sheet is a text note); in a view in its coordinates (model
  millimetres in the view's plane), so that they move, scale and turn with
  the view. Their ids are the drawing's annotation ids. Undo steps `Add
  line 4 to Drawing1`, `Move arc 5 of Drawing1`, `Edit text 6 of
  Drawing1`; `delete_drawing_annotation` deletes them, and a view's
  deletion takes its own along. Refused: other annotations' fields on
  them, a line of no length, an arc of no size or turning backwards, a
  text without its text or place, a pen for a text, `points` or `pen` for
  other annotations (`… no points or pen`), a text in a sheet's `sketch`
  in a file.

- **A hatch** (`"type": "hatch"`) with a `view`, `at` (a sheet point
  inside the area), `angle` (45 (default) or 135 degrees) and `spacing`
  (paper mm, 0.5 to 20; default 2.5, section hatching's plain one): the
  area of the view around `at` that its visible edges (lines, arcs and
  circles as they are, polylines as lines, B-splines as themselves) and
  its own lines and arcs as drawn close, found with the sketches' region
  finder (`mitcad_model::sketch::regions`): the area the point lies in,
  its holes left out. The point is kept in the view's coordinates and the
  area found again on every draw, so it follows the design. Drawn by
  `hatching::draw` on the hatch pen in its group (`sketch`, `A<id>`), so
  it is in the sheet and in every export and print as section hatching is
  (DXF and DWG on the `HATCH` layer). Where no area closes around the
  point it is `broken: true` with `no closed area lies around its point:
  …` and listed beside the view. `edit_drawing_annotation` takes `angle`,
  `spacing`, `at` and `move`. Refused: on the sheet (`a hatch is drawn in
  a view`), `points`, a pen, a text or a height, a spacing out of range,
  `angle` or `spacing` on anything else. File: `{"type": "hatch", "id": 7,
  "at": [x, y], "angle": 45, "spacing": 2.5}` in a view's `sketch`.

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

### Drawing annotations' commands and queries > `drawing`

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

**Groups and pens.** With `geometry` the sheet asked for gives its
`groups` as the export writes them (`class`, `id`, `color`, `items`:
`{"line": [a, b], "pen"}`, `{"arc": {"center", "radius", "start",
"end"}, "pen"}`, `{"polyline": points, "closed", "pen"}`, `{"fill":
points}`, `{"shade": points, "from", "to", "colors"}` (a linear gradient:
`colors[0]` at `from`, `colors[1]` at `to`, sRGB 0–1), `{"text", "at",
"height", "width", "angle", "anchor"}` (`width`: how wide the layout
measures the text in sheet millimetres, Helvetica's advances as the PDF
writes it; the application paints it that wide), `{"image", "format",
"at", "size"}`) and `pens`, the writers' widths and dashes of the pens in
sheet millimetres (`{"thick": {"width": 0.35, "dashes": []},
"extra_thick": {"width": 0.7, …}, …}`; the application draws the sheet
with them): `thick`, `extra_thick`, `thin`, `hidden`, `hatch`, `chain`,
`frame`, `dashed_thick`, `dashed_extra_thick`, `chain_thick`,
`chain_extra_thick`, `phantom`, `phantom_thick`, `phantom_extra_thick`.
Groups: `view` (`id` `view-front`, … by its direction, `view-section`,
`view-detail`, else `view-V<id>`; each view drawn names the `group` of its
lines), `view-label`, `section-line`, `detail-circle`, the annotations'
(`dimension`, `center-mark`, `edge-extension`, `note`, `hole-callout`,
`datum`, `feature-control-frame`, `surface-finish`, `balloon`,
`weld-symbol`, `edge-break-symbol`, `hole-table`, `parts-list`,
`bend-table`, `sketch`, each `A<id>`; `model-annotation`, `M:<name>`;
`retrieved-dimension`), `frame`, `zones` ([A sheet's
zones](drawing-views.md#a-sheets-zones)), `title-block`, `revision-table`.
A group drawn faded on the screen has `alpha`, its opacity from 0 to 255
(128); left out, it is opaque. It is a line, an arc, a text or a hatch of
the sheet's own (`sketch`) on a locked layer, or beside a block or an
external reference edited in place in that sheet's paper space. Plots and
exports draw it as it is.

## Exporting drawings with `model_export`

MCP's `model_export` does not refuse a field given at its schema's
default, or null, where the export does not take it: `labels` false
without `cut_sheet` (a drawing's PDF or SVG with `"labels": false`, as a
client that fills the schema's defaults sends it), `points` true without
`sketch`, and `on_bed` false, `center`, `drop` and `auto_orient` true,
`spacing` 5, `print_colors` and `print_textures` false, `effort` 100, `velocity` 1 for a format
that does not take them; such a field is not passed on (the export takes
the same default). A value that asks for something is refused: `labels`
true without `cut_sheet` (`labels is only accepted with cut_sheet`),
`points` false without `sketch`, a bed field other than its default for a
PDF. Code: `core/ffi/src/mcp.rs` (`export_plan`, `given_field`,
`EXPORT_DEFAULTS`). Tests: `core/mcp/src/export_plan_tests.rs`
(`core.mcp`; the plan is `mitcad_mcp::export_plan`),
`tools/cli/mcp-test.py` (`test_model_save_open_export_and_eof`: a
drawing's PDF with the defaults filled in, `labels` true refused).

## Notes on sketch geometry

| Field | Meaning |
|---|---|
| `sketch` | the sketch, its feature's uid (`"F3"`): a `sketch` or a `spatial_sketch` |
| `curve` / `point` | one of its curves (`"c4"`) or points (`"p2"`) |
| `occurrence` | the occurrence that places the sketch's component, as for a body |
| `along` | where on the curve the arrow points: the share of the way along the curve's parameter from its start (0) to its end (1; a closed circle once round from its start); its middle when left out. None for a point |
| `gone` | `true` once its curve or point was deleted (below); left out otherwise. Set by the model only |

## Drawing sketches

- `add_drawing_sketch` adds an empty sketch (`name` optional, `Sketch1`,
  `Sketch2`, … by default) and answers its `sketch` id. With
  `"project": true` the lines, circles and arcs the view draws are
  projected into it as linked reference curves (at most 400); on a model
  space view those of its 2D drafting ([Drawing sketches on a model space
  view](#drawing-sketches-on-a-model-space-view)).

### Drawing sketches > The design sketch's commands on a drawing sketch

- The commands taken are those whose results a drawing sketch keeps
  (points, lines, circles and arcs with their constraints and
  dimensions): `add_point`, `add_line`, `rectangle`, `circle`, `arc`,
  `polygon`, `slot`, `add_constraint` (with `check` too), `add_dimension`,
  `set_dimension`, `set_driven`, `set_signed`, `set_diameter`,
  `set_dimension_text`, `set_active`, `remove`, `set_construction`,
  `set_fixed`, `drag`, `move`, `scale`, `offset`, `mirror`, `trim`,
  `extend`, `break`, `fillet`, `chamfer`, `extend_to_meet`,
  `separate_point`, `add_equal_spacing`, `edit_equal_spacing`,
  `auto_constrain` and the outline repairs `join_open_ends`,
  `close_with_line`, `remove_duplicates`, `merge_regions`,
  `fit_lines_and_arcs`, `check` and `clean_up`, each with the same fields
  as on a design sketch. Any other is refused in words, and so is an edit
  that would leave something else in the sketch. The JSON Schemas of these
  commands (`model_reference {"command": "sketch.add_line"}`) list
  `drawing_sketch` beside `sketch`: one of the two is given.

- The answer is the design sketch's, with `drawing_sketch` in place of
  `sketch` and the degrees of freedom left (`dof`).

- The `drawing_sketch` query with `"form": "sketch"` answers the sketch
  in the `sketch` query's form (its entities with their solved geometry,
  constraints, dimensions with their expressions and what they measure,
  the solve's status and notices), with `drawing_sketch`, the view's
  `map`, the sketch's own `frame` (the XY plane) and the `projected`
  curves. A drawing sketch has no regions and no profiles.

### Import and export > Point files into sketches

| Command / query | Fields | Result |
|---|---|---|
| `sketch.import_points` | `sketch`; `path` (a `.csv`, `.txt` or `.dat` file) or `text` (its text: nothing is read); `as` (`spline`, the default, or `points`); `scale` (the file's numbers in the design's length unit, times this; default 1); `at` (where the file's origin goes, mm, default [0, 0]; an airfoil's leading edge); `closed` (default: when the first and last points coincide; refused for an airfoil); `tolerance` (mm; default the larger of 0.01 mm and half the file's last decimal place times `scale`, or times the chord for an airfoil); `airfoil` (default: when the file is one; false reads an airfoil file as plain points); for an airfoil `chord` (mm, default 100, in place of `scale`), `angle` (the angle of attack, radians, default 0: positive raises the leading edge), `pivot` (the share of the chord that `at` places and `angle` turns about: 0 the leading edge, the default; 0.25 the quarter chord), `flip` (mirrored across the chord, default false), `close_trailing_edge` (default true) | as other edits, and `curves` and `points` (how many were made), `spline`, `closing_line` and `leading_edge` (their ids or null), `fit` (`through`, `least_squares` or null for points), `control_points` (a fitted spline's), `fit_points` (a spline's through the points), `closed`, `airfoil`, `airfoil_name` (an airfoil file's name line, or null), `tolerance` and `deviation` (mm: the largest distance of a file point from the spline), `warnings`; one undo step named after the file, `Insert naca2412.dat` (`Insert Points` for a text) |
| `points_info` query | `path` | `points` (in the file's order, an airfoil's counts line left out), `name` (the first line when it is not a point), `airfoil`, `layout` (`selig`, `lednicer` or null), `profile_points` (the airfoil's points in the Selig order), `not_airfoil` (why it is none), `x` and `y` ([min, max] of the file's numbers), `closed` (first and last point coincide), `decimals` (the most a number is written with), `warnings` |

#### Import and export > DXF exports > Construction geometry in a sketch's DXF

The Export dialog's **Include construction geometry** (off unless chosen,
remembered as `export/dxfConstruction`), the CLI's `export-sketch
--construction` and MCP `model_export`'s `construction` (with `sketch`)
set it; the sketch's context-menu Export DXF opens the Export dialog on
that sketch, with the same check.

#### Import and export > DXF exports > Points in a sketch's DXF

`entities` counts the points written. Insert DXF (`sketch.import_dxf`)
reads the POINT entities back as sketch points, so a sketch's points come
back in another sketch. The Export dialog's **Include points** (on unless
unchecked, remembered as `export/dxfPoints`), the CLI's `export-sketch
--no-points` and MCP `model_export`'s `points` (with `sketch`) set it.

#### Import and export > .f3d import with the timeline > Dump IR features and their MitCad definitions

| IR `objectType` | MitCad | Fields |
|---|---|---|
| `FilletFeature` | `fillet` | each `edgeSets[]` item a set: `ConstantRadiusFilletEdgeSet` → `constant` (`radius`), `ChordLengthFilletEdgeSet` → `chord_length`, `VariableRadiusFilletEdgeSet` → `variable` (`startRadius`, `endRadius`; `midRadii` with `midPositions` → `mid`), an asymmetric set (`offsetOne`, `offsetTwo`, `isFlipped`) → `asymmetric` (`distance1`, `distance2`, `flip`; `offsetOne` on the face on the left of the file edge's direction, the other face with `isFlipped`, the other way round a guess the history may pick); `continuity` Curvature (or legacy `isG2`) → `curvature` with `tangencyWeight` → `tangency_weight`, except on an asymmetric set, which the file rounds with the conic whatever its flag says (that reading only after the conic ones, as a guess); `isTangentChain` → `tangent_chain`; `isRollingBallCorner` → `rolling_ball_corners`; entities that are faces → `faces`, a feature → its faces. a variable set takes `"law": "natural"` and, as one edge without a tangent chain, the `start_vertex` at the file edge's start point; a set with mid radii is matched within the plain tolerance. G2 and asymmetric sets and setback corners follow MitCad's own conventions, so they are matched against the history within 0.5 %; what the kernel cannot build falls back |
| `ChamferFeature` | `chamfer` | `EqualDistanceChamferEdgeSet` → `equal_distance`; `TwoDistancesChamferEdgeSet` → `two_distances` with `reference_face` = the face left of each edge (sets split by face), `isFlipped` → `flip`; `DistanceAndAngleChamferEdgeSet` → `distance_angle` with `reference_face` = the face right of the edge, `isFlipped` → `flip`; `cornerType` `ChamferCornerType`, `MiterCornerType`, `BlendCornerType` → `corner` `chamfer`, `miter`, `blend` (miter and blend matched within 0.5 %) |
| `ShellFeature` | `shell` | `inputEntities` faces → `faces`, a body → none; `insideThickness`, `outsideThickness`, `isTangentChain`, `shellType` RoundedOffset → `rounded` |
| `DraftFeature` | `draft` | `inputFaces` → `faces` (one feature per body), `plane` (a planar face or a plane) → `plane`, `draftDefinition.angle` → `angle`, `isTangentChain` → `tangent_chain`; `flip` for a face (the `.f3d` file pulls out of the material) or `_ipt_flip` (the `.ipt` decoder's, from the pull direction it read), the other way a guess after it; a second angle and a parting-line draft about one face as guesses; a zero angle, several neutral faces or parting faces → fallback |
| `OffsetFacesFeature` (Press Pull) | `offset_face` | `faces` (one feature per body), `distance` |
| `DeleteFaceFeature` | `delete_face` | `deletedFaces` by their names (one feature per body); the faces are found among the replay's by a point on them |
| `ReplaceFaceFeature` | `replace_face` | `targetFaces`: a construction plane → `plane`, one face → `face` (a planar face of a body the replay lacks → a fixed plane), all faces of one body or a body → `body`. Dumps do not record the faces replaced (`sourceFaces` or `inputFaces` are read when a dump has them): the history gives them, the faces of the body the next state changed whose points are not on its faces in that state; listed in full with `tangent_chain` false. Matched against the history within 0.5 %; without a history, or with a target the replay lacks (a curved face of a surface body), fallback |
| `SplitBodyFeature` | `split_body` | `splitBodies` → `bodies`, `splittingTool` → plane / face / body / sketch (a plane the file does not keep comes with the geometry it kept), further tools of the file's selection (`splittingTools`) → `more_tools`, `isSplittingToolExtended` → `extend`; IR body names after the step name the pieces |
| `RemoveFeature` | `remove_body` | `itemToRemove` (a body) → `bodies`; the body leaves the history's states from the replay's on |
| `SplitFaceFeature` | `split_face` | `facesToSplit` (a point on each piece) → `faces` (one feature per body), `splittingTool` (a sketch, a construction plane or a face) → `tool`; without the faces the history gives them, else fallback |
| `CombineFeature` | `combine` | `targetBody` → `target`, `toolBodies` → `tools`, `operation` (Join/Cut/IntersectFeatureOperation), `isKeepToolBodies` → `keep_tools` (tools consumed: the history's copies of them are left out from the combine's state on); `isNewComponent`: the combine goes into the component the import puts the item in |
| `MirrorFeature` | `mirror` | `patternEntityType` + `inputEntities` → `objects` (Faces → faces of one body, Features, Bodies; not Occurrences), `mirrorPlane` (origin `XY`/`XZ`/`YZ` → origin plane; other construction planes → a fixed plane from `geometry`; face fingerprint → face), `isCombine` → `combine` (the stream decoder's, then the other way as a guess; not given: separate copies, then joined), `patternComputeOption` → `compute` |
| `RectangularPatternFeature` | `rectangular_pattern` | `directionOne/TwoEntity` → axes (origin X/Y/Z, edge, fixed from `directionOne/Two` when the entity is null or a sketch line), `quantityOne/Two`, `distanceOne/Two`, `isSymmetricInDirectionOne/Two`, `patternDistanceType` (Extent/Spacing), `patternComputeOption`, `suppressedElementsIds` → `suppressed_elements` matched by `outputs.patternElements[].transform`; without directions (the oldest item version) the history checks guesses: direction one along an origin axis, two across it at 90°, 60° or 120°, both symmetric or not (`core/import/docs/f3d-history.md`). For this and the circular and path patterns, tapped holes among the features come with their threads, then (inferred) without them: a pattern whose copies the file keeps as plain bores |
| `CircularPatternFeature` | `circular_pattern` | `axis` (a sketch circle or arc: the axis through its centre, the line the stream decoder's `_f3d_axis` gives where the sketch faces the other way; an axis entity not found: that line), `quantity`, `totalAngle` → `angle`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds` |
| `PathPatternFeature` | `path_pattern` | `inputEntities` → `objects`, `path` (one sketch curve → `{"sketch", "curve"}`, lines and arcs of one sketch → `{"sketch", "curves"}`; edges are not translated), `quantity`, `distance`, `patternDistanceType`, `startPoint` → `start`, `isFlipDirection` → `flip`, `isOrientationAlongPath` → `along_path`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds`. The stream decoder gives the flip, orientation and symmetry, and instead of `startPoint` the patterned objects' centre → `start_point`; a pattern of features that made no body → `combine`. Where a flag is not given: the default, then the other way as a guess the history checks ([core/import/docs/f3d-history.md](../../../import/docs/f3d-history.md#path-patterns-mitcad468)) |
| `MoveFeature` | `move` | bodies of `inputEntities`; `transform` (rigid, cm) → `free` matrix, or `moveFeatureDefinition` (`TranslateXYZ`, `TranslateAlongEntity`, `Rotate`, `PointToPoint`, `PointToPosition`) to keep it editable; moves of faces are unsupported |
| `CopyPasteBody` | `move` with `copy: true` | `sourceBody` (decoded from the file's item inputs), an identity `free` move; a cut and paste into another component is not translated, and one whose body the file lost keeps the cached result |
| Align (not in the API) | `move` (`free`) or `align` | |
| `ScaleFeature` | `scale` | `inputEntities` (bodies), `point` (origin point → origin, vertex, else fixed), `isUniform`, `scaleFactor`, `xScale`, `yScale`, `zScale`; `_about_centre` of the `.sldprt` decoder → a `construction_point` `body_center` of its body before the scale, which is about that point |
| `SurfaceCutFeature`, `SurfaceTrimFeature`, `SurfaceExtendFeature` of the `.sldprt` decoder | `split_body` with `keep`; a `trim_surface` per trimmed surface; `extend_surface` | [core/sldprt](../../../sldprt/README.md#what-the-history-reads-since-mitcad6547) |
| `Box/Cylinder/Sphere/TorusFeature` | `box`, `cylinder`, `sphere`, `torus` | sizes from `parameters.model` by `createdBy` (`DistanceX` the width and `DistanceY` the length of a box); the placement (not in the API) from the stream decoder: `plane` (the plane or face), `frame` and `placement` (4x4 matrices in cm: the point `p` of the primitive's own frame is at `frame * placement * p`; the box's width along its x, its length along y, its height along z; the cylinder's, sphere's and torus' base or centre at the origin, the axis z), `operation`, `participantBodies`, a torus' `torusPosition`; the matrices are expressed in the frame MitCad gives the plane (a box whose edges run along it and whose base lies in it, an axis along its normal), a face the replay has not (the history state lacks it) by the replay's planar face in the same plane |
| `SweepFeature` | `sweep` | `profile` → `profiles` (as for extrude), `path` → `path`, `guideRail` → `guide_rail` with `rail_point` `plane`, `orientation` (Perpendicular/ParallelOrientationType), `twistAngle` → `twist_angle`, `taperAngle` → `taper_angle`, `profileScaling` (SweepProfileScale/Stretch/NoScalingOption) → `profile_scaling`, `distanceOne`/`distanceTwo` → `extent` `partial` unless both 1, `isDirectionFlipped` → `flip` (with a guide rail the other way first; then the other direction where a partial extent or a rail makes it differ), `operation`, `participantBodies`; `guideSurfaces` → `guide_surfaces` (each face found by its fingerprint, as other face inputs, with every piece of it the replay splits; a `guideRail` given with them is not used; perpendicular only; faces without geometry → fallback); a path or guide surface on another component's body → `body_links`, the sweep in its profile's component; a path edge the replay splits → its pieces in order; `extent` FullExtents and `isSolid` false → fallback. From the stream decoder, which gives a profile's sketch only and neither `orientation`, `profileScaling` nor `isDirectionFlipped`, the history picks among the sketch's regions, `distanceTwo` 0 as none or as given, both directions, perpendicular then parallel (scale, then stretch and none with a rail) |
| `LoftFeature` | `loft` | `loftSections[]` by `index`: `entity` a profile → `profile`, a face → `face`, a path of a body's edges (`PathEntity` items of `BRepEdge`s, or one edge; the section of tangent and smooth conditions) → `face`, the face of that body the edges go round (each of them borders it and it has no others), a sketch point, a construction point or a vertex → `point`; first and last `endCondition`: `LoftFreeEndCondition` → none, `LoftPointSharpEndCondition` → `point_sharp`, `LoftDirectionEndCondition` → `direction` (`angle`, `weight`, `"fit": "quarters"`), `LoftTangentEndCondition` → `tangent`, `LoftSmoothEndCondition` → `smooth`, `LoftPointTangentEndCondition` → `point_tangent` (`weight`); `centerLineOrRails` with `isCenterLine` → `centerline`, else `rails`; `isClosed` → `closed`, `isSolid` false → `surface`; `operation`, `participantBodies` (the IR has no ruled loft). A loft with end conditions or rails is kept when it matches the history within 0.5 % (see [loft](sweeps-surfaces.md#loft)). A profile without its area (the stream decoder gives its sketch only) is each of the sketch's regions in turn, the history picking, at most twelve choices of all sections |
| `PipeFeature` | `pipe` | `path`, `sectionType` (Circular/Square/TriangularPipeSectionType) → `section`, `sectionSize` → `size`, `isHollow` with `sectionThickness` → `thickness`, `distanceOne`/`distanceTwo` → `extent`, `operation`, `participantBodies`. Without `sectionType` and `isHollow` (the stream decoder): a solid circle first, then hollow with `sectionThickness`, square and triangular, the history picking |
| `CoilFeature` | `coil` | the sizes (`parameters.model` by `role`), `coilType` (`PitchAndRevolution`, `RevolutionAndHeight`, `PitchAndHeight`, `SpiralCoilType`) → `helix`, `sectionType` → `section`, `sectionPosition` → `section_position`, `isClockwise` (the default is true: a right-handed helix) → `clockwise` (inverted), `angle` → `angle`, `plane`, `frame` and `placement` as for the primitives (the coil must rise along the plane's normal and start on its x axis), `operation`, `participantBodies` |
| `RibFeature`, `WebFeature` | | not translated (fallback): no inputs are recorded besides thickness and depth |
| `RibFeature` of the `.ipt` and `.sldprt` decoders | `rib` | `ribCurves` (`PathEntity` items of sketch curves in order along the chain) → `curves`, `thickness`, `thicknessLocation` → `thickness_location`, `extent` (`to_next` or `depth`), `_ipt_flip` (the decoder's flip that grows the rib to the side the file's does) → `flip`, the other side as a guess after it, `extendEnds` → `extend_ends`, `participantBodies` → `participants`; `_ipt_rib_error` (what the decoder could not settle) → fallback |
| `BoundaryPatchFeature` of the `.ipt` decoder | `patch` | `profile` (profile references measured by area and centroid, as an extrusion's) → `profiles`, the sketch's regions picked as an extrusion's are; regions alike as guesses |
| `SpurGearFeature` of the `.ipt` decoder | `sketch`, `extrude`, `circular_pattern` | a generated spur gear's teeth: the sketch of the gap between two teeth on `startPlane` (origin or construction plane, by `frame`), its points dimensioned with `numberOfTeeth`, `tipDiameter` and `rootDiameter` so that the teeth follow the parameters, each flank one arc through three points (half a gap of 1/8, 1/4 and 3/8 of the pitch on the root circle, 5/9 of the way out and on the tip circle); its cut by `width` against the plane's normal, `participantBodies` → `participants`; the cut's pattern about `axis`, `numberOfTeeth` → `quantity`, over a full turn. The item is all three features; `_ipt_gear_error` → fallback |
| `ThreadFeature` | `thread` | `inputCylindricalFaces` (resolved through `point_on_face`) → `faces`; `threadInfo`: `threadType` ISO Metric profile and other metric `M` sizes → `iso_metric`, ANSI Unified → `unified`, BSP Pipe Threads → `whitworth` with `G <size>-<tpi>` → `G <size>`, NPT and ANSI Taper Pipe Threads → `npt`, ISO Taper → `iso_taper`, others fallback; `threadDesignation` → `designation`, `threadClass` → `class` when MitCad lists it for the face's side (else left out), `isRightHanded` → `right_handed`; `isModeled` true → `modeled` with `diameters` from `majorDiameter`, `minorDiameter` and `pitchDiameter` and the `angle` the next history state shows on each face (one `thread` per face; Whitworth and ISO 7-1 fall back); a taper pipe thread (`isTapered`, the stream decoder's `_f3d_taper`) takes `diameters` where it starts: the pitch diameter at its small end grown by the taper over its length, the height above and below it, tried first without sizing the faces; `isFullLength` false → `length` (`threadLength`), `offset` (`threadOffset`) and `location` (`threadLocation`, swapped where MitCad's cylinder axis runs against the face's `geometry.axis`). First with an `offset_face` of each face to the thread's major (external) or minor (internal) diameter, as the file sizes threaded faces, and one of each chamfer at the face's ends (a cone about its axis from an end circle, narrowing away from a shaft, widening away from a bore) by the radial step times the cosine of its angle to the axis, so that it moves along the radius with the face as in the file; a rounding at the face's ends (a torus about its axis centred in an end's plane, its tube meeting the face along the end circle, with one other neighbour) keeps its radius and moves with the face, as the file moves the fillet under a screw's head: a `delete_face` of it before the offset and a `fillet` of the edge between the face and that neighbour with its radius after; then with a tube between the two radii (`cylinder`s and `combine`s) cut from or joined to the body, then without |
| `HoleFeature` tapped (`holeTapType` Tapped) | `hole` + `thread` | the hole with its diameter (then `tappedHoleInfo.minorDiameter`), and a `thread` on `hole<i>.wall` with the size of `tappedHoleInfo` (as for `ThreadFeature`; for `thread.isModeled` modelled with its diameters and the angle the thread's state shows on each wall, measured on the hole made alone first, one `thread` per angle), and for `thread.isFullLength` false `length` and `offset` from the hole's start (`low_end`); a taper pipe thread (cosmetic too) with its `diameters` at the start and `low_end` (the hole's start); then the hole without the thread. The stream decoder takes a hole's thread from its sub-items, else the thread that names the hole; a modelled or taper pipe thread's operations end the hole's state |
| `HoleFeature` | `hole` | `position` (the stream decoder: every point of `_f3d_positions`) on the planar face named by `holePositionDefinition` or through the point, `holeType` Simple/Counterbore/Countersink with `counterboreDiameter`/`Depth` or `countersinkDiameter`/`Angle`, `holeDiameter`, `tipAngle` (180° → `flat`), `extentDefinition` `DistanceExtentDefinition` → `distance`, `ThroughAllExtentDefinition` or `AllExtentDefinition` → `through_all` (others fall back; with the stream decoder's `_f3d_through_all` through all first, checked by the history), `isDefaultDirection` false → `flip`; one hole whose `holePositionDefinition` (`PlaneAndOffsetsHolePositionDefinition`) gives two edges and their distances → `face_offsets` first, on a cylindrical face one face and a distance from it → `cylinder_offset` first, unless the hole they give does not lie where the item's state has its hole (points round the inside of its wall in the state's material) while the point's does: then after the point; a tapped hole's modelled thread is checked against the thread's own state (the hole's last); without a position, the holes the history shows (tried after the decoded definitions) |
| `Joint` | `joint` | in the component its occurrence paths start in (`_f3d.context_component`); `occurrenceOne` → `a`, `occurrenceTwo` → `b` (`_f3d.path` of occurrence objects → occurrence uids, occurrences of components of other documents included: they are occurrences of empty components; a level inside one leaves the joint out); each side's stored frame (`_f3d.frames`, else `geometryOrOrigin*`) on geometry of the side's component that gives it (a joint origin, construction geometry, a circular edge, a planar face or a face of revolution, with a `frame_override` for the rest; on a component of another document its `"origin"`), else a fixed plane; `jointMotion` → `kind` (`slide_axis` by the motion's slot), the values the motions have where the file places the occurrences (from the frames: a joint that cannot hold there is not added), `rotationLimits` → `rz`'s and `slideLimits` → the slide's `limits` where they hold those values (else left out), the values → `position` where the rest value is another; `_f3d.opposed` → `flip`, `angle` → `angle`, `offset` → `offset` (an offset the file stores rounded takes the placements' value), `offsetX`/`offsetY` move `b`'s origin. Kept only where every occurrence stays where it was or goes where the file places it after the item or at the end of its timeline (the occurrences' `_f3d.placements`, else its last captured position, else its stored transform); else an `as_built_joint` of the placements with a warning ([core/import/docs/f3d-components.md](../../../import/docs/f3d-components.md#joints)) |
| `AsBuiltJoint` | `as_built_joint` | `occurrenceOne`/`Two` → `a`/`b`, `relative` from the placements at its point of the timeline (`_f3d.placements` checked against them, a warning where they differ), `jointMotion` → `kind`, its motion frame `origin` the recorded frame (on geometry of `b`'s component, else of `a`'s, else fixed on `b`), its limits where the recorded placement is the file's and they hold 0 (a rest value other than 0 → `position` 0) |
| `RigidGroup` (an as-built joint of motion type 11) | `rigid_group` | `occurrences` → the occurrences of its component they are or are in (members below the top level and inside components of other documents move with them); with the component's own geometry among them, rigid `as_built_joint`s of each to it |
| `JointOrigin` | `joint_origin` | in the owning component: `geometry` → geometry that gives the frame before `angle` and `offsetZ` (`"origin"` for the component's origin point, a face or edge, else a fixed plane), `angle` → `angle`, `offsetZ` → `offset`; checked against the file's frame, else that frame fixed |
| `GroundOccurrence` | | `occurrence` → the occurrence is grounded; with `isGrounded` false (an unground item) it is freed again: an occurrence ends grounded where its last ground item grounds it |
| `Snapshot` (captured position) | `capture_position` | one per component whose occurrences it places: `positions[]` (`occurrence` paths from the item's component, `transform` there; for a captured position of joints' values, the occurrences whose `_f3d.placements` name it) → each occurrence at its placement in its parent; positions inside components of other documents and of grounded occurrences are left out (`partial`) |
| `GeometricRelationship` | `constraint_set` | in the component its rows' paths start in, a row per decoded constraint (`rows[]`): side two → `a`, side one → `b` (a point or an axis on a plane: it → `a`, the plane → `b`); each frame (`_f3d.frames`) on geometry of the component the path ends in that gives its plane, axis, circle or point (nearest the picked point first), else fixed geometry with the frame; on a component of another document fixed geometry there; two planes, a plane and a circle, a point or an axis on a plane, two axes → `align`, two circles → `insert`, a centring → `center` (`a`, `a2`, `b`, `b2`), an angle → `angle`; `flip` and the sign of `offset` (the parameter, negated where MitCad's normal is the other way) from the references where the file places the occurrences; a side inside a component of another document whose document is not linked goes on that component's occurrence in this design, its frame moved by where the file places the side's own occurrence inside it (the placement kept with its faces and edges, `_f3d.context`); rows that do not hold there, sides inside components of other documents without that placement and circles on components of other documents are left out with the reason ([core/import/docs/f3d-components.md](../../../import/docs/f3d-components.md#assembly-relationships)) |
| `TangentRelationship` | `constraint_set` | one `tangent` row between the planar, cylindrical or spherical faces the file's points lie on (`flip` where they touch inside); else left out with the reason |
| Items the stream decoder names by their class only (`ComponentInsert`, `Group`, `FlangeFeature`, ...) | | those without geometry are skipped with what they are, the others are not translated (fallback) with the reason ([core/import/docs/f3d-components.md](../../../import/docs/f3d-components.md#items-without-a-translation)) |

#### Import and export > FreeCAD import (.FCStd) > FreeCAD sketches

A `sketch` feature per `Sketcher::SketchObject`, named after its label,
in the component of its Body or part, with FreeCAD's visibility. Plane:
an origin plane it is attached to, a datum plane the history made
(`"F4"`), a planar face of a body it is attached to
(`{"face": "F1:import(5)", "body": "F1.b0"}`), else the parallel origin
plane, else a hidden fixed construction plane; `frame` keeps the stored
placement. The root point is a fixed point at the origin, the H and V
axes fixed construction lines when used.

#### Import and export > FreeCAD import (.FCStd) > FreeCAD history

| FreeCAD | MitCad | Readings tried |
|---|---|---|
| Pad, Pocket | `extrude` join / cut (the Body's first solid: `new_body`; participants the Body's bodies) on the profile sketch's material regions; Length → `distance`, ThroughAll → `through_all`, UpToFirst / UpToLast → `to_object` body (`through` for the last), UpToFace → `to_object` face or plane, UpToShape (1.0) → `to_object` of its one face or plane, of a whole object's body, or without shapes of the Body's body; `Offset` → `offset`; Midplane / SideType Symmetric → `symmetric` (`full_length`), TwoLengths / SideType Two sides → `two_sides` (1.1's `Type2`); TaperAngle(2) → `taper`; a custom direction (`UseCustomVector`, `ReferenceAxis`: FreeCAD's `Direction`) along the normal; off the normal → `extrude` with that `direction` (the lengths along it: FreeCAD's over the cosine with `AlongSketchNormal`; one length, two or symmetric; TaperAngle(2) → `taper`, grown in the profile's plane) | the regions inside an even number of wires (1.1), else the outer ones with their holes (1.0); the pocket against the normal (`Reversed` turns it), else the other way; the taper's and the offset's signs |
| Revolution, Groove | `revolve` join / cut; the axis: a sketch's H or V axis (its axis line), `Axis<n>` (its n-th construction line), `Edge<n>` (that line), an origin axis, a datum line, a straight edge; 360° → `full`, Midplane → `symmetric` (half each way), TwoAngles → `two_sides`, UpToFace, UpToShape (one face, a plane, a body) and UpToFirst → `to_object`, UpToLast → `to_object` of the Body's body `through` it (FreeCAD has computed none), a groove's ThroughAll → `full` | the angle's sign; up to an object also about FreeCAD's axis (`Base`, `Axis`) either way; a groove of another type also by its angle (FreeCAD 1.0's grooves read only Angle, Midplane and Reversed) |
| Fillet | `fillet`, constant radius, on the edges and faces (an edge FreeCAD merged: MitCad's pieces along it, by the two faces each lies between where every edge between them is a piece); `UseAllEdges` → a set of `all_edges` (every edge of the body when the fillet is computed, so edges a sketch edit adds are rounded too) | |
| Chamfer | `chamfer` `equal_distance`, `two_distances` (Size, Size2), `distance_angle` (Size, Angle); edges as for Fillet (`UseAllEdges` → `all_edges`) | `flip` both ways |
| Hole | `hole` at the profile sketch's circles' and arcs' centres (`sketch_points`), Diameter, depth (DrillForDepth taken off) or through all, flat or angled point, counterbore, countersink, counterdrill, Tapered → `taper` (90° less TaperedAngle; FreeCAD's drill point is as high as the straight hole's: the tip angle from the wall's end that gives it); a cosmetic ISO metric, Unified (UNC, UNF, UNEF: `1/4-20 UNC`), Whitworth (BSW, BSF: `1/4-20 BSW`; BSP: `G 1/4`), NPT (`1/4-18 NPT`) or tyre valve (ISOTyre, `5V1`) thread over the hole's depth → a cosmetic `thread` on the walls (the size from the version's list for the thread type, `ThreadSize[ISOMetricProfile]` in `data/enums.json`; the hole keeps FreeCAD's diameter), other threads left out (`partial`); a modelled ISO metric or Unified thread → first as a groove cut along a helix: per hole a fixed `construction_plane` through the axis, a `sketch` of the groove's section (60° flanks, the root P/8 wide at the major diameter plus the class's clearance; 1.1's quadrilateral, the older hexagon) and a `helix` cutting it from a pitch above the top as deep as FreeCAD's thread runs (through all: two pitches past the body), then the `hole`; then a modelled `thread` (MitCad's basic profile cut from FreeCAD's bore); both stay 1.3e-6 to 2e-6 (the groove) off FreeCAD's thread, so these fall back; NPT ones and those FreeCAD did not model fall back at once, Whitworth ones (MitCad's 55° profile with flat crests and roots) and tyre valve ones (FreeCAD rounds their crests) after the thread is tried | `flip` both ways |
| Mirrored, LinearPattern, PolarPattern | `mirror`, `rectangular_pattern` (1.1's second direction too), `circular_pattern` of the originals' MitCad features (`identical`), or of the body (TransformMode whole shape: `combine`, the copies joined to it; of a Body of several solids also `combine_any`, each copy joined to every body it touches); planes and axes as above (a sketch's V axis as a mirror plane: the plane through it along the normal); extent or spacing | the distance's or angle's sign |
| MultiTransform | of the originals' features: one transformation as that feature; two LinearPatterns → one `rectangular_pattern` of two directions; two Mirrored → both `mirror`s, a `construction_axis` where their planes meet (`two_planes`) and a `circular_pattern` of 2 about it (the half turn); otherwise (any sequence of Mirrored, LinearPattern and PolarPattern) each transformation a `mirror` or pattern of the one before (patterns of patterns). A Scaled transformation: first (or alone) → a `scale_pattern` of the originals (Occurrences, Factor), the transformations after it patterns of it; after others → the `scale` (Factor) of the pattern or mirror before it, with `scale_groups` (Occurrences) unless it has as many elements: FreeCAD scales the copies before it in that many runs, each about its own centre; more runs than that one's elements → the same scale counted over all the copies before it (`scale_copies`) on that one and on the patterns before it (after two LinearPatterns also one `rectangular_pattern` of two directions with `scale`); several Scaled transformations → their scales on the patterns before each (`scales` where one scales already), the factors multiplying. FreeCAD 1.0 and 1.1 leave out every copy but the original whose factor is 1 once a Scaled transformation follows others (0.21 keeps them; measured): those readings, first for 1.0 and 1.1, give each pattern the `skipped_copies` of its own such copies (the patterns after it still copy them). Of the whole body (TransformMode whole shape, 1.0 and 1.1) → the first transformation a `mirror` or pattern of the body, each next one of the one before (a pattern of patterns of the body: the body as it was at every product of the elements, FreeCAD's product of the transformations), all with `combine`; Scaled ones there as above (`scale_pattern` of the body first; scales, runs and `skipped_copies` of the body's copies), with `scale_center` the Body's origin (FreeCAD's centre in body mode, carried with each copy). Its transformations are no features of their own | the signs of the directions |
| Scaled (alone, not in a MultiTransform) | `scale_pattern` of the originals' features (Occurrences, Factor) | |
| Boolean | `combine` join / cut / intersect of the Body's body with the other Bodies' bodies | |
| Draft | `draft` of the faces about the neutral plane (a pull direction taken as its normal) | `flip`, the angle's sign |
| Thickness | `shell` (Skin; Pipe and RectoVerso as Skin, which FreeCAD's solids give) | inside or outside, rounded |
| AdditiveLoft, SubtractiveLoft | `loft` of the profile and section sketches' regions or planar faces of bodies (`face` sections), Ruled, Closed | |
| AdditivePipe, SubtractivePipe | `sweep` along the spine sketch's edges, Standard → `perpendicular`, Fixed → `parallel`, Frenet → `frame` `frenet`, Auxiliary → `frame` `auxiliary` along the auxiliary spine sketch's edges (`curvilinear` from AuxilleryCurvelinear, 1.1: AuxiliaryCurvilinear; the spine AuxillerySpine, 1.1: AuxiliarySpine), Binormal → `frame` `constant_binormal`, FreeCAD's `Binormal` turned by the pipe's Placement; with sections (Transformation Multisection) → `loft` of the profile and the sections with the spine as its `centerline` and the mode's `frame`, the Fixed mode a `loft` with `orientation` `parallel`; a profile that is a planar face of a body → the sweep's `profile_face`, a section that is one → a `face` section | Frenet also as Standard |
| AdditiveHelix, SubtractiveHelix | `helix` of the profile's regions about the reference axis: the pitch and the turns as the Mode gives them (Height / Pitch, Height / Turns), LeftHanded → `left_handed`, Reversed → `flip`; a cone's angle → `growth` `Pitch * tan(Angle)`, height-turns-growth's Growth → `growth`, both with `"construction": "freecad"` (`"freecad_0_21"` in files FreeCAD 0.21 or older saved); a subtraction outside the profile (Outside) → `intersect` | the hand and the direction both ways |
| Additive / Subtractive Box, Cylinder, Sphere, Torus, Cone, Prism, Wedge, Ellipsoid | `box`, `cylinder`, `sphere`, `torus` on a fixed plane at the placement; a cone and parts of a turn (Cylinder's and Cone's Angle, Sphere's latitudes and Angle3, Torus's section sector and Angle3): a section in a fixed plane through the axis turned about it (a construction plane, a sketch and a `revolve`); a prism: its polygon `extrude`d from a sketch on a fixed plane; skewed (FirstAngle, SecondAngle; a cylinder too) → `sweep` along the skew, `parallel`; a wedge: a ruled `loft` from its rectangle at Ymin to the one at Ymax (or a point); an ellipsoid: a `sphere` of Radius2 at the origin (a part of one: its section in the XZ plane turned about the z axis, Angle1 to Angle2 and Angle3 round), `scale` non-uniform (Radius3 / Radius2, Radius1 / Radius2), `move` to the placement and `combine` with the Body's body | |
| Plane, Line, Point (datums) | `construction_plane` (`offset` from an origin plane or a planar face when attached flat with only a normal offset; attached flat to an origin plane and turned a quarter or not at all, `offset` from the origin plane parallel to it by the offset's coordinate along its normal; turned about a line in its support's plane through its origin (its x or y axis or between) by a bound angle, `angle` from the support about that line; else `fixed`), `construction_axis`, `construction_point` (`fixed` at the placement); coordinate systems are skipped | |
| Part Box, Cylinder, Sphere, Torus, Cone, Prism, Wedge, Ellipsoid | the primitives as above, new bodies | |
| Part Extrusion of a sketch | `extrude` new body: LengthFwd (else, when LengthRev is zero too, the direction's length), LengthRev → `two_sides` (alone: one side against the direction), Symmetric, Reversed, TaperAngle(Rev); along the normal or a custom direction along it; a custom direction or an edge's (DirMode Custom, Edge: `Dir`) off the normal → `extrude` with that `direction` (the lengths along it, the tapers too); into faces (Solid off) → a surface `extrude` (`surface`, `curves`: the sketch's curves that are not construction), off the normal along the `direction`, tapered a surface `extrude` of the regions | the direction, the taper's sign |
| Part Extrusion of another object's faces | per face of the base's bodies (all of them; where another object uses the base too, the copy of its first body and its others) an `extrude` new body with `profile_face`, the lengths and TaperAngle(Rev) as above, along the face's normal, or off it along `Dir` with `direction` (a curved face only so, untapered; Solid on or off: a solid either way), then a base feature without bodies that removes the faces' bodies | the direction, the taper's sign |
| Part Extrusion of an object's edges | an object without faces that only Part extrusions use (a Part Circle, RegularPolygon, Polygon or Line, a Draft wire; any type the import has no translation of) is `included`; each extrusion makes a `construction_plane` (`fixed`: the object's placement where its edges lie in it, else the plane through its straight edge and `Dir`) and a `sketch` of the edges as fixed geometry on it, extruded as a sketch is (Solid on: its material regions, any number of loops; off: a surface extrusion of its curves); edges in no one plane (Solid off) → per plane they lie in a fixed plane, a sketch and a surface `extrude` of its curves along `Dir` (`direction`); a helix (a Part Helix from its Pitch, Height, Radius, LocalCoord, or one helix edge; Solid off) → a fixed plane, a sketch of a line from the helix's start along `Dir` and a surface `sweep` of it along a fixed `helix` path, `parallel`; a conical Part Helix, a helix among other edges, a spline in no plane (Solid off) → the walls of the planar edges as above and per curve in no plane such a sweep along its own fixed `helix` or `fixed_curves` path (the stored curve; a conical Part Helix its stored curves); `partial` (the object's own sizes are not carried over); what FreeCAD fails itself (a curved face, a helix or non-planar edges along the base's normal, tapered, or with Solid on) falls back with that reason | as for a sketch |
| Part Face of sketches | `patch` of each sketch's regions inside an even number of wires (FaceMakerClass Bullseye, Cheese, Extrusion; Simple where no wire lies in another; of nested wires a face filling each wire: a region without holes patched, one with holes patched, its outer opening patched (`boundary`) and the region's patch removed) | |
| Part Revolution of a sketch | `revolve` new body about a fixed axis (Base, Axis); 360° → `full`, Symmetric | the angle's sign |
| Part Sweep of sketches along a sketch | new body: one section → `sweep` along the spine's edges, several → `loft` with the spine as its `centerline`; Frenet → `frame` `frenet`; Solid off → `surface` | Frenet also at right angles to the spine |
| Part Sweep along or of other objects | a cylindrical Part Helix spine → a fixed `helix` path (Pitch, Height, Radius, LocalCoord, the placement); edges of an object with a body → the body's `edges`; edges of an object without one → one straight edge a fixed line, else a `construction_plane` (`fixed`) and a `sketch` of the edges as fixed geometry, the path its curves; a section of an object's closed planar edges → such a sketch's region, of one vertex → a fixed `point` section; the objects of edges or a vertex only Part extrusions and sweeps use are `included`; `partial` | as for sketches |
| Part Sweep, the remaining inputs | a conical Part Helix spine (Angle) → its stored curves as a `fixed_curves` path; edges in no plane of an object without a body → a `fixed_curves` path; one section of an open planar wire → a surface `sweep` of its fixed sketch's `curves`, of a wire in no plane → a surface `sweep` of `fixed_curves` (neither has caps); spines and sections of PartDesign features' results → their Body's body's `edges` and faces (the Body replayed for them); the spine and sections make no copy of a body and use none up; several sections of open wires or wires in no plane, and a section of several wires, fall back with that reason | as for sketches |
| Pad, Pocket, Revolution, Groove of several faces (`AllowMultiFace`) | one `extrude` or `revolve` per face (`profile_face`), the first with the feature's operation, the others joined to it (named " (face 2)", …), as many as there are | as for one face |
| Part Cut, Fuse, MultiFuse, Common, MultiCommon | `combine` (the first operand the target) | |
| Part Fillet, Chamfer | `fillet` / `chamfer` of the edge list: a fillet's edges of one radius a `constant` set, each edge of two radii a `variable` set of its own from the first radius at the vertex where FreeCAD's edge starts (`start_vertex`) to the second; unequal chamfer sizes `two_distances` | `flip` both ways; a fillet edge without a start vertex here (closed) its radii either way |
| Part Mirroring | `mirror` of the source's body (plane Base, Normal or 1.0's MirrorPlane), then a base feature without bodies that removes the source's body | |
| others (binders, Draft objects, plain shapes, …) | a base feature of the stored shape (scripted objects and plain shapes: `fallback_group` `no_counterpart`) | |

#### Import and export > .solidcraft import > Offset outlines in SolidCraft sketches

A sketch's offsets come in as `offsets` records of the sketch
definition, their distance the file's parameter. An offset outline whose
corner roles the file lists (`topology`, none retired) is read as an
offset like any other, so a closed outline of lines and arcs offset
around a shape is an `offsets` record whose `results` are the roles'
curves; an outline that lost a corner arc at its distance stays left out
with the reason. A feature's profile selected by an offset's outline
(`offset_boundaries`) is the sketch region that outline bounds (the
smallest region whose outer loop holds all its curves). A sketch that
the solver refuses with its offset records is made again with the
offsets left out and the rest of its relations kept, the reason in its
record. What maps to what: `core/import-solidcraft/docs/solidcraft.md`
(Sketch offsets). Code: `core/import-solidcraft/src/sketch_offsets.rs`,
`sketch.rs` (`profiles`, the retry in `sketch`).

#### Import and export > .sldprt and .sldasm import > .sldprt feature history

- **Report** (`report.history`): `read`, `configuration`, `features`
  (`name`, `kind`: `sketch`, `extrude`, `revolve`, `hole` or the type of
  another feature, such as `fillet` or `chamfer`; `translated`,
  `notes`), `counts` (per kind: `read`, `translated`), `replayable`,
  `replayed`, `reason`, and when it was replayed `replay` (`outcomes` of
  its items, `bodies` compared, `extra_bodies`, `warnings`, `text`). The
  text report has a line `feature history: <kind> <translated>/<read>, …;
  replayed …` and the features not translated with what is missing. The
  application's Import Report says the same in its summary: the history
  kept, or the bodies only and why, the features read by kind and at
  most ten of those not translated with their notes.

### Mesh tools for reverse engineering > Mesh sections into sketches

| Command | Fields | Result |
|---|---|---|
| `mesh_section` | `body` (a mesh body); `sketch` (into this sketch) or `plane` (a new sketch on it), one of the two; `tolerance` (mm, more than 0, at most 10; 0.05); `count` (1 to 200; 1, with `extent` `mesh` 10); `spacing` (mm, not 0 with `count` above 1; not with `extent` `mesh`); `extent` (`plane`, the default: From Plane; `mesh`: Whole Mesh, with `plane` only) | `sketches` (uids, the first first), `names`, `curves`, `lines`, `arcs`, `circles`, `missed` |

`mesh_section` (`core/model/src/document/mesh_sections.rs`) cuts a mesh
body by a sketch's plane and puts the section into the sketch as its own
lines, arcs and circles; with `count` it makes a series of parallel
sections, a sketch each:

- `sketch`: the first section goes into it (its plane, in its frame); or
  `plane` (as `sketch.create` names one: `xy`, a construction plane
  `"F4"`, `{"face": …, "body": …}`): a new sketch on it in the active
  component.

- Whole Mesh, `"extent": "mesh"` (the Mesh Section panel's default
  Extent): the plane gives only the direction (its normal) and
  need not cut the mesh. The mesh's extent along the normal is the lowest
  and highest distance of its triangles' corners from the plane; it is
  split into `count` equal steps and a section goes through the middle of
  each (at lowest + (k + 0.5) × height / `count`), so the ends lie half a
  step inside the mesh (a plane through an extreme would only touch a
  corner or a flat face). Every section, the first too, is a new sketch
  on XY of the active component in a frame of its own: the plane's frame
  moved along its normal. No sketch is made on the plane itself. A plane
  of the series that gives no curves counts as `missed`. Refused: a
  `sketch` (`… takes a plane, not a sketch`), a `spacing` (it follows
  from `count` and the height), a mesh flat across the plane's normal, a
  curved face's plane.

### Point clouds > Survey point clouds

| Command | Fields | Result |
|---|---|---|
| `extract_contours` | `name` (the cloud), `interval` (mm, more than zero), `cell` (mm, more than zero), `base` (mm, 0), `tolerance` (mm; a quarter of the cell), `boundary` (a polygon of `[x, y]` in the design's XY plane, mm) or `profiles` (`[{"sketch", "region"}]`, [sketch profiles](#boundaries-of-sketch-profiles)); the whole cloud without either | `sketches` (`sketch`, `elevation_mm`), `lines`, `segments`, `low_mm`, `high_mm`, `points` (read in the grid), `cells`, `filled`. One undo step `Extract Contours` for all |

## CAM: Trace

- Inputs: sketch `curves`, model `edges`, a `face`'s or `region`'s
  outlines, a whole `sketch` (its curves that are not construction, open
  ones too, and its texts), a whole sketch text (the region `r{t<n>}`) and a
  typed `text`, as a V-Carve's. Every line must be level in the work; each
  is cut from its own height.

## Printable Circle: sketch.printable_circle

- Fields: `sketch`; `center`, a point input (an existing point `"p3"` is
  the centre; `[x, y]` makes one, its coordinates may be expressions);
  `diameter` (a value: a number in mm, a parameter's name or an
  expression); `cap_angle` (a value: a number in radians, a text with a
  unit such as `"120 deg"`, a parameter's name or an expression; 90
  degrees when left out); `construction` (bool, default false: the
  outline is construction geometry; the axis is construction either way);
  `rotation` (a value: a number in radians, a text with a
  unit such as `"-90 deg"`, a parameter's name or an expression; left out,
  the tip points along the sketch's +Y): the tip's direction,
  counter-clockwise from the sketch's +Y, so `"90 deg"` points it along
  -X, `"-90 deg"` along +X and `"180 deg"` along -Y. All three points turn
  about the same centre; the cap angle and the diameter stay independent
  of it.

## A sketch's region as a profile's section

A profile's section can be a closed region of a sketch of the design
instead of a library's component (an angle of unequal legs drawn in a
sketch, say): `part` is `{"section": {"sketch",
"region"}}`, the region as a profile reference names it (`sketch`, the
region's key `r{…}`). No library is needed. Profile's Custom Sketch
Profile sends it (`app/COMMANDS.md`, "Profile: Custom Sketch Profile").

### Visibility and display > Selectable bodies, sketches and occurrences

| Command | Fields | Result |
|---|---|---|
| `set_selectable` | `body` (`F2.b0`) or `sketch` (`F4`, a 2D or 3D sketch), at most one; `occurrence` (the occurrence that places it, a path from the root, `O1/O4`; empty or left out for the root's; with neither `body` nor `sketch`: the occurrence itself); `selectable` | undo step `Make Body1 Unselectable` / `Make Body1 Selectable` (`Make Part:1 Unselectable` for an occurrence, by its name). Refused: both `body` and `sketch`, neither with an empty `occurrence`, a body that is not there at the marker, a feature that is no sketch, an occurrence path that is not placed |

## Acknowledged warnings

- A sketch's own warnings (those of the `sketch` query,
  [A sketch's own warnings in the sketch query](sketch-geometry.md#a-sketchs-own-warnings))
  are acknowledged together with the sketch's uid; a sketch edit after
  which they read otherwise lapses the acknowledgement. The `sketch`
  query's own list of warnings is never marked acknowledged.

### Image references > Trace Image

| Command | Fields | Result |
|---|---|---|
| `trace_image_reference` | `name` (the image reference), `sketch`; `mode` (`whole`, the default, `region`, `magnetic` or `corridor`) with its inputs; the settings below | the sketch edit's fields (`entities`, `constraints`, `status`, …), `curves` (the curves made, `c<n>`, path by path), `relations` (horizontal, vertical and tangent relations added), `lines`, `arcs`, `circles`, `splines`, `loops` (closed outlines), `deviation` (mm: the largest distance of a traced point from its curves), `tolerance`, `least_size`, `pixel_size` (mm, the image's pixel in the sketch), `detected` (what `auto` chose, or null), `level` (the ink's level used, 0 to 1), `left_out` (outlines and lines smaller than the least size), `warnings`, `notes` |

## Simulation: supports, point masses and liquids

- **`area`** of a `force` or a `pressure`: `sketch` (its uid), `regions`
  (its profiles' region keys) and `occurrence` when the sketch's component
  is placed more than once. The load acts inside the profiles only,
  integrated over the part of each surface triangle inside them, so the
  force keeps its size and its moment on any mesh. `faces` may be left out:
  the faces the area lies on, within `contact_tolerance`, are found. The
  mesh is finer on the area unless the study gives those faces a local size.
  The area follows its sketch, and a changed sketch makes the results out of
  date. An area that lies on none of the faces is refused. In place of
  `sketch` and `regions` an area may have an `outline`, which a load keeps
  when its sketch goes with its component's features ([below](#simulation-studies-in-copies-and-moves)):
  `origin`, `x_axis` and `y_axis` of its plane and `loops`, the closed
  boundaries (holes among them), each its curves in order as a sketch
  profile's segments (`{"type": "circle", "center": [40, 30], "radius": 8}`),
  in the coordinates of the component `occurrence` places, or the design's.
  It follows that occurrence and no sketch.

### 2D drafting > Measure, inquiry and the clipboard

The command line's response carries, besides "The command line"'s
fields, `report` when a measure or List reports: `kind` (`distance`,
`radius`, `angle`, `area`, `list`), `rows` (each `key`, `name`, `shown`
in the drawing's formats, `value`: a number in the space's unit, an angle
in radians, an area in square units, or a point or a text, and `main` for
the main one) and for List `groups` (`title`, `handle`, `rows`); and
`clipboard`, the clip, when CopyClip or CopyBase ends. The clipboard is
the design's command line's: a copy in one drawing pastes in another of
the same design; another design's command line is given a clip with
`drafting_command_line`'s `clipboard`. A clip's `source` is `drafting`,
or `sketch` for a sketch's curves made into entities, which paste alike
("Sketch interop").

#### 2D drafting > Sketch interop > `drafting_from_sketch`

- `sketch`: a 2D sketch; a 3D sketch is refused in words.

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

### The Symbol Library > `symbol_picture` query

- `pixels`: how large it is painted (the fineness of its curves; 200 when
  left out). `sketch`: also `outline`, the lines a sketch takes of it in
  millimeters, and `left_out`.

### The Symbol Library > `symbol_selection` query

- `sketch` and `items`, or `drawing`, `sheet` and `handles`; `base`: the
  base point (when left out the selection's middle, or its block's own);
  `pixels` as above.

### The Symbol Library > `symbol_origin` query

- `sketch` and `instances`, or `drawing`, `sheet` and `handles`.
