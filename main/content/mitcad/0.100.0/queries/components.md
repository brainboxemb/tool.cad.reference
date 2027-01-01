{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "components",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/components.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/components.json)

Components and occurrences \> Component commands and queries

## Native reference text

Components and occurrences > Component commands and queries

| Query | Fields | Result |
|---|---|---|
| `components` | | `active`; `design_preset` (`hybrid`, `assembly`, `part` or null, [Presets of new and closed designs](core.md#presets-of-new-and-closed-designs)); `components` (the root first): `uid`, `name`, `created_by`, `link` (path), `library` (a library part's record, or null), `features`, `bodies`, `occurrences` (count), `policy` ([Design policy](core.md#design-policy)), and where they apply `color` (the chosen palette slot, left out for the automatic color, [A component's chosen color](#a-components-chosen-color)), `has_options` (true: options to change, [Options of inserted components in the components query](#options-of-inserted-components-in-the-components-query)), `per_occurrence` ({parameter: text}: a component with options whose source keeps values per occurrence), `variants` (a component with variants: `name`, the Browser entry's; `components`, the family in the design's order), `link_options` (`config`, `parameters`, `row`, `closed`, `error`: [Rows of a design without components](#rows-of-a-design-without-components)); `occurrences`: the tree from the root, each `uid`, `name`, `path`, `component`, `transform` (rows, in the parent, at the marker), `world` (4x4 into the design; inside a flexible occurrence where it is for that one), `grounded`, `visible`, `children`; where they apply `folder` ([Folders of a component's occurrences](#folders-of-a-components-occurrences)), `machined` ([Assembly cuts](#assembly-cuts)), `visible_when`, `dependencies` and `warnings` (a visibility that follows a condition, [Bindings](core.md#bindings-values-from-expressions)); a flexible occurrence also `flexible` and `joint_values` ([Flexible subassemblies](#flexible-subassemblies)) |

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

## Names by formulas

- The `components` query's rows and the `bodies` query's rows have
  `name_formula`, `{"formula", "problem"}`, while the name has one:
  `problem` says why the name is not the formula's value now (null when
  it is), which Rename shows.

- Saved as `name_formulas` (`components` and `bodies`, formulas by uid;
  `core/model/src/file/mod.rs`); a design that has none saves none. The
  names are saved as they are, so a design opens with them. A script
  export names by the formulas after the parameters.

## Discard History

| Query | Fields | Result |
|---|---|---|
| `discard_history` | as the command's | `component`, `name`, `features`, `sketches`, `construction`, `assembly_features`, `suppressed`, `after_marker`, `new_bodies`, `kept_bodies`, `components`, `occurrences`, `sheet_bodies`, `build_parts`, `kept_components` (counts), `lost` (what goes, in words), `left_alone` (in words, or null), `blocked` (why the command cannot run, in words, or null); changes nothing |

- **`flatten`:** the bodies of every visible occurrence inside the
  component (at its first placement in the design), placed as they are now
  (the evaluated placements; rigid moves by location, `Kernel::move_shape`),
  become bodies of the new base feature, each named `<occurrence> <body>`
  (`Bolt:3 Body1`). The occurrences placed in it go, and the components
  only they placed with their features (`occurrences`, `components`); its
  joints, rigid groups and patterns of components go
  (`assembly_features`). Linked, library and BUILD components, those with
  sheet metal bodies and those with a sketch that a member has its section
  from stay placed where they are, directly in the
  component (re-parented from deeper down, out of their patterns:
  `kept_components`, one for each placement). One in a sub-assembly that
  the component holds several times stays at each of them: the first is the
  occurrence it was, the others are new occurrences with its properties,
  its Show When and its joint values there. A sub-assembly placed outside
  the component too keeps its own there. One in a hidden occurrence is
  hidden afterwards. A body's material that a component inside gave it is
  written as its own, and so is the appearance chosen with it
  (`set_component_material`'s `appearance_id`) when the body has none of
  its own; a body without an appearance keeps the colour its import gave
  it. References through a flattened placement follow
  that placement's new body: an occurrence path and the body, face, edge
  and vertex names held with it (in one JSON object or list, or a link's
  `source`) are read together; the path ends at the component's
  occurrence. A feature with picks in several places (`from` with
  `from_occurrence` and `to` with `to_occurrence`, the two bodies of a
  Mortise and Tenon or a wood joint) has each pick follow by the path of its
  own. A feature outside that changed a body inside (a Mortise and Tenon of
  the design) stays and changes the new body, which is the body as it was
  before that feature, so its result is in the design once. Refused, as for
  the component's own bodies, where it cannot: a cut across components
  (`cut_scope`), a feature that made the body in the component, one that names a
  sketch or construction geometry that goes, a component changed or moved inside
  after that feature or placed outside the component too, and, with
  `one_body_per_component`, a body that
  would become one with others.
  `one_body_per_component`: each placement's bodies of one kind
  (solids, surfaces, meshes) become one compound body named after the
  placement. It has the first body's appearance, and the faces of the
  bodies that look different get theirs as per-face appearances; when one
  of the bodies has no appearance, neither has the compound body, and the
  faces of all the others get theirs.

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

## Design policy

| Setting | Allows | General default |
|---|---|---|
| `sketches` | creating or moving sketches directly into the owner | true |
| `features` | creating or moving modelling features directly into it | true |
| `components` | creating, inserting, pasting or moving components directly under it | true |
| `attach_to_others` | its sketches on another owner's face or plane | true |
| `attachments_from_others` | other owners' sketches on its faces and planes | true |
| `first_sketch_attaches` | its first sketch on another owner's face or plane, also when `attach_to_others` is false | true |
| `first_sketch_attachments_from_others` | other owners' first sketches on its faces and planes, also when `attachments_from_others` is false | true |
| `reference_others` | its sketches and features referencing other owners' geometry | true |
| `references_from_others` | other owners referencing its geometry | true |
| `movement` | kept moves of its components: `free` every move, `joints` only along joints, assembly constraints and rigid groups, `play` none; the built-in presets leave it as it is ([Movement levels of components](assemblies.md#movement-levels-of-components)) | `free` |

- **Containment.** A sketch counts under `sketches` only; a child
  occurrence (also one a feature makes: Component from Bodies, a new
  component operation, a pattern of occurrences) under `components`.
  Assembly features that arrange occurrences (joints, as-built joints,
  joint origins, rigid groups, assembly constraints, occurrence moves,
  captured positions, patterns at points) are not modelling features.
  Nor are Rectangular, Circular and Path Pattern and Mirror of components
  and construction planes, axes and points: an owner with
  the `assembly` preset holds its own datums and lays out its components
  with patterns ([An assembly's datums and patterns of components](assemblies.md#assembly-datums-and-patterns)).
  The base feature that holds a linked design's bodies (a linked
  component's, and each component's of a design linked with its
  components) belongs to the link, not to the owner: a linked design whose
  root or sub-assembly has the `assembly` preset keeps it here, and a
  holder with it links designs. So does everything else a link brings (the
  features of a linked component, which is read only, and the components
  its design places): it breaks no containment setting here, so a design
  that breaks its own policy is still inserted and updated.

**A new component beside a part**. A new component that would
go under an owner whose policy has `components` false, from
`create_component` (New Component, also the browser's on a part) or from a
feature's new-component operation (`add_feature`, and `edit_feature` when
the edit makes the component), is placed instead in the nearest owner
above it that takes components: along the owner's first occurrence path
from the root, its parent, then that one's parent, up to the root. The
new occurrence's transform composes the owner's placement in that owner
(at the marker) with the one asked for, so nothing moves; a feature
itself stays in its own component, with the same geometry, and only its
component's parent changes. The reply names where it went: `placed_in`
(that owner), `instead_of` (the refusing owner) and `placement_warning`,
the text the application shows as a hint (`Bracket does not take
components (its policy): New Component made in Assembly instead`, or
`…: Extrude3's new component made in …`). It is one undo step, and the
active component follows the usual rule (the new component when
`create_component` activates it). When no owner above takes components,
the command is refused, with that reason. Commands run without
policy checks (importers) place it where asked. Under the general
defaults every owner takes components, so this happens only below an
owner set to `part` or with `components` turned off.

Violations list each object once per setting: for containment the
objects directly in the owner (not the whole subtree), for attachments and
references the consumer sketch or feature (not each projected edge), with
the owners on the other side. The `components` query includes each
component's `policy`, and the design file stores `root_policy` and a
component's `policy` when they are not the general defaults (missing
settings are their general default, true; a stored policy has every
setting, except in an older file the two first-sketch settings, which
then read as on). The application leaves denied geometry
out of sketch-plane picking and its hover highlight
([app/COMMANDS.md](../../../../app/COMMANDS.md), "Design policy").
`set_policy` is an MCP model command and the three queries are MCP
read-only queries. Tests: `core/model-tests/assembly/src/policy_tests.rs`.

### Design policy > Presets of new and closed designs

**The preset a design is** (`DesignPreset::of_layout`, `of_design`;
`Document::design_preset`), read from the root's policy and the structure,
or none for a custom layout: the root an Assembly is Assembly; the root a
Component with no occurrence placed in it is Component; the root Hybrid
with one component definition, a Component placed once directly in the
root, and no feature of the root's own is Component (the other Component layout);
any other Hybrid root is Hybrid. The `components` query gives it as
`design_preset` (null for a custom layout), the Browser Root's icon.

**Closed designs** (`file::design_preset_of_text`, `design_preset_of_file`;
the bridge's `design_preset_of_file(path)`: the id, empty for a custom
layout, an error for a file that cannot be read or is no design file) are
read from the file's saved `root_policy`, `components` (their `policy`),
`occurrences` (`component`, `parent`) and the features' `component`, with
nothing else of the file checked, nothing loaded and nothing computed, so
that the design lists can show it for every design on a reading thread. A
file of version 1, or one without components, is the root alone with the
general defaults: Hybrid.

**Changing a preset where it fits.** The `policy` query's `presets` give,
for each preset, the blocked settings the owner's present objects would
break under it (`conflicts`, each `setting` and `count`). An empty list
means the preset fits as it is: a Hybrid root with geometry of its own and
no occurrence placed in it can take Component, one undo step with
`set_policy` that changes no content, undone in one step. A root with
components placed in it lists `components` for Component; one with
sketches or features of its own lists them for Assembly. The application
offers only the presets that fit from the Browser Root's icon and says
why the others do not ([app/COMMANDS.md](../../../../app/COMMANDS.md),
"Design presets' question and icons"); the policy commands themselves keep
their rules (a policy governs new work only).

## Dependencies of a design object

`impact` is what a change of the selection may affect: `{change, tried,
items, components}`. `items` lists every object below the selection once,
nearest first: `{node, depth, via, loses_input, failing_now, trial}`;
`via` is the nodes between the selection and it, `loses_input` that a
deletion takes one of its inputs (a direct child), `failing_now` that it
fails before the change (a feature; an operation's toolpath is no part of
this). `trial` is what a held preview of an edit of the
selection evaluated: `ok`, `new_error` (with `message`), `still_failing`,
`unevaluated` (the preview left it rolled back or suppressed: no result),
or `not_tried` without such a preview. A path is no result: only `ok`
says something was built. `components` are the components whose objects
are affected, `{uid, name}`.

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

## Options of inserted components

**What options add to other commands and queries.** These are described
in their own entries; with options they take or give (`insert_component`'s `parameters`, `config`, `moves`, `refused` and `reused`: [Component commands and queries](assemblies.md#component-commands-and-queries)):

| Elsewhere | With options |
|---|---|
| `update_library_parts` | a part with options: its `rev` and `config` as for other parts, which can be in the same command; `changes` |
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s ([BUILD's commands](build.md#commands)) |
| `form` | with `component` (or `occurrence`): the source's form in the component's values, a bound field `driven` with `bound` and `parameter`; `parameters`, `config`, `row`, `designation`, `error`, `variants`. With `library` and `values` (as `insert_component`'s `parameters`): the form before it is inserted, with `moves`, `refused`, `library`, `rev`, `component`; nothing changes |
| `components` | `has_options` ([Which components have options](#which-components-have-options)); a component whose source keeps values per occurrence: `per_occurrence` ({parameter: text}); one with variants: `variants` (`name`, the Browser entry's; `components`, the family in the design's order) |
| `library_parts`, `parts_list` | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). `parts_list` counts components with options in one row by source, values (per-occurrence ones left out) and designation |

### Options of inserted components > Which components have options

The `components` query gives `"has_options": true` on a component with
options to change: a library part or a linked design inserted with
options (a derived part made with `parameters`, a BUILD part, or a
design linked with its components and options) whose source design has a
published parameter (a field of its `form`) or a configuration option.
Left out on any other component: one inserted without options, a linked
design whose source has neither, a component of the design's own and the
design itself. These are the components whose `form` query (with
`component`) has fields or whose `configure` query (with `component`)
lists options; the app shows the Browser's gear on their rows only
(docs/ui-conventions.md, "A configurable component's gear"). The source
is read as the design keeps it and nothing is configured: a component
whose values its source cannot be made in still has its options, and its
card says what is wrong.

## Where a sketch edit shows the components

A component can be placed by a feature after its sketch: a joint, a Move.
Edit Sketch rolls the timeline back to just after the sketch, so at the
marker the component is where the features before the joint leave it,
usually at the design's origin. `set_marker` with `hold_placements` true
keeps showing every occurrence where it was before the move:

```json
{"cmd": "set_marker", "position": 3, "hold_placements": true}
→ {"recomputed": 0, "error": null, …}
{"query": "components"}
→ {"occurrences": [{"name": "Pulley:1", "world": [[1, 0, 0, 60], …], …}], …}
```

- Everything that says where the design shows something reads the held
  placements: `components` (`transform`, `world`), `instances`, and the
  queries that place their answer in the design. An occurrence that a
  rolled-back feature makes (a component pattern's) is not there.

### Measure > Selections by names and as entities

They take what an agent has at hand without looking up ids first, and
every refusal names the values that would be taken (`api::analysis`
`resolve_selection`, `occurrence_path`, `selection_transform`):

- **Occurrence paths by names.** `occurrence` is a path from the root by
  occurrence ids (`"O1/O4"`), by the occurrences' names as the
  `components` query gives them (`"Arm:1/Pin:2"`), or
  both mixed (`"O1/Pin:2"`); spaces around the `/` do not
  matter. A name matches in any case, and a component's name alone
  (`"Arm/Pin:2"`) matches its occurrence where that
  component is placed only once. The answer gives the path resolved, by
  ids: `a.occurrence` and `b.occurrence` (`"O1/O4"`) for each selection
  that gave one. A name that matches nothing where the path has got to is
  refused with the occurrences there (`invalid occurrence path “…”:
  there is no occurrence Block:9 in Assembly; its occurrences are
  O1/O2 (Assembly:1/Block:1), O1/O3 (Assembly:1/Block:2)`), and one that
  matches several likewise (`'Block' in Assembly is any of …`).

## Physical Properties

| Query | Fields | Result |
|---|---|---|
| `properties` | `bodies` (default all), `components` ([Placed bodies, boxes and topology](#placed-bodies-boxes-and-topology)), `density`, `densities` {uid: g/cm³}, `temperature` (`C` or `F`, the preferred unit when left out) | `bodies`, one entry per placement of a body: `uid`, `name`, `occurrence` (a body of a component), `material`, `density`, `no_material`: true when no material is set for it anywhere (the built-in default gives `material`, `density` and `mass`), `component`, `component_name` and `component_bodies` (the body's component, its name and its own body count; not for the root's bodies), `path` (the occurrence path by uids, `O1/O4`; not for the root's bodies), `part` (a placed part's body: its definition with the values and the body's index as text, the same for equal parts), `volume`, `area`, `mass`, `center_of_mass` (design coordinates), `inertia` (3 × 3, at the centre of mass, along the design's axes), `principal_moments`, `principal_axes`, `bbox` {`min`, `max`, `size`} along the design's axes, `faces`, `edges`, `vertices`, `material_properties` and `material_properties_by_units` (a body with a material, [Units, decimals and material values](#units-decimals-and-material-values)); `total`: `volume`, `area`, `mass`, `center_of_mass`, `inertia`, `bbox`, `faces`, `edges`, `vertices`; with `components` also `components`: `uid`, `name`, `occurrence`; `units`, and `decimals` and `thousands_separator` when the design sets them |

### Physical Properties > Placed bodies, boxes and topology

The `properties` query places the bodies as the design places them and
also gives each body's overall size and its topology, and their totals
(`physical_extent.rs`):

- **Placed bodies**: a body counts once per occurrence that places it, as
  the [Center of Mass](#center-of-mass) query counts it. `bodies` has one
  entry per placement, in the document's order of the bodies and the
  assembly's order of the occurrences; the entry of a body of a component
  has `occurrence`, the path's name (`Arm:2`, `Frame:1/Arm:2`), and the
  root's bodies have none. Each entry's `center_of_mass`, `inertia` and
  `principal_axes` are in the design's coordinates, moved and turned by
  its occurrence (mass, volume, area and the principal moments do not
  change with a rigid placement), and its `material` and `density` are
  what the body has on that occurrence path: its own material, else the
  nearest component default up the path, else the root's, else none
  (`no_material`, no mass). Each body's properties are computed once per
  density. A body asked for in `bodies` and also in a component of
  `components` counts once per occurrence. The total adds every entry, so
  a component placed twice counts twice; over every body (neither `bodies`
  nor `components`) when every body has a material, its `mass`, `volume`
  and `center_of_mass` are the `center_of_mass` query's. A body that no
  occurrence places (a component placed nowhere) has one entry, in its own
  coordinates; the `center_of_mass` query leaves it out. One in a component
  that [Remove Component](assemblies.md#remove-component-remove_component)
  took out has an entry only when `bodies` names it.

- `components`: components whose bodies count, those of their
  sub-components included, besides `bodies`. An entry is a component's
  uid or name (`"C2"`, `"Arm"`: every placement of it counts), or
  `{"component": …, "occurrence": …}` with either or both: `occurrence`
  (a path from the root by uids, `"O1/O4"`, or by names, `"Arm:1/Pin:2"`)
  takes the component only as placed there, the way the app's selection
  of a component in the view or the browser names it. The root component
  is the whole design. The answer then lists `components` (`uid`, `name`,
  and `occurrence`, the path's name, when one was given), which Physical
  Properties' window names in its title. An unknown component or
  occurrence, or an occurrence that places another component, is an
  error. With neither `bodies` nor `components`, every body counts, with
  all its placements.

## Mass property overrides

- **What counts.** For a body at a placement, the outermost occurrence
  or component override on its path within what is measured (an
  occurrence's own before its definition's), which stands for its whole
  subtree once; else the body's at that placement, else the body's
  (`Document::applied_mass_override`). What is measured: the whole design
  counts every override; `components` count the component's own and
  those below it; `bodies` count only the body's own (a child keeps its
  values for separate inspection). A body asked for and in a component
  asked for counts as the component measures it.

- **`properties`.** A body with its own override has `mass`,
  `center_of_mass`, `inertia`, `principal_moments` and `principal_axes`
  from it (the last three left out when the inertia is unavailable), no
  `no_material`, `calculated` (`mass` when it has a material,
  `center_of_mass`, `inertia`) and `mass_override`: `target`, `stored`,
  `manual` (`mass`, `center`, `inertia`: what was given),
  `unavailable` and, when a linked design gives it, `inherited` (the
  linked `component` and its `name`). A body a component's or an occurrence's override stands
  for keeps its own values and has `covered_by`, the index in
  `overrides`: one entry per overridden placement with `target`,
  `stored`, `manual`, `unavailable`, `inherited`, `path` (by uids), `occurrence` (by
  names), `bodies` (how many it covers), `mass`, `center_of_mass` and
  `inertia` (design coordinates), `principal_moments`, `principal_axes`
  and `calculated` (when each covered body has a mass). Each body has
  `counted_mass`: what it adds to the total (a covering override's mass
  on its first body, 0 on the others). The `total` combines the bodies
  not covered that have a mass and the `overrides` (geometric `volume`
  and `area` stay the bodies'), with `overridden` (how many count),
  `no_material` only for bodies neither with a material nor covered,
  then also `known_mass` and `known_center_of_mass` (of what has a
  mass), and `unavailable` (`center`, `inertia`) with those left out.
  `components` entries have `path`, the stored `component_override`
  and `occurrence_override`, and `component_inherited` and
  `occurrence_inherited`, what a linked design gives the same targets.

## Manufacturing check

The answer: `problems` and `warnings` (their numbers over all components),
`components` (those with the most problems first, then warnings) and
`left_out` (`component` or `body`, `name` and `why`: `purchased`, also for
a reference component, or `not_solid`). While a listed body or the pull is
not there at the marker the answer is `{"error": …}`, in words. A
component has:

| Field | Meaning |
|---|---|
| `component`, `name`, `bodies` | Which one, and its bodies checked. |
| `method`, `method_from`, `method_text` | The method; `query`, `chosen` (its property), `automatic` or `none`; and as the interface shows it (`Milling (automatic)`). |
| `status` | `findings`, `no_problems`, `choose_method` (none is worked out), `not_checked` (there is no check for the method), `waiting`, or `failed` with `error`. |
| `limits` | Each limit of the method: `key`, `label`, `unit` (`length`, `angle`, `number`, `count`), `value` (null: not checked), `source`, `from` (the rules', printer's or machine's name), and what it is without the caller's own: `default`, `default_source`. |
| `findings` | What is wrong, each with `kind`, `title`, `level`, `message`, `advice`, `measured`, `needed`, `measure` (what the two are: `length`, `angle`, `area`, `count`), `body`, `places` (faces by their [topological names](core.md#references-to-geometry), or the body) and the box round the place in the design, `min` and `max`. |
| `problems`, `warnings`, `notes` | Their numbers, and what else is worth saying in words. |
| `pull` | A molded component's `direction` and `from` (`given`, `automatic`). |
| `unchanged` | True when nothing it depends on changed since it was checked last: the answer is the kept one. |

### Feature definitions > Patterns of components

`objects` of a Rectangular, Circular or Path Pattern or a Mirror may be
`components`, as Pattern at Points' (absolute occurrence paths, each
once, none containing the feature's component): each copy is an
occurrence of the source's component (a shared definition, no new
bodies), placed in the feature's component at `element ∘ source
placement`, the source placement carried into the feature's component
through `context` (the absolute path of the occurrence that places the
feature's component; omitted: its first placement).

#### Feature definitions > combine > Joins that touch only another component's body

The `sketch` query's `frame` is in the sketch's component's coordinates
(as the bodies of the component are); a client that draws a direction from
it in the design moves it by the `world` placement of the occurrence it
shows the sketch at (the `components` query).

## Wing Structure: ribs and spars

| Field | Meaning |
|---|---|
| `source` | the wing. A wing without `sections` has the one panel `p1` |
| `panels` | the ids of the wing's sections it reaches over; left out: all |
| `sides` | of a wing with both halves: `both` (left out), `first` or `mirrored` |
| `source_use` | `reference` (left out): the wing is only the shape, and its bodies are left out of mass, parts lists and every output that names no bodies. `physical`: they count as any body |
| `skin` | `upper_allowance`, `lower_allowance`: room for a skin, square to the wing's surfaces; left out: none |
| `ribs` | [rib groups](#rib-groups) |
| `overrides` | [single ribs' own values](#overrides-of-single-ribs) |
| `spars` | [spars](#spars-and-their-openings) |
| `minimum_material` | what an opening leaves to the rib's edge or to another opening at least before that is a warning; left out: 2 mm |
| `output` | `bodies` (left out), `components` (a component for each body) or `joined` (what touches is one solid) |
| `edges`, `skins`, `lightening`, `joints`, `controls` | [edge stock, skins, lightening openings, joints and control surfaces](#wing-edges-skins-joints); left out: none |

### Wing Structure: ribs and spars > Bodies, components and materials

- **`components`**: each body is a component's, kept in step with the
  structure in the same undo step. An edit that would remove a component with
  features, components or drawings of its own is refused.

### Components copied into another design > paste_components

| Command | Fields | Result |
| --- | --- | --- |
| `paste_components` | `copied` (the answer of `copy_components`, unchanged) | `components` (each `component`, `occurrence`, `name`), `component` (the active one), `link_messages` (the copy's `notes`, and what else was left out); undo step `Paste New Slide` or `Paste New 2 Components` |

#### Feature definitions > patch > Patterns and mirrors of a Patch or a Boundary Surface

- `bodies`, `faces` and `components` objects, the copies of solid features
  and of a surface loft, and the body a stitched patch sews are copied as
  their own sections say.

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

#### Components and occurrences > Component commands and queries > Undo steps, visibility and the design file

- Design file (version 2 and later), when there are components:
  `root_component` (the root's name when renamed), `components` (`uid`,
  `name`, `created_by`, `link`), `occurrences` (`uid`, `component`,
  `parent`, `number`, `transform` rows unless the identity, `grounded`,
  `"visible": false`), `active_component`, and a feature's `component`
  when it is not the root. Files without them load with every feature in
  the root component.

### Components and occurrences > A component's chosen color

- The `components` query lists the chosen color as `color` (left out while
  the component has its automatic one). The design file keeps it with the
  component (`"color": 3`; a design file with one outside 0 to 7 does not
  open); a rename keeps it, and a copy of the component takes it along,
  also one that Paste New makes as its bodies (a linked component, one made
  from bodies).

### Inserting designs as components > Rows of a design without components

`insert_component` with `path` and `config` links a design file without
components as a derived part of the file made in that row; with
`copy_into_project` the copy is linked in it. The `components` query
gives such a component `link_options` as it gives a design linked with
its components ([A design linked with its
components](linked-designs.md#a-design-linked-with-its-components)):
`config` (the row it starts from), `parameters`, `row` (the row its values
match, null when none), `closed` (whether the source's rows are its only
combinations) and `error`. It is given when the component was linked in a
row (`config`) or its source has rows; a design file linked with options
but without rows, a library part and a BUILD part give none. Update Link
reads the changed file (the copy in the project for a copy) in the same
row. Its sketches: [A design without components linked in a row keeps its
sketches](linked-designs.md#linked-sketches-and-construction).

### Folders and order of occurrences > Folders of a component's occurrences

| Command | Fields | Result |
|---|---|---|
| `set_occurrence_folder` | `occurrence` (uid, name or path), `folder` (a name; null or left out: in no folder) | `folder` (the occurrence's folder after it, or null); undo step `Move Rail:1 to Frame` / `Take Rail:1 out of its Folder` unless nothing changes; nothing recomputed |
| `rename_occurrence_folder` | `component` (uid or name), `folder`, `name` | `folder` (the new name, trimmed); every occurrence of the component in the folder takes the name; undo step `Rename Frame to Profiles`, none for the same name; nothing recomputed |
| `rename_body_folder` | `component` (uid or name), `folder`, `name` | `folder` (the new name, trimmed); the same for a folder of the component's Bodies folder: every body of the component at the marker in it takes the name (`Rename Glass to Panes`) |
| `reorder_folder` | `component` (uid or name), `kind` (the list: `components`, the occurrences placed in it; `bodies`, `sketches` or `construction`, its Bodies, Sketches or Construction folder), `folder`, `index` (its new place among the folders of the list, counted without those moved; 0: first), `with` (other folders of the list that follow it, in this order; default none) | `index` (its place after the move), `folders` (the list's folders in their order); undo step `Reorder Frame` (several: `Reorder 2 Folders`), none when the design keeps that order already; nothing recomputed |

- **The order of the folders** of a list is that of their first items until
  `reorder_folder` gives them one. The design then keeps it by component and
  list (`"folder_order": {"C0": {"bodies": ["Glass", "Frame"]}}` in the
  design file, left out when no list was reordered; a build before it
  refuses a design that has one), and the `components` query lists it on
  the component (`"folder_order": {"bodies": ["Glass", "Frame"]}`). Folders
  it does not name, such as new ones, come after those it names, in the
  order of their first items. A renamed folder keeps its place; one that
  loses its last item leaves the order. A copy of the component brings the
  order. An exported script brings that of the folders it makes (sketches
  and construction). Refused: a folder the list does not have, an index
  past the end, and `components` of a component linked from another file.

- The `components` query lists `"folder"` on an occurrence in one (left
  out otherwise).

### Folders and order of occurrences > The order of sibling occurrences

A parent component's occurrences are kept in an order: the order the
browser and the queries (`components`, `instances`) list them in, kept
in the design file by the order of `occurrences` (a file opens in the
order it lists them). A new occurrence comes last.

## Assembly cuts

- **Queries:** the `components` query's occurrence tree has, for a
  machined occurrence, `machined`: `{"cuts": [feature uids, timeline
  order], "bodies": [the definition bodies machined], "note": "Machined in
  this assembly; its own design stays as it is."}`.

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

### Moving items between components > Moving an occurrence to another parent

| Query | Fields | Result |
|---|---|---|
| `reparent_occurrence` | `occurrence`; optionally `parent` and `with`, as the command's | `occurrence`, `name`, `path`, `path_name` (`Root/Assembly:1/Part:1`), `component`, `component_name`, `parent`, `parent_path`, `grounded` (of the first occurrence), `occurrences` (every occurrence that moves: `occurrence`, `name`, `path`, `path_name`), `rigid_group` (the other members of the rigid groups that hold them, and of the groups that hold those, in the same form), `contents` (`occurrences`: the paths placed in it below it, each from its moved occurrence when several move; `components`, `bodies`, `features`: counts), `problems` (why the occurrence cannot move at all), `destinations` (every placement of the root and of each component: `component`, `name`, `occurrence`, `path`, `parent_occurrence`, `current`, `eligible`, `reason`, `reasons`); with `parent` also `plan` |

## Assembly datums and patterns

An owner with the `assembly` preset ([Design policy](core.md#design-policy))
holds components only, but an assembly also needs a layout of its own:
datums to place and turn its components on, and repeats of them. Its
containment (`crate::policy::containment`) allows:

- **Patterns and mirrors of components**: Rectangular, Circular and Path
  Pattern and Mirror with `objects` `components`
  ([Components in the patterns and Mirror](solid-features.md#patterns-of-components)),
  and Pattern at Points of components. They may use the assembly's own
  axes and planes (`"axis": "F4"` of a construction axis of the same
  owner) as well as the origin's and other occurrences'.

### Assembly datums and patterns > Release a copy from its pattern

The `components` query names the pattern of each copy a pattern made:
an occurrence row has `pattern` (the feature's uid) only then; the
Browser offers Release from Pattern on such a row
([app/COMMANDS.md](../../../../app/COMMANDS.md), "Release from Pattern and
Freeze in Place").

### Assembly datums and patterns > Where repeats belong

- **Identical copies of one definition** are a **component pattern** in
  any design: Rectangular, Circular, Path Pattern, Mirror or Pattern at
  Points with `objects` `components`. Every copy is an occurrence of the
  same component, so an edit of the component changes them all, and one
  copy that must differ is released ([Release a copy from its
  pattern](#release-a-copy-from-its-pattern)) and then made unique.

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

- **At import:** `import_file` with `repeated_parts` runs it in the
  import's own undo step (`Import assembly.step`) with either
  `structure`: `base` (and a file without an assembly): on the one base
  feature; `components`: on each part's base feature, so copies the file
  holds inside one part become occurrences of a component in that part
  (the parts the assembly places more than once are shared by it
  already). Its reply adds `repeated_parts`, the result above, of all of
  them together. A failure takes the import back. The application's
  Import STEP dialog offers it as **Find repeated parts** (off by
  default, `app/COMMANDS.md`).

### Rigid groups > Rigid group command

- **Members from picks** (`joints::rigid_group_members`, used by
  `add_rigid_group`; the application's Rigid Group command does the same
  with the `components` query's `flexible`): each pick goes down through
  the Flexible placements it lies in, and its member is the occurrence it
  reaches in the component the last of them places. Picks on Base and on
  Top inside Cap, both in the Flexible Switch:1, give `Switch:1/Base:1`
  and `Switch:1/Cap:1` (Cap is rigid in Switch: Top moves with it). Picks
  that lie apart each keep their own path: picks on Base inside the
  Flexible Switch:1 and on a bracket of the root give `Switch:1/Base:1`
  and the bracket, not Switch:1 whole.

### Flexible subassemblies > Places inside a flexible occurrence

- Each placement inside a flexible occurrence is kept for that
  occurrence alone, in its component's coordinates; the occurrence's own
  placement (what the other occurrences show) stays. The instances
  (`instances` query, display, exports), path placements (`joint_frame`,
  joint origins, contact sets' bodies) and the `components` query's
  `transform` and `world` use them; the `components` query's tree entry
  of a flexible occurrence has `flexible` and `joint_values` (per joint
  uid, the motions' values for it).

### Assembly poses and positions > Assembly Pose

- **An occurrence's Assembly Pose** is on or off for the session. An
  occurrence that no joint, constraint row or rigid group holds
  (unjoined) has it off by default and shows where it is built: its own
  placement, moved by the timeline's features. One they hold (joined) has
  it on by default and shows where they place it. A Joint or Constraint
  added to an occurrence turns its Assembly Pose on (one more joint, row
  or group holds it). The `components` query's tree gives each occurrence
  whose state is not an unjoined one's default `assembly_pose`: `{"on",
  "posed", "joined"}`.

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

## A design linked with its components

The design file records what was made for what in the link's `tree`
(`components`: `source`, `name`, `component`, `feature`, `gone`;
`occurrences`: `source`, `occurrence`, `gone`; `features`: `source`,
`feature`), by the design's uids, its `envelopes` (`detail`,
`feature`, `occurrences`) and its `options` (below); Save Component as
Design keeps it for a linked component inside the saved one. The
`components` query gives the linked component `"link_tree": true` and each
of its components `"linked_in"` (the linked component's uid). A feature of
one of its components opens the linked design's notice.

### A design linked with its components > Options of a linked tree

- **Queries.** The `components` query gives the linked component of a
  tree `link_options`: `config`, `parameters`, `row` (the row its values
  match, null when none), `closed` (whether the source's rows are its only
  combinations; an open table's rows are presets) and `error`; null for a
  tree without options. A design file without components linked with
  options gives the same `link_options` when it was linked in a row or its
  source has rows ([Rows of a design without
  components](assemblies.md#rows-of-a-design-without-components)).
  `configure` with `component` (and an optional `config` to try),
  `library_parts`' and `parts_list`'s `options` give its options as a
  derived part's (`part` its base feature). `link_parts` gives a file's
  `rows` and `default_row`. `links` gives it `options` true.

### A design linked with its components > Choose Linked Parts and Show as Envelope

- **Show as Envelope.** `set_link_envelope` presents one body for the
  selected occurrence, or for each occurrence of the component with
  `all: true`. Its component and the linked tree stay in the document to
  keep parent relationships and flexible joint values. Showing the
  occurrence in full removes the presentation override. The `components`
  query gives the detail size as `envelope` and the body id as
  `envelope_body` on the occurrence.

### A design linked with its components > A new linked subassembly starts Flexible

`insert_component` with `link` (its default) of a design with
components, with or without `config` and `parameters`, and another
placement of a linked component the design already has in the same
options (`reused`), make the new occurrence Flexible when the mechanism it
keeps can move: a joint or as-built joint of the linked component, or of a
placement nested in it that the design makes flexible, that is not
suppressed (a row's suppression leaves it out of the link), has a free
motion that is not driven and whose limits leave it travel, and does not
join two parts the design holds fixed (grounded, the component's own
bodies, or tied to those or to each other by a rigid group). Otherwise,
and for a copy, a flat link (chosen parts, a design without components)
and a library part, the occurrence is rigid. The default is part of the
insert's undo step (`Insert <file>`), so one undo takes the occurrence and
its state away; nested placements keep the states the design gives them.
Nothing sets it later: existing occurrences, opening a design,
`update_link`, `replace_component` (whose inserted occurrence goes) and
copies keep their own state, and `set_occurrence_flexible` with `false`
keeps a new placement rigid through saving, reopening and updating the
link. The answer of `insert_component` does not say it; the `components`
query's `flexible` of the occurrence and the `joints` query's `flexible`
entry show it.

## Replace Component

| Command | Fields | Result |
|---|---|---|
| `replace_component` | `occurrence` (uid or path) or `component` (uid or name: its first occurrence); the replacement: `path` (a design file; or a STEP or IGES file, `.step`, `.stp`, `.iges`, `.igs` in any case, with `structure` for a STEP assembly; or a circuit board's `.kicad_pcb`), `library` (a library part, as `insert_component`'s, its row in `config`) or `with` (another component of the design, uid or name); `link` (a design file or library part: default true, linked, else copied with its history; a STEP or IGES file: false only; a board: true only); `parameters` (a design file or library part inserted with options, as `insert_component`'s: an open table's options); `modeled_threads` (a library part's, default false, [Modeled Threads](#modeled-threads-of-a-library-component)); `structure` (a STEP or IGES file only: `components`, the default, or `base`, as `import_file`'s); `all` (default true: every occurrence of the component; false: the one picked); `base` (the folder of relative paths; left out: the design file's); `name` (the inserted replacement's, checked as `insert_component`'s: in all occurrences it keeps its own instead of taking the old one's); `mount_setup` (a mounted component's replacement without a mount setup, [Replacing Build and mounted parts](#replacing-build-and-mounted-parts)) | `component` (the replacement), `name` (its name now), `replaced` (the old component), `removed` (true: it went, no occurrence of it was left), `occurrences` (those that place the replacement now), `references` (each origin or pick that named the old component's geometry, in timeline order: `feature`, `feature_name`, `slot` (a joint's `a`, `b`, `origin`, `from`, `to`, `row 2 (insert): a`, `origin 1`; a joint origin's direction `a: direction`; another feature's field, `projections 1`, `plane`, `bodies 2`), `matched` (`name`, `geometry`, `order`: a mount frame [paired by order](#how-mount-frames-are-paired), to be checked, or null: unmatched) and `message`, in words), `unmatched` (how many found no match), `inserted_name` (the replacement took the old component's name: the name it was inserted with, which `name` gives it; null otherwise, and when that name is only the old one numbered, `Bracket (1)`), `mount_setup_needed` (with `mount_setup: "later"`), `warnings`; with `modeled_threads` `cosmetic_threads` and `cosmetic_threads_message` |

### Component libraries > Library parts

| Query | Fields | Result |
|---|---|---|
| `library_parts` | none | `parts`: per library component of the design, `component`, `name`, `linked`, `occurrences`, `library` (as recorded), `version` (`v1.0.0 (3f9a2c1)`); a component with options adds `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). Each BUILD source is an entry too ([Sources](build.md#sources)): `source`, `component` (null), `name`, `library` (the record: `library`, `url`, `rev`, `component`, `label`, ...), `url`, `rev`, `label`, `designation` (the pattern), `build`, `supplier`, `part_number`, `supplier_url`, `config` (null), `version` and `uses` (the derived parts) |
| `installed_libraries` | none, or any of `search` (words: each is in the component's name, id or category or its library's name or id, in any case), `library` (id or name), `category`, `offset`, `limit` (default 50), `detail` | `libraries`: each library on this computer at its newest version, never fetched: `id`, `name`, `url`, `rev`, `label`, `license`, `access` ([Libraries for subscribers](#libraries-for-subscribers)). Without fields each has `component_count` and `categories` (`{category: number of components}`), no components. With any field, the libraries that have some of the components asked for, each with those `components` (`id`, `name`, `category`, `configurable`; with `detail` true also `options`, `published`, `rows`, `default_row`, `threads`). `total`: all the components that match; `offset`; `hint`: how to ask for more, in words |

## Mount Component

| Command | Fields | Result |
|---|---|---|
| `build_mount_setup` | `component` (uid or name; the root by its name or `C0`), `face` (a flat face of its bodies), `holes` (round edges, hole faces or slots), `name` (the face frame's; `base` when left out) | `{component, face: {feature, name}, holes: [{feature, name, diameter}]}`; one undo step `Mount Setup of <name>` ([Mount setup](#mount-setup)) |
| `build_mount` | `component`, `at`, `side`, `across`, `rotate`, `flip`, `face`, `holes`, `hole`, `hardware`, `repeat`, `copy`, `series` ([Mounting](#mounting)); on a flat face `place`, `center`, `existing`, `measure_from` in place of `side`, `across`, `rotate` and `flip`; `holes_in` ([Mount Component on a flat face](#mount-component-on-a-flat-face)) | `{component, occurrence, joint, plane, points, holes, hardware, copies, warnings}` (`plane` null but for holes made in the assembly); one undo step `Mount <name>` |
| `build_mount_edit` | `component` and any of `build_mount`'s `at`, `across`, `rotate`, `flip`, `side`, `place`, `center`, `existing`, `holes_in`, `face`, `holes`, `hole` and `hardware` (null for each but `at`, `flip` and `hole` clears what the record keeps), `repeat` (the whole set), or `pattern` alone; another field is refused. A shaft mount takes `hole` and `flip` (its other fields through `build_mount_shaft` again) | as `build_mount`'s; one undo step `Edit <name>` (`Pattern <name>` for a pattern) ([Editing and keeping a mount up to date](#editing-and-keeping-a-mount-up-to-date)) |
| `build_mount_refresh` | `component`, `set` (true: every mount of its operation that is out of date) | `component`, with `set` also `refreshed` (the components whose holes were moved); its points and holes moved to the marker, one undo step `Bring the holes of <name> along` |
| `build_mount_take_out` | `component` (uid or name) | `component`, `rest`, `rest_kind`; one undo step `Take <name> out of <n> mounts` ([The mounts of one operation](#the-mounts-of-one-operation)) |
| `build_mount_dissolve` | `component` (uid or name), `set` ([which mounts](#a-mount-dissolved-or-removed)) | `component`, `dissolved` (the components whose mounts were dissolved), `features` (the features the mounts made, kept: joints, points, holes, the hardware's derived parts and joints), `hardware`; one undo step `Dissolve the mount of <name>` ([A mount dissolved or removed](#a-mount-dissolved-or-removed)) |
| `build_mount_remove` | `component` (uid or name), `set` | `component`, `unmounted` (the components), `removed`: `features`, `components` (the hardware); one undo step `Remove the mount of <name>` |

## Flow data of components

| Query | Fields | Result |
|---|---|---|
| `flow_data` | `component` (uid or name) or `occurrence` (its component's), or neither | the component's entry (refused without flow data: `… has no flow data`); without fields `components`, the entries of all that the design uses, each component once |

### Mount Component on a flat face > Failed features of a placed part's source

- The `components` query gives the component's `source_failures`:
  `source`, `feature` (the feature here that warns) and `failures` (each
  `feature`, `message` and, where it says more, `detail` with the source's
  names and ids). Left out when nothing failed.

## Metric and inch components

The cards of `library_components` and the component of `link_target` have the
field as well. MitCad Cloud's cards do not give it: the card's `standard`, `tags`,
`category` and `group` are read for the same signs. A card that has a
`unit_system` keeps it. The `components` of `community_groups` count all of them,
metric and inch; `components_shown` those of a choice
([Standards by region](#standards-by-region)).

## Standards by region

**Counts under a choice.** `community_groups` takes `units` (`"metric"` or
`"inch"`) and `region` (one of the regions but `"international"`), both
optional; any other value counts all. They go to MitCad Cloud as the
`unit_system` and `standards_region` of `GET /community-groups`. A service that counts so gives each group, beside
`components`, `components_shown`: how many of those the filters on these
choices show, by the rules above and those of `unit_system`. A service that
does not leaves it out, and the pickers then show no number for a group until
its components are read.

## The drawing book

`{"query": "drawing_book", "base": "<the design file's folder>"}` (`base`
left out: the folder the design was read from):

| Field | Meaning |
|---|---|
| `title`, `cover` | as kept |
| `drawings` | the book's drawings in its order: `source`, `design` (the file's name; empty for the design itself), `drawing`, `name` (its current name, or as kept when it is gone), `sheets` (its current count; 0 when it is gone), `source_index` (its source in `sources`; null when its design is not linked any more), `problem` when it cannot be printed |
| `problems` | the drawings' problems: `Drawing1 is no longer in b.mitcad`, `Drawing1 of b.mitcad: b.mitcad is no longer linked in this design`, `Drawing1 of a.mitcad: cannot read a.mitcad: …`, `Assembly is no longer in this design` |
| `sources` | what can go into the book: the design itself first (`source` null), then each linked design once, in the order of the components that link it (several components or placements linked to one file are one source): `source` (the first link's path), `design`, `file` (the file it is followed to), `components` (the linked components' names), `drawings` (`drawing`, `name`, `component_name`, `sheets`), `problem` when the file is not followed (outside the project) or cannot be read |

## Bodies and components hidden in a view

What lies under a point of a view, named as `hide_placements` takes it:

| Query | Fields | Result |
|---|---|---|
| `drawing_body_at` | `drawing`, `view`, `at` (sheet mm); `picked` (optional): bodies picked on the view, a list as `hide_placements`' | `drawing`, `view`, `body`, `occurrence`, `name`, `occurrence_name`, `bodies`, `components`, `other_views` (`bodies` and `components`: counts); `body: null` and nothing more where no body lies |

The body is the one of the edge a click there picks
([What a click takes](#what-a-click-takes)), else of the cut face there, else
of the face nearest the eye. When it is one of the `picked` bodies, `bodies`
lists them all, each once. `components` are the
occurrences the `bodies` lie in; `other_views` counts the drawing's other
views that draw any of them. `body` is null where no body lies, on a cut
sheet and for a view that hides no bodies of its own.

## Assembly instructions

| Command | Fields | Result |
| --- | --- | --- |
| `add_assembly_instructions` | `explode` (the explode view, by name), `name` (the drawing's; `<component> Instructions`, made free, when left out), `size` (A4 when left out), `orientation` (`portrait` when left out, or `landscape`), `steps_per_page` (1 when left out, 2, 4 or 6), `parts_page` (true), `cover` (true), `words` (the pages' texts in another language, below) | `drawing`, `name`, `component`, `sheets` `[{sheet, name, page}]` (`page`: `cover`, `parts` or `steps`), `steps` `[{step, id, name, note, sheet, view, components}]` (`components`: `[{component, name, number, count}]`, what the step adds), `warnings`; undo step `Add <name>` |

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

### Import and export > .f3d import with the timeline

The result: `file`, `design`, `items` (timeline items), `counts` (items
per outcome: `parametric`, `partial`, `fallback`, `skipped`), the
`verdict` of all its designs ([Import reports](#import-reports)) and
`report`, per design (`report.designs[]`):

- `components` (`components` made, `occurrences` placed, `external`
  occurrences of other documents placed as occurrences of empty
  components, `linked` those of them filled from their documents' files,
  `placed_inside` the captured positions inside them that placed copied
  occurrences, `items` per component);

#### Import and export > .f3d import with the timeline > Components of other documents in an .f3d design

`report.designs[0].references`: per document `document` (its URN),
`name` (the package description's or the reference folder's, else the
file's name without ` vN`), `version`, `file`, `found` (`chosen`,
`reference folder`, `package`, `by its GUID`, `beside the design`),
`status` (`linked`, `missing`, `skipped`, `failed`), `note`,
`components` (MitCad's), `occurrences`, `items` (its own import's items
by outcome) and `references` (its own); and of its own import
`fallbacks` (each item that fell back to the file's bodies,
`name: why`), `light_bulbs` (as the design's), `joints` (as the
design's, when it has any) and `seconds` (how long its import took; left
out where the import had already imported the document for another
reference, which the copies share); and `stored_bodies` and
`matching_bodies` (the solids its file stores and those its import's
bodies match by volume within 0.1 %; left out when 0, and in its line of
the text `; x of its y stored solids match by volume`). A package's top
design stores no solids of its own: the Import Report's volume line then
sums these over its linked documents, each document once (`x of the y
solids stored in its linked documents match by volume`), and a design
without any stored solid says so instead of `0 of the file's 0`. A
warning names the documents not imported; their components stay empty.
`references.json`:

```json
{"format": "…", "format_version": 1,
 "design": {"name": "Assembly", "versionId": "urn:…?version=1", "version": 1,
            "children": [{"name": "Part", "versionId": "urn:…?version=2", "version": 2,
                          "file": "Part v2.f3d", "children": []}]},
 "files": ["Part v2.f3d"]}
```

#### Import and export > Import reports > Row statuses and the verdict

- Each row (an item of `items`, the replay's `bodies` against the
  file's, an `.ipt` part's `imported` and `skipped` bodies, an assembly's
  `files`, an IFC file's `products`, a SolidCraft design's `features` and
  `joints`, a building project's `import.levels`, a drawing's or a `.3dm`
  model's `components`) gets `row_status` (`ok`, `warning`, `error`) and
  `row_status_message`, what it means in plain words ("came in fully
  parametric", "came in as a fixed body: its history could not be
  replayed", "matches the file's body (volume +0.0002 %)").

#### Import and export > FreeCAD import (.FCStd) > The FreeCAD import's result

The result: `file`, `design` (the document's label), `items` (objects),
`bodies`, `counts` (objects per outcome: `body`, `component`,
`occurrence`, `parametric`, `partial`, `fallback`, `included`,
`skipped`) and `report`:

- `components`, `occurrences`, `files` and `missing_files` (linked
  documents), `stale`, `warnings`;

### Import and export > .iam import

`{"cmd": "import_iam", "path": "assembly.iam", …}` (also `import_ipt` with
an `.iam` file; C++ `Document::command`, or `Document::import_iam(path,
json)` for the report alone) imports an `.iam` assembly (stage 4;
`core/ffi-imports/src/iam_import.rs`, the reader is
[core/ipt](../../../ipt/README.md#assemblies)):

- Referenced files are taken from `files` when a file is chosen for them
  (a chosen file that is not there is warned of and the search goes on),
  else found as saved, else relative to the assembly as it was when saved
  (the saved paths of both), else by the saved path's tail under the
  assembly's folder and the folders above it, else by name in the
  assembly's folder tree, then in the `search_paths` folders in order
  (with their subfolders; among several files of one name the one that
  is the referenced document, in whichever folder, else the first
  folder's whose path ends most like the saved one, of equals the one in
  the fewest folders). A part found by name
  is checked to be the referenced document: its own file list names the
  version id the occurrence stores (`identity`). A file not found is an
  empty component with the occurrences placed, marked with the saved path
  (`Document::set_component_missing_file`; the `components` query's
  `missing_file`, kept by the design file) for Locate Missing File
  ([Missing files of an .iam import](#missing-files-of-an-iam-import)),
  and the report names it. A mirrored or scaled copy of a missing file is
  not marked.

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

### Import and export > .dwg import

- **Options:** `text` (the report as text), `report_path`, `expect` (data
  sheet values checked: `length_mm` the side of the bodies' box nearest
  to it, `chord_distance_mm` with `tube_diameter_mm` the nearest of the
  other sides, `tube_diameter_mm` and `tube_wall_mm` cylindrical faces of
  the outer and inner diameter, `mass_kg` the solids' volume times
  `density_kg_m3` (2700), `volume_mm3` the solids' volume, `solids`,
  `components`). Besides these, the checks are that every body built and
  is valid, every 3D entity was taken, a drawing with 3D entities gave
  bodies, and the bodies lie within the drawing's extents (when it has
  them: extents never computed are stored empty).

- **Report** (`report`): `version`, `units`, `drawing_units`, `unit_mm`,
  `units_assumed`, `extents` (`$EXTMIN`/`$EXTMAX`, mm), `bounds` (every
  placed body's box), `entities` and `taken` (by type), `left_out` (`type`,
  `count`, `why`: 2D entities, wires, entities without B-rep data, ...),
  `paper_space`, `objects`, `objects_failed`, `components` (`name`,
  `bodies`, `occurrences`, `placed` in all), `copied_inserts`, `bodies`,
  `solids`, `meshes`, `valid`, `hidden_bodies` and
  `hidden_occurrences` (hidden on their own, not by what they are in),
  `solid_volume` (mm³, every placement),
  `cylinder_diameters`, `not_built`, `records` (each B-rep record's form:
  text, binary or binary from the data storage, and ASM version),
  `checks` (every body built and valid, the bounds within the extents,
  the `expect` values) and `pass`, `warnings`. The command's result:
  `file`, `bodies`, `components`, `report`.

### Import and export > .3dm import

- **Report** (`report`): `format` (`3dm`), `version` (the archive's: 50,
  60, 70, 80), `application`, `units` (the document's, when set),
  `file_units`, `unit_mm`, `units_assumed`, `tolerance` (the model's
  absolute tolerance, its units), `layers`, `objects` and `taken` (by
  kind), `left_out` (`type`, `count`, `why`, `design`), `components`
  (`name`, `bodies`, `occurrences`, `placed`, `component`),
  `copied_instances`, `bodies`, `solids`, `meshes`, `valid`,
  `solid_volume` (mm³, each body once), `render_mesh_fallbacks`,
  `not_built` (`source`, `error`, and for agents `object`: the object's
  index in the file; a SubD whose net makes no cage, or whose Form fails,
  is one), `forms` (each SubD's Form: `name`, `uid`, `source`, `object`,
  `component`, the cage's `vertices`, `faces`, `creases`, `corners`,
  `closed`, `built`), `checks` (every body built and valid, every solid,
  surface and mesh taken) and `pass`, `warnings`, `warning_details`,
  `notices`. The command's result: `file`, `bodies`, `components`,
  `notices`, `report`.

### Import and export > glTF import

- **Result:** as a STEP assembly's (`structure` `components`,
  `components`, `occurrences`; the bodies outside components first in
  `bodies`), or one base feature's when the file has no node with
  children. `warnings` say in words what is not taken: animations,
  skins, morph targets, points and lines, compressed meshes, sparse
  accessors, images other than PNG and JPEG, images of a material
  without a base colour image, extensions the reader does not read (`the
  file's extension KHR_lights_punctual is not read`), scenes other than
  the default one, a textured mesh without texture coordinates or with
  ones that cannot be read (`a textured mesh has no texture coordinates:
  its texture is projected as MitCad projects textures`), nodes that
  scale or mirror. One undo step (`Import robot.glb`); nothing stays of a
  failed import. A file without triangles is refused (`robot.glb has no
  triangles to import: points and lines are left out: MitCad imports
  triangles`); a damaged one with words (`robot.glb: the glTF binary file
  is damaged`), its detail (offsets, indexes) in the log (`import: glTF:
  …`).

### Import and export > .serp import

- **Result:** as a STEP assembly's (`structure` `components`,
  `components`, `occurrences`; the design's bodies first in `bodies`)
  when the file has a placed block, else one base feature's; `warnings`
  as above. One undo step (`Import vase.serp`); nothing stays of a failed
  import.

### Import and export > 3MF import

- **Result:** as a STEP assembly's (`structure` `components`,
  `components`, `occurrences`; the bodies outside components first in
  `bodies`) when a part is placed more than once, else one base
  feature's; `warnings` as above. One undo step (`Import plate.3mf`);
  nothing stays of a failed import.

## XT import

- **Report** (`report`): `file`, `format` (`xt`), `form` (`text`,
  `binary`), `modeller_version`, `schema`, `transmit` (`part`,
  `partition`), `assembly`, `nodes`, `bodies` (as the `.sldprt` part's,
  with `colour`, `coloured_faces` and, in an assembly, `component`),
  `components` (`name`, `kind`: `part` or `assembly`, `component`,
  `occurrences`), `occurrences` (`name`, `component`, `parent`,
  `instance_name`, `rows`: the placement in mm), `sub_assemblies`,
  `bounds`, `checks`, `pass`, `warnings` (each body's geometry not read
  as `<body>: not read: <what>`, a body not built or not valid, an
  instance not placed), `items`, `outcomes`, `notices`, `seconds`. The
  command's result: `file`, `format`, `notices`, `report`.

## Circuit boards

| Command | Fields | Result |
|---|---|---|
| `insert_board` | `path` (a `.kicad_pcb` file), `holes` (`all`, the default: every pad's and via's hole; `mounting`: the holes without copper and those of mounting hole footprints; `none`), `copper` (default false: the outer copper as thin bodies), `silkscreen` (default false: the silkscreen and the solder mask's artwork as thin bodies), `stand_ins` (default true: a stand-in for each footprint without a 3D model that can be read), `bom_excluded` (default false: the footprints left out of the bill of materials, with their models; both: [Board stand-ins and the BOM](#board-stand-ins-and-the-bom)), `transform`, `name` (the file's name by default), `base` (the folder of a relative path; the design file's), `model_folders` (only 3D models inside these folders are read: an agent's connection; left out: wherever they are) | `component`, `occurrence`, `name`, `bodies` (the board's own), `components` (`component`, `occurrence`, `name` of each footprint's), `boxes` (how many footprints a stand-in stands for), `holes` (drilled), `options` (`holes`, `copper`, `silkscreen`, `stand_ins`, `bom_excluded`), `messages` (a line for each footprint without a 3D model that could be read, and for what else did not come in as the file has it), `layers_left_out` (the keys of the layers that could not be built: `copper_top`, `copper_bottom`, `silkscreen_top`, `silkscreen_bottom`, `mask_top`, `mask_bottom`; empty when all were built). One undo step, `Insert <file>` (`Insert controller.kicad_pcb`); undo takes the board and its components out again |
| `set_board_options` | `component` (a linked board: uid or name), and what changes: `holes`, `copper`, `silkscreen`, `stand_ins`, `bom_excluded` (each left out stays as it is); `base` (as `update_link`'s) | `component`, `changed` (false: read with these options already, no undo step), `options`, `messages`, `layers_left_out` (the keys of the board's layers left out, as `insert_board` gives them; empty when none). Reads the board again with the options in one undo step, `Board Options of <name>`. Refused: a component that is not a linked board (`<name> is not a linked circuit board; only a board inserted from its file has board options`); a design not saved yet, whose board's file is followed from the design's folder as `update_link` follows it (`the design is not saved yet, so the link is not followed; save the design, then Update Link`); a board whose file cannot be taken (the line saying why) |

The `components` query gives a linked board's options as `board`
(`{"holes": "all", "copper": false, "silkscreen": true, "stand_ins":
true, "bom_excluded": false}`; absent for other components). A linked
board read again by `update_link` or `update_links` lists its layers left
out as [Linked boards read
again](linked-designs.md#linked-boards-layers-left-out)
says.

### Circuit boards > Board footprints and their 3D models

**Which footprints come in.** Each footprint that is a part of the bill
of materials (not a board-only one, not left out of the list: mounting
holes and logos are not) is a component named by its reference (`R1`).
With `bom_excluded` the footprints left out of the bill of materials come
in too ([Board stand-ins and the
BOM](#board-stand-ins-and-the-bom)). A footprint that
is only artwork, one that draws on the layers read (the outline, the
outer copper, silkscreen or solder mask; its shown texts count) and has
no pads, no 3D model and no courtyard (a logo drawn on the solder mask),
makes no component, even when it is a part of the bill of materials, and
no line says it has no body; its artwork comes in with its layer's body.
The answer's `components` and `boxes` count only the components made.

### Circuit boards > Board stand-ins and the BOM

Two options of a linked board, so that it shows the clearance its parts
take in an enclosure. `insert_board` and `set_board_options` take them,
the `board_options` query and the `components` query's `board` give
them, and the link keeps them (`BoardLink`):

| Field | Default | What it does |
|---|---|---|
| `stand_ins` | true | A footprint of the bill of materials without a 3D model that can be read has a stand-in 1 mm high of its outline. false: it does not come in (no component), a line saying so: `H1: it has no 3D model, and stand-ins are off, so it does not come in`. |
| `bom_excluded` | false | The footprints left out of the bill of materials (`exclude_from_bom`, not `board_only`) come in too, with their 3D models; their component's `Bill of Materials / BOM Structure` is `Reference` (source `pcb`), so no quantity counts them. One whose model cannot be read stays out, stand-ins on or not: `C2: its 3D model's file is not found, so this part left out of the bill of materials does not come in`. Footprints only of the board (logos, fiducials) never come in. |

### Circuit boards > Board links, reading again and Board Options

Tests: `core.model.links` (`board_link_tests.rs`: the `components`
query's `board`), `tools/ui-board-import-test.sh`,
`app.ui-windows-board-import` and `app.ui-macos-board-import` (Board
Options… on the board's Browser row).

## Print service check

| Query | Result |
|---|---|
| `print_service_check` | Optional `bodies` (uids) and `components` (uids or names, or `{"component", "occurrence"}`, as the `properties` query takes them: a component's bodies with its sub-components'); every body of the design when both are left out. Answers `printable` and `not_printable` (body uids), `bodies` (one per body: `body`, `name`, `component` and `component_name` (none for the root's), `printable`, and `places`, one per occurrence path that places it: `path` (`O1/O4`, none for the root's), `path_name`, `printable`, and for a place that is not printable `component`, `component_name` and `library` of the part that forbids it and its `message`), `parts` (each non-printable part's placement once: `component`, `component_name`, `occurrence` (its path by names), `library`, `designation`, `license`, `message`), `components` (those asked for) and `message` |

### BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_place` | `part` (`{"library", "url", "rev", "component", "config", "parameters"}`, or `{"source": "S1", "config", "parameters"}` to reuse a source, or `{"section": {"sketch", "region"}}`, a sketch's closed region as the section, [A sketch's region as a profile's section](#a-sketchs-region-as-a-profiles-section); `part.parameters`, {option: expression}, beside `part.config`: the command's own `parameters` win for a name in both, and the cut length is `length`'s; an option of a closed table in either chooses its row as `config` does, and values no row has together are refused), `at` (below: where it goes; `at.place` `parallel`: [Profiles in parallel](#profiles-in-parallel)), `rotate` (an angle: 0, 90, 180 or 270 deg on a part's side or end, any angle on a plane or a face; a number is radians), `flip` (true: the other end first), `length` (a value, or `{"bind": {"occurrence", "geometry"}, "mode": "face"/"centre"/"through", "add"}`, or to a picked face `{"mode": "to_face", "face": {"occurrence", "geometry"}, "offset"}`, [Length to a face](#length-to-a-face), or `{"match": "target"}` in parallel; left out: the source's default), `mitre` (`{"angle", "cut": "new"/"existing"/"shared"/"none"}`; left out: none on a square corner, `shared` on a corner at another angle at offset 0; every cut keeps the lengths as long points and a shared one makes the outer corners meet; *Mitres* below), `tilt` (on a side: an angle from -80 to 80 deg, positive towards the target's end B; *Tilt* below), `parameters` (other source parameters), `name`, `limits` (a part that slides on another, a carriage on its rail: `{"min", "max"}`, lengths from the target's end A to the part's frame, each left out or null for its default; refused for another part; [Drags and travel limits](#drags-and-travel-limits)), `to` and `lie` (a member by two points, [Members by two points](#members-by-two-points)), `along` (a member along an edge, [Members along an edge](#members-along-an-edge)), `lines` (a member along each sketch line, [Along sketch lines](#along-sketch-lines)), `spacing` (a set of members, with `spacing.fastener` and `spacing.fastener_count`: [Spacing sets](#spacing-sets), [BUILD: choosing and swapping fasteners](#build-choosing-and-swapping-fasteners)), `grade` (a member's own grade, [Lists](#lists)), `connection` and `both_ends` (how it is joined to the profile it meets, [Connections](#connections)) | `component`, `occurrence`, `name`, `features` (everything it added), `joint`, `bound`, `adds`, `warnings`, `part` and `mounts` (its derived part and that part's mount frames), `axis` and for a lying part `lifted` and `note` ([What a placing answers of the part](#what-a-placing-answers-of-the-part)), `place` (`side`, `end`, `frame`, `geometry`, `grounded`, `points`, `edge` or `lines`); a set adds `set`, `count` and `fasteners`, sketch lines `members`, `count` and `frame` ([A frame along sketch lines](#a-frame-along-sketch-lines)); undo step `Place <designation>` (a set's `Place <designation> x<count>`, sketch lines' `Place <part> along sketch lines: <n>`) |
| `build_edit` | `part` with `component` or `components` (placed profiles made from another part, [Another part for placed profiles](#another-part-for-placed-profiles)); or `component`, and any of `at.offset`, `at.from` (on a side or a rail: `a`, `b` or `middle`, on a side `gap`; an offset alone is from the part's reference, a `from` alone keeps the part where it is and recomputes its offset; on a plane or a face `at.offset` is off it along its normal as `build_place` takes it, a bound length's ray moving with it, and a `from` is refused), `at.across` (in parallel, [Profiles in parallel](#profiles-in-parallel)), `rotate` (quarter turns on a side or an end, any angle on a plane or a face), `flip` (true or false: which end meets; a slot connector: its legs swapped, [A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)), `slot` (a slot connector's slot, on its own with `flip`), `fasteners` (a connector's, on its own: [A connector's fasteners off and on](#a-connectors-fasteners-off-and-on)), `length` (a value detaches, a `bind` binds, `{"match": "target"}` in parallel), `ends` (`{"a": {"angle", "tilt"}, "b": ...}`; null squares an end; the length stays the long point), `tilt` (a part on a side: its tilt again, its ends recut; 0 squares it), `config`, `parameters` (an option of a closed table chooses its row as `config` does: the part's own values that go with the row it leaves are the new row's), `machining` (`[{"end": "a"/"b", "hole": {"diameter", "depth", "thread"}}]`: the part's own end machining, not a connector's; it replaces the whole list, an empty list takes it away), `shared_mitre` (`a` or `b`, on its own: the shared miter with the end this end meets, *Ends that meet* below), `limits` (a part that slides on another: its travel limits again, as `build_place` takes them, each left out or null for its default; an offset outside the limits is refused), `joint` (`{"end", "condition", "through"}`, on its own: the condition of the joint an end of a profile along a sketch line is in, [Joint conditions](#joint-conditions)), `to`, `at.point` and `lie` (a member by two points, placed anew from them, [Members by two points](#members-by-two-points)), `along` and `lie` (a member along an edge or a sketch line, [Members along an edge](#members-along-an-edge), [Along sketch lines](#along-sketch-lines)), `spacing` (a whole set laid out anew, [Spacing sets](#spacing-sets)), `frame` (a whole timber frame laid out anew, [BUILD: timber frames](#build-timber-frames)), `set`, `part` and `corners` (every member of a frame along sketch lines at once, `corners` every joint of it treated anew; another part for a member along a sketch line or an edge, [A frame along sketch lines](#a-frame-along-sketch-lines)), `connection` (with `set`: how every joint of such a frame is joined, null for none, [Connections](#connections)), `cuts` (`"refit"`: its joinery cut anew, [Joinery](#joinery)), `grade` (text; null clears), `grain` (a panel's: `width`, `height` or null, [Panels in the cut list and wood grain](#panels-in-the-cut-list-and-wood-grain)), `edge_banding` (a panel's, [A panel's grain in the view and edge banding](#a-panels-grain-in-the-view-and-edge-banding)) | `changed` (`offset`, `from`, `rotate`, `flip`, `slot`, `fasteners`, `detached`, `length`, `bound`, `tilt`, `ends`, `config`, `parameters`, `machining`, `limits`, `grain`, `along`, `lie`, `across`, `spacing`, `frame`; a shared miter: `ends`, `length`, `moved`; a joint's condition: `joint`, `along`, `ends`); a set's edit adds `set` and `count`, a frame's answers as `build_frame`, a frame along sketch lines' adds `frame` and, when its `corners` could not make a joint as asked, `warnings` ([A frame along sketch lines](#a-frame-along-sketch-lines)); undo step `Edit <name>`, a shared miter's `Shared miter of <name> and <name>`, a joint's `Joint of <name> and <name>: <condition>`; a part's automatic name follows its new designation in the same step ([A part's automatic name](#a-parts-automatic-name)) |
| `build_connect` | `junction` (an id from `build_junctions`), `part` (as `build_place`'s), `fasteners` (default true), `machining` (default true), `name`; a slot connector's `flip` and `slot` ([A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)); a wood fastener's `count` ([Wood fasteners](#wood-fasteners)); an outer connector's `side` and, for a post base instead of `junction`, `end` ([Brackets, hangers and post bases](#brackets-hangers-and-post-bases)); `joint` instead of `part` ([Joinery](#joinery)); `connection` instead of `part`, `junctions`, `replace` and `disconnect` ([Connections](#connections)) | `component`, `occurrence`, `part`, `mounts`, `adds`, `warnings` (a fastener that cannot be read is left out with a warning); fasteners that still touch each other: `clashes` ([Connector fasteners kept clear](#connector-fasteners-kept-clear)); with `slot` `each` also `members` and `count`; with `joint` `component` null, `features` and `cuts`; undo step `Connect <designation>` (joinery's `Connect <kind>`) |
| `build_panel` | `at` (`{"occurrence", "geometry", "point"}`: a face or a slot frame of one of the frame's profiles, *Panels* below; a member's face for a sheet), `part`, `thickness` (for a part whose thickness is a parameter), `parameters`, `name`, `faces` (a sheet's further faces, [Sheets on a face](#sheets-on-a-face)) | `component`, `occurrence`, `part`, `mounts`, `bound`, `fits` (false, with `reason`, when a fixed-width sheet is too narrow or too wide), `adds` (the clamps of a surface panel); undo step `Place <designation>` |
| `build_remove` | `component`, `set` (true: every member of its spacing set, timber frame or frame along sketch lines, [A frame along sketch lines](#a-frame-along-sketch-lines), with their fasteners) | `removed`: `components` (it and what it `adds`), `features` (its bound lengths, its holes in other parts, and what depends on them), `detached` (the bound lengths of other parts that end on it or start from it, detached first, so those parts keep their lengths) and `freed` (the parts placed on it, not grounded, that stay where they are, freed of it: their joint to it goes, they keep their pose as a part placed without a joint, their bound lengths to it become typed lengths as `detached` says); the joints of what goes, also those of a part joined to it from outside (a shaft through its hole), go, and what they placed stays where it is, with what is joined to it, a move of it on the timeline taken into account; `notices`: one information per freed part in words ("<part> stays where it was, no longer placed on <removed>.", its occurrence its place) and the cut-scope exclusions it dropped; the ends of profiles along sketch lines whose joints met a removed one's line are left square, one information each ([Joint conditions](#joint-conditions)); the cuts `with` it go out of the other members ([Joinery](#joinery)); an inward end cap removed alone gives its member its length back ([End caps](#end-caps)); undo step `Remove <name>`, which brings all back |
| `build_upgrade` | | `upgraded` (the connectors and fasteners placed again) and `count`: the slot connectors and their fasteners that the first placing rule placed (records without `rule: 2`), placed by the current one (*Where a connector goes* below), and the fasteners of the current rule held by a mount frame the wrong way round, set right; undo step `Place connectors by the current rule`, none when nothing changes. Then the fasteners of a connector of the current rule that sit on a face frame its source lists hole frames for go into the holes ([A connector's fasteners in its holes](#a-connectors-fasteners-in-its-holes); undo step `Put connectors' fasteners in their holes`). The application and `mitcad-cli` run it when they open a design; a refusal leaves the design as loaded, with a warning |

### BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_preview` | `build_place`'s, `build_panel`'s or `build_connect`'s fields; a frame's with `frame` | what the command would do, without changing anything. A placing: `frame` (the new part's own axes at its end A, z running from A to B), `axis`, `lifted` and `note` ([What a placing answers of the part](#what-a-placing-answers-of-the-part)), `place` (`side`, `end`, `frame`, `geometry`, `grounded`, `points`, `edge`, `lines` or `parallel`, as `auto` decided), `length` (`value`: the length given, else what the part's ray gives in `mode`, else the source's default; `default`; `target`: what the ray meets first, `{occurrence, geometry}` with a frame of another BUILD part facing it, or the `bind` given, null when nothing; and `mode`), `ends` (`a`, `b`: `{angle, tilt}` or null; `target`: the target's end cut), `tilt` (radians), `snaps` (on a side: `{kind, offset, point}` for each place a click snaps to: `kind` `end_a`, `end_b`, `middle`, `gap`, `grid`, `inline` or `flush_face` (with `with`: `{component, occurrence, name}`, the profile it lines up with), `offset` the new part's near face from end A, `point` where its middle then stands on the slot, in the design), `side` (on a side: `{kind, from, offset, point, width, gap, with, across}`: the snap the click took (`end_a`, `end_b`, `middle`, `gap`, `grid`, `inline`, `flush_face`; `with` the profile of a line-up, else null), null between snaps, or `clamped` when the placement was kept within the target; the reference and the offset from it the click resolved to, or the typed ones, as `at.from` and `at.offset` take them; where the part stands; its width along the slot; `across`, how it stands across a side with several slots (`middle`, `slot`; null on a side with one slot); `foot`, where the part's frame meets the slot, a tilted part's foot long point, in the design; null elsewhere), `end` (on an end: `{zone, direction, turns, offset, mitre}`: `zone` `straight` or `edge` (what the click chose) or `given` (`at.direction`); `direction` the new part's axis in the host's coordinates; `turns` the four unit vectors square to the target in the host's coordinates, +x, +y, -x, -y of its end frame; `offset` a corner's offset, null when straight; `mitre` `{cut, angle}` the placement will use, the default resolved (`cut` `none`, `new`, `existing` or `shared`, `angle` in radians or null); null elsewhere), `closing` ([Frames of members](#frames-of-members)), `points` ([Members by two points](#members-by-two-points)), `spacing` ([Spacing sets](#spacing-sets)), `lines` ([Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `host` (as `build_host` answers), `designation`, `warnings`. A panel: `frame`, `fits`, `reason`, `width`, `height`, `bound`. A connector: `frame`, `junction`, `fasteners` (`{frame, at}`), `fastener_parts`, `machining` (`{component, at, point, diameter, depth, thread}`), and a slot connector's `flip`, `flipped`, `flips`, `slot`, `slots`, `slot_frame`, `leans` and `frames` ([A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)); wood fasteners' `size` ([Wood fasteners](#wood-fasteners)); joinery's `cuts` ([Joinery](#joinery)). A frame: [BUILD: timber frames](#build-timber-frames), *Preview*. All: `body` (`"see analysis_shape"`) and `problems` (the refusal the command would give, then nothing else) |
| `build_parts` | | `parts`: for each BUILD component, `component`, `name`, `role`, `source`, `part`, `joint`, `designation`, `supplier`, `part_number`, `config`, `length`, `ends`, `bound` (`{feature, parameter, to: {occurrence, geometry}, mode, add}`, `add` the value in mm, a length to a face's offset; or null), `flip`, `rotate`, `tilt` (radians, 0 square), `machining` (its own, as `build_edit` takes it), `added_by`, `adds`, `junction`, `from` (a part on a side or a rail: `a`, `b`, `middle` or `gap`, else null), `gap` (from `gap`: the two profiles it is centred between, `[a, b]`, null for an end; else null), `offset` (a part on a side or a rail: its offset from `from` in mm, as `build_edit`'s `at.offset` takes it; a part that slides with no `from` recorded, a bearing on a shaft: from end A; a part on a plane or a face: its offset along the normal; else null), `from_ends` (a part whose `from` is set: `{a, b}`, where the axis of the part it is on meets its end A and its end B, in the design, `b` null when that has no length; else null), `ground` (true for a part on a plane or a face), `slides` (true for a part that slides on another by its joint, a carriage on its rail), `limits` (such a part on a part cut to length: `{min, max, default_min, default_max}` in mm from the target's end A to the part's frame, `min` and `max` the joint's, null when its joint has none; else null); and by what the part is: `along` ([Members along an edge](#members-along-an-edge), [Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `kind`, `grade`, `set`, `spacing`, `cuts` and `board` ([Lists](#lists)), `seating` ([Wood fasteners](#wood-fasteners)), `frame`, `member`, `framing` and `frame_component` ([BUILD: timber frames](#build-timber-frames)), `frame_name` and `frame_kind` ([A frame along sketch lines](#a-frame-along-sketch-lines)), `end_cap`, `end_caps`, `cut_back` and `slotted` ([End caps](#end-caps)), `trims` ([Ends trimmed to a face](#ends-trimmed-to-a-face)), `grain` ([Panels in the cut list and wood grain](#panels-in-the-cut-list-and-wood-grain)), `edge_banding` ([A panel's grain in the view and edge banding](#a-panels-grain-in-the-view-and-edge-banding)), `section` (`{sketch, region}` for a profile whose section is a sketch's region, else null, [A sketch's region as a profile's section](#a-sketchs-region-as-a-profiles-section)) |
| `build_junctions` | `components` (optional: only the junctions of these) | `junctions`: `id` (`<a's component>:<a's at>\|<b's component>:<b's at>`, stable while the two parts and their meeting stay), `kind` (`L`, `T`, `cross`, `inline`), `a` and `b` (`component`, `occurrence`, `at` (`end_a`, `end_b`, the slot frame, or `side` on a closed side), `frame` (the part's own axes at its end A), `at_frame` (the `at` frame)), `angle` (between the axes), `systems` (`B8/30`), `space` (the free room in the inner corner: `{"x", "y", "z"}`: along a, along b to its farther end, across), `connectors` (components already there), `connection` (what connects them, or null) and `alike` ([Connections](#connections)), `wood` (two timber members, [Lists](#lists)); *How junctions are found* below |
| `build_end_meets` | `component` (optional: the ends it meets of this part only), `meets` (false: where the ends are only, none met; default true) | `ends`: each end of a profile cut to length: `component`, `occurrence`, `end` (`a`, `b`), `point` (where its axis ends), `out` (its axis out of the part), `leans` (`x`, `-x`, `y`, `-y`: where each tilt leans the cut's outward normal), `meets` (null, or the end it meets in a corner: `component`, `occurrence`, `end`, `angle` (each end's cut, half the corner), `lengthen` and `other_lengthen` (how far each end moves out for the outer corners to meet, negative in), `tilt` and `other_tilt` (the shared miter's, each leaning towards the other part), `away`, `across` (this end's other tilts: away from the other part, across the corner one way and the other), `problem` (why `shared_mitre` would be refused, in words, else null)), `why` (why it meets none, in words), `joint` (null, or the joint it is in: `kind` (`L` or `T`), `component` (the other profile), `end` (an L's other end, a T's null), `condition` (`mitre`, `butt`, `square`, `near_side`, `far_side`), `through` (a butt's profile that runs through, else null), `problem` (why the condition cannot be kept and changed, in words, else null), `warning` (stored member sections that are out of date, in words, else null); *Joint conditions*); `near` (the gap still taken, mm). *Ends that meet* |
| `build_cut_list` | `kerf` (optional, default 3 mm), `allowance`, `prices` and `welds` ([The cut list](#the-cut-list)) | `rows`, one per group of identical results (source, row, length, ends, machining and own features the same): `source`, `designation`, `supplier`, `part_number`, `config`, `length` (the part's length, its long point: the body's length on the long side of its angled ends), `ends` (`a`, `b`: `{angle, tilt}` or null), `machining` (`{at, diameter, depth, thread, connector}`: holes from connectors, and the part's own, `connector` null; a hole's `place` and `own`, [Connections](#connections)), `codes` (how the ends are ordered with their holes, [Connections](#connections)), `features` (how many own features the part has: holes, cuts), `quantity`, `mass` (each, kg; a section of a typed size: the value of its build block's `area_parameter`, the source's parameter of its area in the part's combination, times the density and the length), `components`, and for a section of a typed size, or a part of a source with text options ([Text options of a placed part](#text-options-of-a-placed-part)), `size` (its options' values but the length, `B 76.2, T 4.8`: its rows and stock apart from its source's other sizes). `stock`: per source and row (and typed size, whose `designation` is the source's name with its `size` in parentheses), cut from its longest stock length, `{"source", "designation", "stock_length", "pieces": [lengths in cutting order], "bars" (where each stock piece's cuts end in `pieces`), "needed", "offcut", "too_long"}`, longest pieces first into the first stock piece they fit (a kerf after each). `kerf`. `sheets` and `sheet_totals` (the panels), `plates` (end caps' plates), and with timber, profiled boards, `allowance`, `prices` or `welds` the fields of [The cut list](#the-cut-list). `other`: the parts list's rows of everything not in `rows`, `sheets` or `plates`. `left_out`: each profile or panel it cannot list, empty when it lists them all, `{component, reason}`, the reason in words ([The source of a Build part](#the-source-of-a-build-part)) |
| `build_host` | | the BUILD host (*Where parts go*): `component` (its uid), `name`, `path` (its first occurrence path from the root, uids joined by `/`, `""` for the root) and `active` (the active component); the app gives paths from it and points in its coordinates |

### BUILD: profile assemblies > End caps

- `build_cut_list` lists the plates apart, in `plates`: `designation`
  (`Plate 40 x 40 x 5`, a disc's `Plate D46.3 x 5`), `width`, `height`,
  `thickness`, `area` (mm²), `disc`, `material` (the members' species, if
  any), `quantity`, `mass` (each, kg, by the members' density),
  `components` and `members`; the caps are not among its `other` parts.
  The parts list (`parts_list`) gives each cap that designation, and the
  cap's body takes its member's material and look.

## BUILD: timber frames

**A frame is a component of its own**. `build_frame` makes
a component named after the frame (`Wall 1`, `Floor 1`, `Roof 1`; `Wall 1
(1)` when a component has that name) in the BUILD host, placed at the
host's origin, and makes the frame's members, their fasteners and the
fasteners' joints inside it: the host gets one component per frame, not
its members, and a frame's Joints are only its own. Joints between frames
(a fastener connected by hand at a junction of two frames' members) stay
in the host, the common parent. Everything that works on a frame takes
its component as well as any member: `build_edit` with `frame` (laid out
again inside the same component, renamed with the frame), `build_preview`
with `frame` and `component`, `build_remove` with `set` (the members,
their fasteners and the component when nothing else is left in it; the
answer's `components` lists the parts, not the component),
`joins` and a roof's `walls`. The definition's points (`start`, `end`,
`outline`, `direction`) are in the component's coordinates, the host's
until the component is moved: a frame moved as one (its occurrence
moved) is laid out again where it is, and the frames around it read it
there; a frame edit's points are in the component's coordinates too.
`build_parts` gives each member `frame_component`; the lead's record keeps
it with the definition (`framing.component`). **A frame without its
own component** (a lead whose `framing` has no `component`) keeps its
members flat in their host: laid out again (MODIFY Timber Frame, or as a
frame another one depends on) they stay in the host, their fasteners
there too; nothing is re-parented, so paths other parts' joints and
bound lengths name stay valid. `build_frame` always makes a frame's
component. **The cut list** goes by frame: a frame's members are grouped
only with members of the same frame, each row names its frame (`frame`,
null for parts in no frame), the rows of parts in no frame first, then
each frame's by name; the stock is worked out over all of them. Tests:
`core/model-tests/build-frames/src/frame_component_tests.rs`.

## Panels in the cut list and wood grain

| Field of a `sheets` row | Value |
| --- | --- |
| `source`, `designation`, `supplier`, `part_number`, `config` | as a cut row's |
| `width`, `height`, `thickness` | mm: the panel's box along its design's x, y and z, so its size as cut, the parts in its joints included (a panel grown into a dado or with a tongue, [Panel joints](#panel-joints)) |
| `grain` | `width` or `height`: which way the grain runs; the part's own (`build_edit`'s `grain`), else along its longer side (its width on a tie) |
| `grain_set` | whether the grain is the part's own |
| `material` | `{species, product}` of its source's material |
| `machining` | its joinery as the cut rows' machining: `{kind, size, with, depth}` of the dados, rabbets and grooves cut into it and a tongue's shoulders (`tongue`) |
| `quantity`, `components` | as a cut row's |
| `area` | m², width × height over the quantity |
| `volume` | m³, width × height × thickness over the quantity |
| `board_feet` | the volume in board feet (144 cubic inches each, 423.776 per m³) |
| `mass` | each, kg: the material's density × its volume; null without a density |

## Panelize

- `result`: `bodies` (default) or `components`. With `components` the
  document adds a `component_from_bodies` feature right after the
  Panelize for each panel, in the same undo step: each panel moves into a
  component of its own, placed where it is. An edit keeps those in step
  (new faces get one, faces gone and a change to `bodies` remove them; a
  component that has features, occurrences or drawings of its own
  refuses that: `Left has features, occurrences or drawings of its own;
  delete them first, or keep Result Components`). They use the panels, so
  the Panelize is deleted with its dependents.

- Materials: when the Panelize is added or edited, each panel without
  looks of its own takes the body's material and appearance (those of the
  body it was split from when it is a piece without its own; with
  `components` also the default material of the body's component, which
  its own component would not give it).

### A sketch's region as a profile's section > Connector fasteners kept clear

The `build_clashes` query tells which fasteners touch as they stand, for
example after several commands. `components` (optional) names connectors or
fasteners of theirs, left out every connector of the design. It answers
`clashes`, `warnings` and `notices` as above, all three empty without a
clash; a pair of two connectors is listed once.

## Piping

- `build_piping_choices` with the fields of `build_piping`, or with
  `occurrence` and those of `build_piping_edit`: what can be chosen and
  what the choices come to; nothing changes and no library's design is
  read for it but the one placed on an ordinary body. `materials`;
  `joints` and `shapes` (`{"name", "possible"}`); `other_ends` (both, or
  empty when there is nothing to choose); `sizes`; `components`,
  `suppliers`, `standards` (a choice when there are several); `options`
  (`{"name", "values", "value"}`, in the order of the component's table,
  without those whose value follows from the others, such as the insertion
  depth of a reducer's small end); `connected_ends`; `choice` (the choices
  now, its `options` those given that hold) and `moved` (those that were not
  possible, `options` among them); a `component` in `by_hand` that does not
  fit the picked end stays in `choice` and is the first of `components`,
  before those that fit, with `picked` null and the reason in `problem` (one
  that is not in `by_hand` gives way to one that fits, as the panel goes on
  from end to end; one that other choices exclude is in `moved` and no
  longer in `by_hand`); `rotate` (`value`, its
  `step` and `fine` step, and `base`, where 0 is from the target's x axis
  about its z, radians); `depth` (`kind`: `gap`,
  `insertion_depth`, `root_gap`, `gasket`; `default`, `value`); `length`
  (`min`, `max`, `value`, `run`: it has a `to`, `from`: where along the
  target's z it counts from, and laid to an end that may be aside `aside`, mm
  off the axis, and `angles`, in its two joints); `allowed_angle` (`value` and
  `default`, for a pipe on a target); `modeled_threads` (on or off; null for a
  component without threads to model); `picked` (the component: `library`, `url`,
  `rev`, `component`, `name`, `access`, `config`, `shape`, `material`,
  `connected_end`, `options`: the values of all its options, `offered`: the
  version of its library that MitCad Cloud
  offers while the library is not on this computer, which
  `community_library_fetch` gets before it can be placed); `target` (`kind`: `end`, `round`, `flat`; an end as
  `build_piping_ends` gives it); `at` (the target's frame in the design);
  `insert` (the component as `mount_preview` and `insert_component` take
  it: `library`, `parameters`, `mount`; null when its library is not here);
  `problem` (why it cannot be placed, in words) and `notes`
  (`{"level", "message"}`: walls that differ as `warning`, a taper `R`
  thread in a parallel `G` one, which needs sealant, as `info`; only
  the warnings come in the `warnings` of the placing).

## Connections

- **`build_junctions`** adds `connection` to each junction: null, or
  `library`, `url`, `rev`, `id`, `name`, `mounted`, `mountable`, `flip`,
  `connector` (true: a connector component) and `components`. `alike` is the
  same text for the junctions of one kind between profiles of the same two
  systems, which *All Similar Junctions* connects together.

## Another part for placed profiles

`build_edit` with `part` makes placed profiles from another library part in
their places, one (`component`) or several at once (`components`), whatever
way they were placed:

```json
{"cmd": "build_edit", "components": ["C2", "C3"],
 "part": {"library": "example-profiles", "component": "p20x20-b6"}}
{"cmd": "build_edit", "component": "C4", "part": {"source": "S2"}, "parameters": {"finish": "\"black\""}}
```

- **Fields.** `part` is as `build_place`'s. `components` stands beside
  `component`, never with it, and takes `part`, `config` and `parameters`
  for all of them (without `part`: another row or other values of the parts
  they are made from). Any other field goes on one `component`; there it is
  edited after the part, in the same step.

- **All or nothing**, in one undo step (`Edit <name>`, or `Edit <n>
  components`). The order of `components` makes no difference. A member of
  a [spacing set](#spacing-sets) brings the whole set along, with a warning.

- **What changes.** Profiles cut to length: the first one (at a point, on a
  plane or a face), on a side, on an end straight or at a corner, by two
  points, in parallel, in a spacing set, along an edge or a sketch line.

- **What stays.** The components, their occurrences, their places in the
  timeline and their joints with their offsets, `from`, `rotate`, `flip`,
  `tilt` and `limits`; end cuts and shared miters, joint conditions,
  machining, end caps, `grade`; the length with the parameter or the
  expression that drives it; the component's own properties and a name you
  gave. An automatic name follows the new designation. The other options
  start from the new part's defaults, then take `parameters`.

- **Another section.** Each profile is seated again as it stood: flush with
  an end stays flush, on the middle stays on the middle, a corner closes at
  its outer corner, a lying profile rests on its plane, a bound length ends
  at the new side, and a panel fills the opening. A member by two points
  whose length its points gave is cut back again to the members it runs
  between, also when only those change; its points go with the face it lies
  on. A length typed for it, or given in the command, stays. When the new
  part is not cut to the points' distance, or nothing is left between the
  members, the change is refused as placing it would be. A free one moved
  off its points since stays where it is, with its length.

- **What named the old profile's geometry follows** (joints, bound lengths,
  connectors, panels, mounted components, sketches, holes, cuts, ...): a
  mount frame by its name, as Replace Component pairs them ([How mount
  frames are paired](linked-designs.md#how-mount-frames-are-paired)), else
  by its side; a face by what it is in the section (its side, its slot and
  which of the slot's faces, a corner, an end), else by its place.

The answer:

| Field | |
|---|---|
| `changed` | `part`, `config`, `parameters`, and what the other fields changed |
| `components` | each component: `component`, `name`, `changed`, `warnings` (a length outside the new part's limits, an option its rules moved) |
| `unmatched` | what has no counterpart: `feature`, `name`, `field` (which of its references; `length` for a bound length that no longer ends on anything) and `reason`, in words. The feature stays and fails until it is given other geometry; it is never moved to another face unasked |
| `warnings` | about what is on the profiles: a connector, a fastener or a cap whose `build` block does not list the new part's system stays where it is and is named here |

Refused in words, with nothing changed: a member of a timber frame (its
parts are its `frame`'s), a part of another role or not cut to length, on
either side of the change, `component` and `components` together, neither
of them, and another field with `components`.

## Deleting Build operations

- `components`: occurrences. One goes as `delete_occurrence` takes it, a
  Build part as `build_remove` takes it, a mounted component with its mount,
  the own component of a frame along sketch lines with the frame. One inside
  another of them is left to it.

- `components`, `features`: everything gone after it, and `cam`, the nests,
  setups and operations that use one of the features.

## Copes

`build_end_meets` gives each end its `cope`, null when it comes to no
member: `components` (what it is or would be cut to), `coped`, `gap`,
`angle` (between the two, radians) and `problem` (why it cannot be coped,
in words, else null); its joint's `condition` is then `cope`.
`build_parts` gives a member its `copes` (`{"a", "b"}`: `feature`, `to`,
`gap`, `angle`). `build_cut_list` gives a coped member's row `coped`
(`{"a", "b"}`: the angles, radians) and as its `length` the one to saw:
the longest side.

## All welds of a frame

The answer: `welds` (`uid`, `kind`, `components`, `size`, `length`),
`count`, `group`, `welded` and `bolted` (how many pairs were left alone),
`left_out` (`components`, `names`, `reason`) and `warnings`. Nothing to
weld is refused in words. The query `build_frame_welds` with `input` (the
same fields) tells the same without changing the design, each weld with
its `lines` (points in the design's coordinates), and a refusal as
`problem`.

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

## Materials

What bodies are made of (`core/model-leaves/src/material.rs`,
`document/materials.rs`, `api/materials.rs`). A material is an object:

| Command | Fields | Result |
|---|---|---|
| `create_material` | `id` (the next free `custom<n>` when left out), `name` (`Material 1`, `Material 2`, ... when left out, never `New …`; a copy `<its source's name> (copy)`, `(copy 2)`, ..., a copy of a copy counted on from its source's name; free among the design's and the libraries' names), `density`, `appearance`, `appearances`, `filament`, `slicer`, `variants`, `class` (stored on the material, but `plastic` for `fdm_plastic` when the material has print settings, which make it an FDM plastic anyway; left out, a copy keeps its source's class and a new one is stored as worked out, see `library_items`; a new `wood` one without `appearance` or `appearances` gets the class's look, `wood_oak`), `sheet_process`, `based_on` (a material whose fields it starts from, by id, or a library's item `{library, id}`: Duplicate, with the appearances it carries; 1 g/cm³ and nothing else without it), `version`, `origin`, `machining`, `properties`, `reference`, `dataset` (an entry of the [material dataset](#material-properties); not with `based_on`), `library` (`user` or `project`: made as a new item file of that library, [Items where they live](printing.md#print-profiles)), `project` | `id`; undo step `Create Material Acme PETG` (with a library item's appearances, one step). With `library`: `id`, `library`, `version` (1), `path`, the file's undo step; `version` and `origin` refused |
| `edit_material` | `id`, and the fields that change: `name`, `density`, `appearance` (null: none), `appearances`, `filament` (its keys are set, a key with null removed), `slicer` (a slicer's own keys by slicer id, a key with null removed), `variants` (every variant, in the place of those it has), `variant` (one: `{"printer", "nozzle", "filament"}` sets its values, a key with null removed, and makes it when the material has none of that printer and nozzle; `{"printer", "nozzle", "remove": true}` removes it), `class`, `sheet_process` (null takes it away), `version`, `origin`, `machining`, `properties`, `reference`; `library`, `project` (that library's item: the change applied key by key on its newest version and the design's copies) | undo step `Edit Material Acme PETG` unless nothing changes; a built-in one is refused (`create_material` with `based_on`, or with its id, makes one the design can change); `dataset` is refused. With `library`: `version` (the library's new one; the old one when nothing changed), `path`, one undo step for the file and the design's copies; `version` and `origin` refused |
| `delete_material` | `id`; `library`, `project` (that library's item file) | `bodies` and `components` that named it: they use the built-in of the same id when the deleted one took its place, else none of their own; its hand-set purge volumes go with it ([Purge volumes](printing.md#purge-volumes)); undo step `Delete Material Acme PETG`. With `library`: `path` (removed), `kept` (the design's copies that stay, its own unsaved items from then on: those bodies or components use), `removed` (unused copies taken out); one undo step with the file |
| `set_component_material` | `component` (uid, `C0` the root, or name), `material` (an id, or null: none of its own), `appearance_id` (one of the material's appearances for the component's bodies without one of their own; left out: the material's default; refused without a material), `library` (`base`, `user`, `project`: `material` is that library's item), `project` | `{}`; undo step `Set Default Material of Arm` unless nothing changes; a library's item is copied in first (or the design's copy of it reused) in the same step |
| `set_body_material` | `uid`, `material` (a built-in id below or one of the design's materials; with `library` that library's item; null: none of its own), `appearance` (`replace`: the material's appearance becomes the body's; `keep`: the body keeps its own; left out: replace unless the body's appearance was set by hand), or `appearance_id` (instead of `appearance`, refused together: the appearance for the body, one the material offers or one that joins its list), `library` (`base`, `user`, `project`), `project`, or `expression` (a text: a material id, else the name of one material; [Bindings](core.md#bindings-values-from-expressions)) | `{}`; undo step `Set Material of Body1` (material, appearance and the material's grown list together; a library's item copied in, or the design's copy of it reused, in the same step); nothing recomputed; the body must exist at the marker |

| Query | Fields | Result |
|---|---|---|
| `materials` | | the built-in materials the design does not replace, in their order, then the design's: the fields above, `built_in`, `replaces_built_in` (a design's material with a built-in's id), `class` (its own or worked out, as in `library_items`), `class_fixed` (true when print settings make it an FDM plastic), `display_color` (its appearance's), `appearances` (every one it offers, its default first; the default alone without a list, none without an appearance), `bodies` (uids of bodies that name it), `components` (whose default it is) and `component_appearances` (`{"C2": "plastic_black"}`: the components that chose one of its appearances) |
| `body_material` | `body`, `occurrence` (the path that places it, `O1/O4` or names) | the material's fields and `source`: `body` (with `made_from`, the body whose material it is, when the body takes the material of the body it was made from), `component` (with `component`, whose default it is) or `default` (the built-in default's fields, steel, which stands for a density only: the body has no material; with `print_material`, `id` and `name` of what a slicer gets meanwhile: the print default `pla`); `appearance_set_by_hand`; for a material with variants `variant` (as `print_settings`' `filament` gives it, null: the base) |
| `material_conflicts` | `bodies`, `material` (null: their components' default) | `bodies`: `{uid, name, appearance}` of those whose appearance was set by hand and would change: the new material does not offer it |
