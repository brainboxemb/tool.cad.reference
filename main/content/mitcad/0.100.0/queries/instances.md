{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "instances",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/instances.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/instances.json)

Components and occurrences \> Component commands and queries

## Upstream example (not replay-verified)

```json
{
  "properties": true,
  "query": "instances"
}
```

## Native reference text

Components and occurrences > Component commands and queries

| Query | Fields | Result |
|---|---|---|
| `instances` | `properties` (default false), `hidden` (default false: hidden placements are left out), `shown` (default false: only the placements the view shows, visible and, while something is isolated, in the isolation; not with `hidden`) | the bodies as placed: `path` (occurrence uids), `occurrence` (path name, empty for the root's), `component`, `component_name`, `body`, `name`, `visible`, `transform` (4x4); a piece of a machined occurrence also `machined_from` ([Assembly cuts](#assembly-cuts)); with `properties` the placed body's `volume`, `area`, `center`, `bbox` (`min`, `max`) |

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

## Preview

`preview` takes an `add_feature` or `edit_feature` command and evaluates
it on a copy of the document without committing it. An `add_feature`'s
`component` evaluates it in that component, as
`add_feature` would add it there; the active one when left out. The
result:

- `instances` (when there are any): the occurrence/body pairs the command
  makes, each `body`, `occurrence` (uids from the root, `O1/O4`; empty in
  the root), `transform` (4x4, in the design) and `visible` (false in a
  hidden occurrence or for a hidden body); a new body has one in each
  occurrence of its component, at that occurrence's placement.
  `removed_instances`: the pairs the command takes away (`body`,
  `occurrence`). Every other body keeps its pairs: a display shows it
  where and when the `instances` query shows it, with
  `preview_body_shape` for a changed one. A body neither shown nor in a
  visible new pair (a hidden body, one in a hidden occurrence, one an
  isolation leaves out) stays hidden, also when the command changes it,
  and no body is drawn without a pair's placement (the app:
  `app/framework/PreviewBodies.hpp`).

### Sketch commands > Sketch blocks

- **The block** (the design file's `sketch_blocks`): its `name` (unique),
  and its `content`, a copied fragment ([Copy and paste of sketch
  geometry](#copy-and-paste-of-sketch-geometry)) in the block's own
  frame: the base point at the origin, the base direction along +x; its
  points and curves, the constraints and dimensions between them (a
  dimension keeps its value and, where it uses other parameters, its
  expression). Its `instances` are instances of other blocks inside it
  (nested blocks), in the content's ids; a block holding itself, directly
  or through others, is refused. Projected and intersected geometry,
  texts and [airfoils](#airfoils-in-a-sketch) cannot go into a block
  (refused in words); the sketch's origin and axes are not taken.

- **Copy and paste:** a copy of a whole instance (`sketch_fragment`)
  keeps it as an instance (the fragment's `instances`) and brings the
  blocks it uses (`blocks`, with those they hold). A paste into the same
  design makes instances of the same block; into another design, a block
  of the same name (or a numbered name of it, `Slot (2)`) and content is
  that block, another of the name takes the copy renamed `Slot (2)`, and a
  missing block is added, in the paste's undo step. A component copied from
  another design (`insert_component` with `"link": false`) brings the
  blocks its sketches use the same way.

## Sketch queries

| Query | Fields | Result |
|---|---|---|
| `sketch` | `uid` | the sketch's definition with its last solve: `uid`, `name`, `plane`, `frame`, `solved`, `error`, `warnings`, `entities` with solved geometry, `constraints`, `dimensions`, `texts`, `patterns`, `offsets`, `regions`, `dof`, `fully_constrained`, `redundant`, `conflicts`, `order`, `steps` and more; see [The sketch query](#the-sketch-query) |
| `sketch_surface` | `sketch`; any of `points` (sketch points `[[u, v], …]`), `rays` (`[{"origin": […], "direction": […]}, …]`), `near` (model points `[[x, y, z], …]`), `around` (a sketch point `[u, v]`, default the origin: rays and model points are taken on the turn of the face nearest to it, so that a pointer going on past the far side keeps going on in the sketch), `curves` (true), `segment` (mm, default 0.5), `only` (`["c3", …]`) | a sketch's points on its face and back, for the view and the pointer; always `surface` (as the `sketch` query's; on a plane `{"kind": "plane", "frame": …}`, a sketch on a plane answering the same way on its plane); `points`: each `{"at": [x, y, z], "normal": […]}` (the face's outward normal there); `rays`: each `{"hit": true, "point": [u, v], "at": […], "normal": […], "distance": d}` for the nearest place ahead where the ray meets the unbounded cylinder or cone (a cone's other nappe left out), else `{"hit": false}`; `near`: each the sketch point of the face's point nearest to it, null on the axis (snaps to body vertices and edges); `curves`: each of the sketch's curves (those of `only` when given) `{"id": "c3", "polyline": [[x, y, z], …], "length": L}` on the face, in pieces at most `segment` long, with its length on the face; see [Sketches on round faces](#sketches-on-round-faces) and, for general cones and cylinders, [Surface Loft to a point from curves or edges; sketches on general cones and cylinders](sweeps-surfaces.md#sketches-on-general-cones-and-cylinders) |
| `sketch_fragment` | `sketch`, `items` (points, curves and texts: `p3`, `c4`, `t5`; constraints and dimensions listed are ignored, they come with their geometry) | a copy of the items for `sketch.paste`: `sketch`, `sketch_name`, `base`, `outline` and `points` (for a preview), `entities`, `texts`, `kept`, `left_out`, `held` ([x, y]: the directions the copy's ties to the origin and axes hold), `fragment` (`version`, `base`, `entities`, `texts`, `constraints`, `dimensions`, `references`, `left_out`); of a 3D sketch: `kind` `3d`, `references` (a count) and its fragment for `sketch3d.paste`; see [Copy and paste of sketch geometry](#copy-and-paste-of-sketch-geometry) |
| `sketch_blocks` | | `blocks`: `id`, `name`, `instances` (in sketches and blocks), `holds` (the blocks it holds), `entities`, `outline` (its curves as polylines in its frame, for a preview), `bounds` [x0, y0, x1, y1]; `open`: `sketch`, `instance`, `block` while a block is being edited; see [Sketch blocks](#sketch-blocks) |
| `sketch_curve_ends` | `curve`: a planar or a 3D sketch's curve `{"sketch", "curve"}`, a model edge `{"body", "edge"}`, an open edge of a surface body `{"body", "free_edges"}` or a curve feature's whole curve `{"feature"}`; for a curve feature also `at` ([x, y, z] on its curve) or `run` | `start`, `end`: where the curve starts and ends at the timeline marker, `[x, y, z]` in the coordinates of its sketch's (or body's, or feature's) component, as a Blend Curve takes its ends (for the panels' End 1 and End 2 markers); refused as the blend is for a closed curve, another reference or a curve gone from its sketch; with `at` on a curve in several runs apart the ends of the run there and its `run`, or `no_ends`; with `run` where that run's ends are now ([One run of a curve in several, as an end](sketch-3d.md#one-run-of-a-curve-in-several-as-an-end)); see [blend_curve](#blend_curve) |

## Where a sketch edit shows the components

A component can be placed by a feature after its sketch: a joint, a Move.
Edit Sketch rolls the timeline back to just after the sketch, so at the
marker the component is where the features before the joint leave it,
usually at the design's origin. `set_marker` with `hold_placements` true
keeps showing every occurrence where it was before the move:

- Everything that says where the design shows something reads the held
  placements: `components` (`transform`, `world`), `instances`, and the
  queries that place their answer in the design. An occurrence that a
  rolled-back feature makes (a component pattern's) is not there.

## Body geometry in a sketch's plane

`{"query": "plane_geometry", "sketch": "F3"}`
(`document/plane_geometry.rs`) lists the edges and vertices of the visible
bodies before the sketch that lie in its plane, in sketch coordinates:
what the sketch Dimension tool picks and the drawing tools snap to, each
projected (`sketch.project`, linked) only when a dimension or a point is
made from it. The answer is an array:

- Visibility is the model's (the body and every occurrence on its path
  shown, as the `instances` query's `visible`); the Sketch Palette's Above
  Sketch, cleared, only cuts what the view draws, so the edges in the
  plane stay in the answer.

### Physical Properties > How volumes and areas are computed

Every volume, area, centre of mass, mass and inertia a query gives comes
from one integration of the body's faces in the geometry facade (the
analysis library's `volume_properties` and `surface_properties`): the
`bodies` and `instances` queries' `volume`, `area` and `center`,
`properties` (Physical Properties: `volume`, `area`, `mass`,
`center_of_mass`, `inertia`), `measure`'s `volume` and `area`,
`section`'s `area`, `interference`'s `volume`, the BOM's and the reports'
masses and volumes, the print estimates ([Print
analysis](printing.md#print-analysis) and the Make tab's), the design
checks (`"volume"`, `"area"`) and the imports' reports. So the same body
gives the same value everywhere.

#### Feature definitions > Patterns > pattern_at_points

The preview adds `anchor`, `{"point": [x, y, z], "world": [x, y, z],
"mode", "policy"}` (the point in the feature's coordinates, `world` in
the context occurrence's; `mode` `automatic` or `selected`; `policy`
`component_origins`, `hole_placements`, `thread_faces`, `source_bounds`
or `selected_point`), and the patterns' `elements` (identity first).
`instances` (`[{body, occurrence, transform, visible}]`) lists the added
occurrence and body pairs with their 4×4 world transforms by rows;
`removed_instances` (`[{body, occurrence}]`) the pairs an edit's preview
removes; unchanged shared body ids stay in `bodies`.

### Wing Structure: ribs and spars > Bodies, components and materials

- **The reference wing** is left out of `properties` without `bodies`, of
  parts lists, exports and prints that name no bodies; such an answer has
  `left_out`, each with `body`, `name`, `reason`, `"reference": true` and
  `reference_of`, the structure's name when it is in this design. An export of
  the visible bodies, or of an occurrence, lists a wing that is among those
  alone. `save_as_single_body` and a pack's component files list it too, and a
  URDF package in `skipped`. In `bodies` and `instances` it has `reference`
  and `reference_of`. Packs, title blocks, purge volumes, the build volume,
  analyses and CAM setups that name no bodies, contact sets and a cable's
  obstacles leave it out as well. A component picked as a whole stands for
  its other bodies, and for the wing when it places nothing else. Named, it
  is measured and written; a body item puts it
  on a print plate, where it is printed and analysed. A design that links
  this one takes it as a reference too. A copy of it (pasted, Move/Copy with
  Copy, a Mirror or a pattern of bodies) is a reference when the same command
  copies a body of its structure too, and a body as any other alone.

## Components and occurrences

- **Shared definitions.** A component's bodies are built once, in its own
  coordinates; every occurrence shows them placed by its transform, and a
  component placed in another is placed again with every occurrence of
  that one. The `bodies` query lists the definitions, the `instances`
  query the bodies as placed in the design. For display, draw each
  instance's `body_shape` moved by its `transform`.

### Folders and order of occurrences > The order of sibling occurrences

A parent component's occurrences are kept in an order: the order the
browser and the queries (`components`, `instances`) list them in, kept
in the design file by the order of `occurrences` (a file opens in the
order it lists them). A new occurrence comes last.

## Assembly cuts

- **What shows them:** the `instances` query lists, for a machined
  occurrence, its pieces in place of the bodies they stand for, each with
  `machined_from` (that body's uid); its `name`, look and visibility are
  that body's. Everything that goes by the instances uses them: the view,
  drawings of the assembly, STEP, mesh and 3MF exports, mass properties,
  interference and contact sets. The `bodies` query and a component's
  bodies list the definition only; the Bill of Materials counts the
  occurrence as the part it machines (one row per part). `body_component`
  of a piece is the component it machines; joints and references to a face
  the cut made name it on its piece.

### Flexible subassemblies > Places inside a flexible occurrence

- Each placement inside a flexible occurrence is kept for that
  occurrence alone, in its component's coordinates; the occurrence's own
  placement (what the other occurrences show) stays. The instances
  (`instances` query, display, exports), path placements (`joint_frame`,
  joint origins, contact sets' bodies) and the `components` query's
  `transform` and `world` use them; the `components` query's tree entry
  of a flexible occurrence has `flexible` and `joint_values` (per joint
  uid, the motions' values for it).

## Remove Component: remove_component

- **From the feature on** the placement is not in the `components` query's
  tree and counts, `instances`, bills of materials and other counts,
  interference and mass, what a link to the design brings, and the
  destinations of Move to Component and `transfer_bodies`. Whether the
  occurrence is `visible` does not matter. The bodies left in a component
  whose every placement is ended are in no query, print plate or file of the
  whole design (`properties`, the print checks, `export` without `bodies`);
  one named in `bodies` is still measured or written, in the component's own
  coordinates (`Document::removed_bodies`). An automatic cut scope passes the
  placement over; one that names it fails as for a component not placed there yet.

### Annotations > `annotations`

The `annotations` query lists them as the [`measurements`
query](construction-measure.md#measurement-objects) does (the file form;
`values`, `value`, `points` … of a dimension, or `error`; a hidden one
unmeasured unless `measure_hidden`), and, where the annotation is not
broken:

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

### Import and export > STEP assemblies as components

A STEP file whose product structure places parts (two placed parts or
more in all) comes in through `import_file` as components unless
`"structure": "base"` (code: `core/model/src/exchange/assembly_import.rs`,
the reader `geometry/io` `read_step_structured`, the kernel's
`read_file_structure`):

- So repeated parts share their B-rep: the `bodies` query lists each
  part's bodies once, the `instances` query each placed copy, the design
  file holds each part's data once, and the view meshes it once.

### Import and export > Design files of other formats as components

An `.ipt` part, an `.iam` assembly, an `.f3d`/`.f3z` design or a FreeCAD
document is imported with its history by the application's import
process into a design of its own (`import_ipt`, `import_f3d`,
`import_fcstd`, ...). Brought into the open design instead of opening as
a new one (the app's **Where to Import**, `app/COMMANDS.md`), that design
becomes a component through existing commands, with no command of its
own:

- Several files at once: each after the first moved along X with
  `set_occurrence_transform` so that its placed bodies' boxes (the
  `instances` query's `bbox`) start 10 mm past those of the files placed
  earlier.

### Import and export > Export of the visible bodies

`export` with `"visible": true` and no `bodies` writes only the bodies the
design shows: a body with at least one placement whose body and every
occurrence on its path are shown (the `instances` query's `visible`,
which also leaves out a hidden Bodies folder's bodies); with `occurrence`,
a shown placement within it. In the design's coordinates each body is
written at its shown placements; in the components' coordinates
(`coordinates: component`) once. The hidden bodies are left out, so a
design that keeps hidden alternatives of a body in the same place (an
older version, a body before a cut) gives a file with the shown body
alone; without `visible` every body is written.

Visible means shown by the eyes and by Isolate: while something is
isolated (`set_isolation`, kept in the design), a placement counts only
when the isolation shows it too (the body isolated at that occurrence
path, or the path inside an isolated occurrence), as the view draws it;
a body isolated at one placement of its component is written at that
placement only. An isolation that leaves nothing shown is refused as
`there are no visible bodies to export`. Without `visible` the isolation
changes nothing: every body is written. The `instances` query with
`"shown": true` lists the same placements (`Document::shown_instances`),
which File › Export counts as Visible bodies and which its web page and
glTF types write.

In the application: File › Export's **Visible bodies (n)** for STEP, STL
and 3MF files without plates (`app/COMMANDS-3.md`, "Export: Visible bodies
for STL and 3MF"). Through MCP: `model_export` of an STL or a 3MF
without `bodies`, `plates`, `plate`, `occurrence`, `occurrences` and
`whole` sends `"visible": true` (with `dialect` and `on_bed` too); listed
`bodies` write hidden ones too, `"bodies": []` every body (`docs/mcp.md`).
`model_export` takes `display_state` too, for STEP, IGES, BRep, STL, OBJ,
3MF and USDZ: `{"name": "model_export", "arguments": {"path":
"review.stl", "format": "stl", "display_state": "Review"}}`.
The `export` command itself and `mitcad-cli export` keep writing every
body when none is listed. Code: `ExportPlacement::visible` and `Document::export_bodies`
in `core/model/src/exchange.rs`, the command's `visible` in
`core/model-api/src/exchange.rs`. Tests:
`core/model-tests/files-exchange/src/visible_export_3191_tests.rs` (the
mock kernel: STL and 3MF of three overlapping bodies with two hidden, a
hidden occurrence in both coordinates, nothing shown, the refusals),
`core/model-tests/files-exchange/src/visible_export_isolated_4280_tests.rs`
(a body isolated, an occurrence isolated, nothing isolated, an isolation
of hidden bodies only, the `instances` query's `shown`),
`cli.visible_export_reported` (`tools/cli/visible-export-reported-test.py`:
the reported design from the test files under `MITCAD_MITCAD_REPORTED`,
with the real kernel: the cut bevels the shown body, STL and 3MF of the
visible bodies hold that body alone, All bodies the hidden ones too) and
`cli.visible_step_export` (`tools/cli/visible-step-export-test.py`: STEP
AP214 and AP242 written and read back, with a hidden body, a hidden parent
and one placement of a component placed twice isolated).

### Import and export > IFC import

The command's result: `file`, `products`, `bodies` and `report`:
`format` (`ifc`), `file`, `schema` (`IFC2X3`, `IFC4`, `IFC4X3`),
`schema_name`, `view_definition`, `originating_system`, `project`,
`length_unit`, `angle_unit`, `units` (the document's units when set),
`products` (each: `id`, `global_id`, `kind`, `class`, `name`,
`outcome`, `component`, `bodies`, `occurrences`, `features`,
`parametric` and `stored` (item kinds), `volume`, `quantity`,
`quantity_difference`, `notes`), `outcomes` (products per outcome),
`maps` (each: `map`, `name`, `component`, `occurrences`, `bodies`,
`volume`, `notes`), `components`, `storey_planes`, `grid_axes`,
`appearances`, `features`, `bodies`, `quantities` (`compared`, `agree`,
`worst`, `differ`), `total_volume` (mm³, each map's bodies counted once
per occurrence), `warnings`, `low_memory`, `seconds`, `read_seconds`,
`instances`, `left_out_instances`, `text_report`.

### Visibility and display > View › Show of the whole design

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

### Visibility and display > The eyes of a component's folders

- A hidden folder leaves everything in it out of the view: `bodies` the
  component's bodies (the `instances` query and what reads it, as an
  occurrence's light bulb does; the command previews too), `sketches` its
  sketches (planar and 3D), `construction` its construction planes, axes,
  points and Intersection Curves, `origins` the component's origin and
  joint origins. The component's folder is one for all its occurrences.
  No item's own light bulb (`set_feature_visible`, `set_body_visible`)
  and no body's Show When condition changes, and they can still be
  changed while the folder is hidden: showing the folder again shows what
  they show.

### Visibility and display > Transparent bodies and occurrences

- The `bodies` query lists `"transparent": true` for a body set so, the
  `components` query's occurrences `"transparent": true` for an
  occurrence set so, and the `instances` query `"transparent": true` for
  a placed body that is transparent itself or lies in a transparent
  occurrence (left out otherwise). The design file keeps
  `"transparent": true` on the body and on the occurrence (left out when
  false). A copy of an occurrence (Paste) starts opaque, as it starts
  shown; Paste New copies the transparency of the occurrences inside it.
  The design comparison lists a change as `transparent` or `opaque`.

## Surrounding bodies

| Query | Fields | Result |
|---|---|---|
| `surrounding_bodies` | `body` (uid), `occurrence` (the path from the root by ids, `"O1/O4"`, that places it; none or `""` for a body of the root, and none for a component placed once), `within` (mm, default 1, 0 or more) | `within`; `anchor` {`body`, `occurrence`, `name`}; `bodies`: every other placed body whose shortest distance to it is at most `within`, the nearest first (then by body and occurrence), each `body`, `occurrence` (ids, `""` in the root), `name`, `visible` (as the `instances` query says: its own light bulb, its component's Bodies folder and every occurrence on its path), `distance` (mm, 0 for touching or overlapping bodies); `measured` (the pairs the kernel measured) |

### Display States > Display States in renders and exports

A Display State can be chosen where a picture or a drawing is made,
without applying it: the model works out the bodies the
state shows on copies of the display and the light bulbs
(`Document::display_state_instances`, `document/display_states.rs`), the
state put in as `apply_display_state` would put it: View › Show's kinds of
the design and of each occurrence, the folders' eyes, Isolate and the
light bulbs of the bodies and occurrences. The design's own display stays
as it is and no undo step is made. One function serves all of these:

| Where | How | |
|---|---|---|
| `instances` query | `"display_state": "Review"` | the placements the state shows, as `"shown": true` lists them once the state is applied; not with `hidden`. What `mitcad-cli render --display-state` renders (`docs/rendering.md`, "Final render") |
| render shot | the shot's `display_state` ([Render shots](#render-shots)) | the bodies a render through the shot shows (`mitcad-cli render --shot`); a state that is not there is refused when it is set |
| drawing view | a base view's `"subject": {"type": "display_state", "name": "Review"}` (`drawing-views.md`, "Base views") | the state's bodies in the drawing's component, worked out each time the view is drawn; its projected, section and detail views show them too |
| `export` | `"display_state": "Review"` (`import-export.md`, "Export of the visible bodies") | the visible bodies as the state shows them; stands for `visible`. MCP's `model_export` takes it too |

Tests: `core.model.api` (`display_state_uses_5538_tests.rs`: the
`instances` query and `export` by a state that hides the surface body
and an occurrence, exactly what applying it shows, the design's display
and undo depth unchanged, a state saved again, the refusals; a render
shot's state through a rename, the design file and a delete) and
`core.model.drawing` (`display_state_view_5538_tests.rs`: a base view of
the state projects its bodies alone, follows the state saved again and
renamed, the design file, a deleted state's warning and undo).

### The Symbol Library > `symbol_origin` query

- `sketch` and `instances`, or `drawing`, `sheet` and `handles`.
