{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "properties",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/properties.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/properties.json)

Physical Properties

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "query": "properties"
}
```

## Native reference text

Physical Properties

| Query | Fields | Result |
|---|---|---|
| `properties` | `bodies` (default all), `components` ([Placed bodies, boxes and topology](#placed-bodies-boxes-and-topology)), `density`, `densities` {uid: g/cm³}, `temperature` (`C` or `F`, the preferred unit when left out) | `bodies`, one entry per placement of a body: `uid`, `name`, `occurrence` (a body of a component), `material`, `density`, `no_material`: true when no material is set for it anywhere (the built-in default gives `material`, `density` and `mass`), `component`, `component_name` and `component_bodies` (the body's component, its name and its own body count; not for the root's bodies), `path` (the occurrence path by uids, `O1/O4`; not for the root's bodies), `part` (a placed part's body: its definition with the values and the body's index as text, the same for equal parts), `volume`, `area`, `mass`, `center_of_mass` (design coordinates), `inertia` (3 × 3, at the centre of mass, along the design's axes), `principal_moments`, `principal_axes`, `bbox` {`min`, `max`, `size`} along the design's axes, `faces`, `edges`, `vertices`, `material_properties` and `material_properties_by_units` (a body with a material, [Units, decimals and material values](#units-decimals-and-material-values)); `total`: `volume`, `area`, `mass`, `center_of_mass`, `inertia`, `bbox`, `faces`, `edges`, `vertices`; with `components` also `components`: `uid`, `name`, `occurrence`; `units`, and `decimals` and `thousands_separator` when the design sets them |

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

## Properties

| Query | Fields | Result |
|---|---|---|
| `property_sets` | `body`, `occurrence`, `component` (at least one; the component follows from the occurrence or the body), `computed` (also the computed values) | `levels`, the given ones most specific first: `level` (`body`, `occurrence`, `component`), `owner`, `name`, an occurrence's `component`, `sets`: `name`, `properties`: `set`, `key`, `type`, `base`, `value` (as stored), `text` (in the shown unit, `1.2 m`, written as [Property value formats](#property-value-formats) say; a value that refers to other values filled in, with `written`, the value as stored, and `missing` and `warning` where it names something that is not there), `edit_text` (where `text` is rounded or grouped), `unit`, `source`, `read_only` (computed), `inherited`, `overrides`, `edited`, `source_value` (the source's value as text, where it differs), `choices` (an own type's values as text), `standing` (true on a component's empty `Identity/Part number` and `Identity/Description` rows: listed while the component stores no property of that key in any set, never stored, not on the root, an occurrence or a body) |
| `property_types` | | `standard` (the standard types' names), `types`: `name`, `base`, `values` (`value`, `text`), `unit`, `default`, `description`, `uses` |
| `property_search` | `text`: `Key` or `Set/Key`, with a comparison `=`, `!=`, `<`, `<=`, `>`, `>=` (numbers and dates in order, quantities in units: `Mass > 10 kg`) or `~` (contains), or without one (the key is there) | `matches`: every component, occurrence (with its inherited values) and body at the marker with a matching property, in that order: `level`, `owner`, `name`, `component`, `set`, `key`, `text`, `inherited`. Computed values only when the search names one; a value that refers to other values is compared as it is filled in |

The `properties` query of this API is a different one: the bodies'
physical properties ([Analysis
queries](construction-measure.md#physical-properties)).

The design file keeps the own types as `property_types` and the stored
properties as `properties`, one entry per owner (`owner`, `sets`: `name`,
`properties`: `key`, `type`, `value`, `source` unless `user`, `imported`,
`unit`, `decimals`), only for owners the design has (a deleted
component's are left out). Copies of components, and a design placed as a
component, bring their components', occurrences' and bodies' properties
(another design's root's become the new component's) with the own types
they use. A component that `paste_new` copies as its bodies keeps them
too, each body's on the body that stands for it, and its values refer to
the same parameters.

### Properties > Property value formats

- **The `properties` query** (Physical Properties) answers `decimals`
  when the design has them ([Units, decimals and material
  values](construction-measure.md#units-decimals-and-material-values)).

**Thousands separator.** The file keeps `thousands_separator: true`,
left out while off; any other value is refused as damaged. The `properties` answer (Physical Properties) has
`thousands_separator: true` while it is on. While it is on, a property
value's number of 1000 and more has the digits of its whole part grouped
by three: `1,234.500 kg` with a decimal point, `1.234,500 kg` in a
drawing with a decimal comma (the group mark is never the decimal one:
`DecimalSeparator::group` after `DecimalSeparator::write`). A
parameter's number filled in by `{param:Name}` is grouped the same way
(`12,345.6789 mm`, `12.345,6789 mm` with a decimal comma)
in property values, title block fields and drawings' notes and texts
(`DocState::parameter_value_text` with its `ValueStyle`). Whole numbers
(`integer`), texts, text parameters and dates are not grouped.

**Where.** The own decimals and the separator apply wherever a stored or
computed property value is filled in: the `property_sets` query's `text`
(Property Sets; a mass, area or volume there takes the design's decimals
too), `{Key}` references in other values, `property_search`'s `text`,
the `parts_list` query's `properties` (the Build tab's bill of materials,
its CSV and PDF), a drawing's parts list columns, title block fields and
the title block's mass; the separator also the parameters in drawings'
notes and texts. One function writes them all:
`DocState::value_text` in `core/model/src/document/physical_decimals.rs`,
so the design's decimals of physical quantities reach the same places.

**Edited and exported ungrouped.** A `property_sets` entry whose `text`
is rounded or grouped has `edit_text`: the value as `format_value` writes
it (`1234.5 kg`), what Property Sets edits. While the separator is on,
each `parts_list` row with `properties` has `properties_plain`: the same
texts never grouped, which the bill of materials' CSV writes so that a
spreadsheet reads them as numbers. Typed values are read with a decimal
comma or point and no group marks.

Code: `core/model/src/document/physical_decimals.rs`
(`set_thousands_separator`, `ValueStyle`, `value_text`),
`core/model-api/src/physical_decimals.rs`; `Property::decimals`,
`takes_own_decimals`, `shown_decimals`, `format_value_fixed`,
`group_thousands`, `check_own_decimals` in
`core/model-base/src/properties.rs`; `set_property`, `shown_text`,
`component_property_text_plain` and `owner_property_text_plain` in
`core/model/src/document/properties.rs`;
`core/model-api/src/properties.rs`, `core/model-api/src/libraries.rs`.
Tests: `core/model-tests/drawing/src/physical_decimals_tests.rs` (the
command, its query, undo, the file, the `properties` answer, the title
block's worked-out and stored mass, a weighed note, a computed volume
field, the exported sheet; area and volume parameters in a title field
beside lengths, a parts list's Mass column, both exported),
`core/model-base/src/properties.rs` (`physical_decimals_tests`, and
`own_decimals_4791_tests`),
`core/model-tests/drawing/src/property_formats_4791_tests.rs`. The window:
[app/COMMANDS.md](../../../../app/COMMANDS-3.md#decimals-of-physical-properties-mitcad3189).

## Physical Properties' units

The `properties` query's `units` and `material_properties_by_units` are
described in [Units, decimals and material
values](construction-measure.md#units-decimals-and-material-values).

## Measure

The distance between an extrusion's end face and a datum plane, and the
area of the end face:

- `Document::analysis(query, json)` (C++ `analysis`) answers `measure`,
  `properties`, `interference`, `section`, `compare_step` and `datums` as
  text (`mitcad-cli`) or pretty JSON.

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

- `bbox` {`min`, `max`, `size`}: the axis-aligned box along the design's
  axes, of the body at its entry's placement; the total's is the box
  around all the entries'.

- `faces`, `edges`, `vertices`: how many distinct faces, edges and
  vertices the body has (`Kernel::topology_counts`: an edge two faces
  share counts once, a seam edge once); the total's are the sums over the
  entries, a body counted once per placement (as its mass is). A **mesh
  body** (STL, OBJ, an imported model's mesh) has its box but no counts:
  its faces are groups of triangles, not faces on surfaces, so the three
  fields are left out, and the total sums the other bodies (it has no
  counts when no body has them).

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

- **Measured once**: a body's integrals are kept with its
  shape (`analysis::BodyIntegrals`) whatever the density, and its rigid
  copies (a pattern's, a moved body's) take them, moved
  (`geometry::Shape::shared_integrals`). The box of a turned placement is
  the kernel's `Kernel::placed_bounding_box`: exact, of the trimmed faces as
  they are turned, without a named copy of the body, and kept with the shape
  for each rotation, so that placements turned alike and the next query
  measure nothing. Only a changed body or a new rotation is measured again;
  a translation, a material or a mass override is not. The same holds for
  `center_of_mass`, the selection card's readouts and the text answer. Both
  queries first have the kernel measure the bodies on all cores
  (`Kernel::measure_ahead`: a body on each core, one of more faces than a
  core's share of them all first and alone, its faces on all cores) and then
  ask for them one after another.

- A kernel without boxes or topology counts leaves the fields out.

- The text answer (`Document::analysis`, `mitcad-cli`) names an entry's
  occurrence after the body (`Body1 (F4.b0) in Arm:2: Steel, …`) and adds
  a body's `bounding box [min] to [max], size X x Y x Z mm` and `F faces,
  E edges, V vertices`, and the totals' before the `Total:` line.

### Physical Properties > Units, decimals and material values

Code: `core/model-api/src/analysis.rs` (`properties_json`); the app's
`app/commands/PropertiesReport.*` (`propertiesUnits` and the texts) and
`app/commands/InspectCommands.cpp` (`presentProperties`). Tests:
`core/model-tests/appearance/src/material_properties_tests.rs` (the rows
in each system of an inch and a mm design), `app/tests/properties_report.cpp`
(a 1 in cube in imperial and metric units, Imperial for a metric design's
bodies), the shared UI script `tools/ui-scripts/properties-window.mitcad-ui`,
and `core/model-tests/drawing/src/physical_decimals_tests.rs` (the
`properties` answer's decimals).

### Physical Properties > Volume, Area and Mass of a component

A component's computed properties ([Properties](parameters.md#properties),
[Property values that refer to other
values](parameters.md#values-that-refer-to-other-values))
`Volume`, `Area` and `Mass` (set `Computed`) are totals: its own bodies
and the bodies of every occurrence below it, at any depth, each placement
counted (a component placed twice counts twice), linked components' bodies
included, hidden occurrences too (a total of the design, not of the view).
They are taken as Physical Properties (`properties`) takes them: a body
once per occurrence path, with the material it has there (`body_material`
with the path from the root), a machined occurrence by its pieces, a
linked design's display envelope by its shared body; the root's values
equal the `properties` query's `total` of the whole design. A component
placed more than once counts under its first placement (one piece; a parts
list row's quantity multiplies it); a component placed nowhere counts its
own bodies. `Area` is the sum of the counted bodies' areas. `Mass` is
there only while every counted body has a material; `Volume` and `Area`
are there whenever a body is measured. A component without sub-components
has its own bodies' values.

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

## Center of Mass

- **Placed bodies.** The query counts the bodies the `properties` query
  counts, each once per occurrence that places it, at the occurrence's
  place in the design and with the material it has there: its own, else
  the nearest component default up the occurrence path, else the root's;
  a body with none has no mass and is left out (its volume too), never
  steel. Each body's properties are computed once per density and
  their centers moved by the placements, so a component placed twice
  counts twice and moving a component moves the center. It is the
  `properties` query's total over every body when every body has a
  material: both walk the bodies' placements the same way and give each
  the same material ([Placed bodies, boxes and
  topology](#placed-bodies-boxes-and-topology)); only a body that no
  occurrence places counts in `properties` and not here. A body the kernel
  cannot measure fails the query with its name.

### Section Analysis > Section Analysis past every body

The box of a body with faces whose surfaces have no value beyond them (a
shelled body's inner offset faces) is read like any other, so such a body
is sectioned like any other. `cli.section_bounds_reported`
(`tools/cli/section-bounds-reported-test.py`, on a reported design under
`MITCAD_MITCAD_REPORTED`; skipped without it) checks the shelled bottle's
box (the `properties` query) at its own sides, its sections at YZ
moved 48 mm (also in design coordinates and through a kept analysis), at
YZ and at XY moved 114 mm (one body cut, an area and an outline), and YZ
moved 114 mm, past the body (kept whole, or removed whole when flipped).

## Mass property overrides

- **Coordinates.** `center` and `inertia` are in the target's own
  coordinates: the body's component's for a body, the component's for a
  component or an occurrence (the design's for the root's bodies). The
  inertia is about the center of mass along those axes, as the tensor's
  entries (the products are `-∫xy dm`, as `properties` writes `inertia`
  and URDF `ixy`). Placed, the center moves with the placement and the
  tensor turns (`L I Lᵀ`).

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

### Components and occurrences > Component commands and queries

| Query | Fields | Result |
|---|---|---|
| `components` | | `active`; `design_preset` (`hybrid`, `assembly`, `part` or null, [Presets of new and closed designs](core.md#presets-of-new-and-closed-designs)); `components` (the root first): `uid`, `name`, `created_by`, `link` (path), `library` (a library part's record, or null), `features`, `bodies`, `occurrences` (count), `policy` ([Design policy](core.md#design-policy)), and where they apply `color` (the chosen palette slot, left out for the automatic color, [A component's chosen color](#a-components-chosen-color)), `has_options` (true: options to change, [Options of inserted components in the components query](#options-of-inserted-components-in-the-components-query)), `per_occurrence` ({parameter: text}: a component with options whose source keeps values per occurrence), `variants` (a component with variants: `name`, the Browser entry's; `components`, the family in the design's order), `link_options` (`config`, `parameters`, `row`, `closed`, `error`: [Rows of a design without components](#rows-of-a-design-without-components)); `occurrences`: the tree from the root, each `uid`, `name`, `path`, `component`, `transform` (rows, in the parent, at the marker), `world` (4x4 into the design; inside a flexible occurrence where it is for that one), `grounded`, `visible`, `children`; where they apply `folder` ([Folders of a component's occurrences](#folders-of-a-components-occurrences)), `machined` ([Assembly cuts](#assembly-cuts)), `visible_when`, `dependencies` and `warnings` (a visibility that follows a condition, [Bindings](core.md#bindings-values-from-expressions)); a flexible occurrence also `flexible` and `joint_values` ([Flexible subassemblies](#flexible-subassemblies)) |
| `instances` | `properties` (default false), `hidden` (default false: hidden placements are left out), `shown` (default false: only the placements the view shows, visible and, while something is isolated, in the isolation; not with `hidden`) | the bodies as placed: `path` (occurrence uids), `occurrence` (path name, empty for the root's), `component`, `component_name`, `body`, `name`, `visible`, `transform` (4x4); a piece of a machined occurrence also `machined_from` ([Assembly cuts](#assembly-cuts)); with `properties` the placed body's `volume`, `area`, `center`, `bbox` (`min`, `max`) |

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

### Component libraries > The parts list

| Query | Fields | Result |
|---|---|---|
| `parts_list` | `properties` (a list of keys `Key` or `Set/Key`, [Properties](parameters.md#properties)); `view` (`list`, the default: every component; `structured`: as the assembly nests them; `parts`: the parts the design is made of; another is refused: `there is no view tree; ...`); `kind` (kinds, any case, `Sheet metal` read as `Sheet part`: only rows of these; every kind when empty or left out; a kind that is none is refused: `there is no kind Gadget; the kinds are Sheet part, ...`); `bom_structure` (structures, any case: only rows of these; every one when empty or left out; one that is none is refused: `there is no BOM Structure Ghost; the structures are Normal, ...`); `group_identical` (default false; true: equal measured parts combined); `welds` (true: the `welds` query's rows beside); `order` (true: each row's `order_parts`, [Order lists](#order-lists)); `equal_parts` (true: each row's `equal_parts`, below) | `rows`, one per component other than the root in the order they were made, each with `component`, `name`, `designation` (a library part's, else the name), `quantity` (how many times the design places it, through every occurrence of the components it is in), `linked`, `library`, `version`, `config`, `license`, `license_name` (the licence as the lists name it; both null for a component under the MitCad Part Library Licence, which asks nothing of the design), `authors`, `url`, `supplier`, `part_number`, `supplier_url`, `supplier_parts` and `supplier_parts_text`, `kind`, `bom_structure`, `owner` with `edit` (or `owners`), a component with options its `options` (as `library_parts`' gives them), a gear drive's parts `gear_drive`, and with `properties` each row's `properties` (the text of each key's value or null) and, while the digit group separator is on, `properties_plain`; then the purchased rows; `group_identical` as read; with `view` `structured` or `parts` the view's rows and `view`, `totals`; a filtered answer `kinds` and `bom_structures`; with `welds`, `welds` |

- **Editing.** `owner` is the row's component's id (`C3`, shared by its
  occurrences) or, for a body listed on its own, the body's (`F7.b0`);
  `edit` gives `part_number`, `supplier` and, in `properties`, each
  column's key, each the `{set, key}` to `set_property` with that owner, or
  null for a value worked out or a library's alone; a row combining several
  owners has `owners` and no `edit` ([Bill of Materials
  editing](drawing-annotations.md#bills-of-materials)).

- **Views.** A view's rows are those of the list (the same fields and
  `properties` columns) for each component it lists, with `level` (1
  right below the design; deeper in the structured view), `item` (`2`,
  `2.1`; null for a Reference), `quantity` (how many its parent holds in
  the structured view, how many the whole design needs in the parts-only
  view; 0 for a Reference), `placed` (how many times it is placed there, a
  Reference's too), `bom_structure`, and `mass` (kg; null while a body has
  no material) and `volume` (mm³) of one: its own bodies and those of what
  it holds, References left out. The design's own bodies are rows of their
  own after its components. `totals`: `quantity` (the rows' quantities),
  `mass` and `volume` of the whole design, References left out. The
  parts-only view lists the hardware to buy for printable bearings too,
  each a numbered Purchased item.

## Mount frames

| Query | Fields | Result |
|---|---|---|
| `mount_frames` | `occurrence` (a path from the active component; empty: its own) | `component`, `frames`: the mount frames at the marker of the component the path ends in and of those placed in it, each `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `height` (when given; the number its value gives now), `system` (a grid's) or `systems` (a foot's), as the names they are now, `feature`, `occurrence` (its path name), `path`, `frame` (`{origin, x_axis, y_axis, z_axis}` in the design; inside a flexible occurrence where its joints stand now, [Frames in flexible occurrences](#frames-in-flexible-occurrences)) |
| `mount_preview` | `insert_component`'s fields (`link`, `name`, `transform` taken, not used; `show_origins` taken, not used; `parameters` and `config` configure the part as the insert does, so that its frames, their cells and its shape follow the options); `looks` (true: also what its bodies show, [What a placed part shows](#what-a-placed-part-shows)); `sizes` (true: also `sizes`, the frames whose size a hole can choose, [Placing on a hole frame](#placing-on-a-hole-frame)); `modeled_threads` (a library's component: as the insert has it, [Modeled Threads](#modeled-threads-of-a-library-component)); `properties` (true: also `volume`, of its bodies together, mm³) | the part's `name` and `frames` (each `frame` in the part's coordinates, in those options; a grid's `system` and a foot's `systems`); with `mount` what the placement would do: `frame` (with `frame_choice`, why it was taken, when that was asked for: [The frame that fits](#the-frame-that-fits)), `kind`, `joint`, `target` (`occurrence`, `path`, `geometry`, `frame_override` and `name`: side `b`), `at` (where the frame goes, in the design), `placement` (rows, in the active component), `world` (4x4, in the design), `grid` (a foot's: `feature`, `occurrence`, `path`, `pitch`, `cells`, `cell`, `footprint`, `turns`, `covers`: its cells, `height`: the grid's free height (the number its value gives now) or null, `part_height`: how high the part reaches above its foot, its foot's `height` or measured, or null), `edge` (an edge placement, [Edge to edge](#edge-to-edge); null for any other), `zones` (a foot aimed at a grid, also when refused: [A foot's cells and the grid's zones](#a-foots-cells-and-the-grids-zones)), or `problems` with the refusal (a part too tall for the grid's `height` too); with `modeled_threads` `cosmetic_threads` and `cosmetic_threads_message`; nothing changes |

## Modeled Threads of a library component

- **Before it is inserted**, `mount_preview` with `modeled_threads` says the
  same of the size asked for, and with `properties` the `volume` of its
  bodies, grooves cut:

  ```json
  {"query": "mount_preview", "library": {"id": "mitcad-parts", "component": "iso4762", "config": "M6x20"},
   "modeled_threads": true, "properties": true}
  ```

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

### Drawing templates and revisions > Import Template…: a template read from a file

Result: `{id, template, notes, properties}` and, when saved, `path` and
`choice` (`project:company-a3`). `id` is made from the name as
`save_drawing_template` makes it, with `-2`, `-3`, … when a template file
of that library or a built-in template has it already: an import never
replaces a template. `template` is the template's data as
`drawing_templates` lists it (with `choice` when saved); `add_drawing`
and `edit_drawing_sheet` take it (without `choice`) as their `template`.
`notes` say in words what the drawing has that the template does not keep
and what was assumed; `properties` are the linked names the title block
does not know, which show the component's property of that name. The
command changes no design: no undo step.

## Tables on drawing views

`add_drawing_annotation` takes a table's place, `at` (its upper left
corner on the sheet, mm; needed), and `table`, its settings:

- `columns`: the columns shown, in order. A hole table's: `tag`, `x`,
  `y`, `size` (`Ø6.6`, with a counterbore or countersink), `depth`
  (`THRU` or the depth), `thread` (the designation, `-` without). A parts
  list's own: `item`, `quantity`, `name` (a library part's designation,
  else the component's name), `part_number` (the component's own `Part
  number`, else its library or BUILD entry's), `description` (the property
  `Description`), `material` (the computed `Material`); any other column
  is a property of the components, `Key` or `Set/Key`, as the `parts_list`
  query's `properties` give them (its header the key in capitals; `Kind`
  and `BOM Structure` among them: [Bills of Materials](#bills-of-materials)).
  A bend table's: `order`, `direction` (`UP`, `DOWN`), `angle` (`90°`) and
  `radius` (in the sheet's units), any of them in any order. Left out:
  all of a hole table's and a bend table's; `item`, `quantity`, `name`,
  `description`, `material` of a parts list's.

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

## Bills of Materials

All bodies of one kind give the component that kind; bodies of different
kinds give `Mixed`. A component without bodies of its own (a subassembly)
is an `Assembly`; a library or BUILD part without them keeps its own kind.
`Convert to Sheet Metal` makes an imported body sheet metal, so it is then
a `Sheet part`. Kind is usable wherever properties are: a `parts_list`
query's `properties` column (`Kind`), a drawing parts list's column
(`Kind`, sortable as any column), `property_search` (`Kind = Sheet part`).
The `parts_list` query gives each row its `kind` (a row of one body of a
component of several says that body's kind) and takes `kind`: kinds
(`["Sheet part", "Imported"]`, any case; `Sheet metal` reads as `Sheet
part`): only rows of these; every kind when empty or left out. A kind that
is none is refused (`there is no kind Gadget; the kinds are Sheet part,
...`). A filtered answer adds `kinds`, the filter as read.

The `parts_list` query gives each row its `bom_structure` and takes
`bom_structure` (structures, `["Purchased"]`, any case: only rows of
these; every one when empty or left out; one that is none refused: `there
is no BOM Structure Ghost; the structures are Normal, ...`; a filtered
answer adds `bom_structures`) and `view`: `list` (default: every
component), `structured` (as the assembly nests them) or `parts` (the
parts the design is made of); another is refused (`there is no view tree;
...`). A view's rows are those of the list (the same fields and
`properties` columns) for each component it lists, with `level` (1 right
below the design; deeper in the structured view), `item` (`2`, `2.1`;
null for a Reference), `quantity` (how many its parent holds in the
structured view, how many the whole design needs in the parts-only view; 0
for a Reference), `placed` (how many times it is placed there, a
Reference's too), `bom_structure`, and `mass` (kg; null while a body has
no material) and `volume` (mm³) of one: its own bodies and those of what
it holds, References left out. The design's own bodies are rows of their
own after its components. The answer adds `view` and `totals`: `quantity`
(the rows' quantities), `mass` and `volume` of the whole design,
References left out. The parts-only view lists the hardware to buy for
printable bearings too, each a numbered Purchased item. A drawing's parts
list and its balloons apply the structures as the table says: the row a
body's balloon takes is the one its structures give it (a Phantom's
child's own row at `top`, its Purchased or Inseparable ancestor's at
`parts`).

**Grouping identical parts.** `{"query": "parts_list", "group_identical":
true}` (false when left out) combines equal measured parts. In the list
of every component: single-body components have component rows; root
bodies and the bodies of unstructured multi-body components have `body`
rows instead of also being counted as a component row. Explicit
feature-created, linked and library parts keep their component identity
(including multi-body parts and their separate purchased-item rows). So
does a component with a part number of its own (the row's `part_number`:
Identity › Part number, which Insert › Component from Web sets from the
file's name, or a library or BUILD part's): it is one row with `body` null
and its quantity by its placements, whatever its body count, so a
downloaded bearing of nine bodies is one bearing. A multi-body component
without a part number keeps a row per body. Bodyless component rows remain
available, and purchased items remain separate. Each row has
`group_names` for the source names and its summed `quantity`. Library,
supplier and requested `properties` columns come from the first source.
Grouping is a query only: it changes no saved state, body or undo item.
The model's internal component and library list and the BUILD cut list
keep their own contracts.

**Editing a row's owner.** Each `parts_list` row (every view) of one owner
has `owner`: its component's id (`C3`, shared by its occurrences) or, for
a body listed on its own, the body's (`F7.b0`); and `edit`:
`part_number`, `supplier` and, in `properties`, each column's key, each
the `{set, key}` to `set_property` with that owner (the set the owner
stores it in, its own sets first; else the set `Set/Key` names; else the
set the design keeps that key in; else `Identity`), or null for a value
worked out or a library's alone (`Computed`, `Library`, `Mass`,
`Designation`, `Version`…), which stays read-only. A row combining several
owners (Group identical parts, or equal library parts: [The parts
list](linked-designs.md#the-parts-list)) has `owners`, their count, and no
`edit`.
A component's own `Supplier` comes before its library's, which
`Library/Supplier` and `supplier_parts` keep. A body listed on its own has
its own `part_number`, `supplier` and property columns, a standing
`Identity/Part number` in `property_sets`, and a drawing's parts list's
body row reads them. The project's part numbering is in [Part
numbering](documents.md#part-numbering) (`bom_cell_target` in
`document/properties.rs`).
**Flat Pattern parts on cut sheets.** `add_cut_sheet_parts` with `"flat": true`
put the bodies' Flat Patterns on a cut sheet: [Flat Pattern parts, marks and
tears](manufacturing.md#flat-pattern-parts-marks-and-tears).

### Import and export > URDF

- The `inertial` combines the bodies' masses, centres and inertia as
  `properties` gives them (parallel axes), turned into the link's frame.
  Bodies without a material use the default material's density, counted
  in one warning. A link without bodies weighs 1e-6 kg (1e-9 kg·m²).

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

## Print service check

| Query | Result |
|---|---|
| `print_service_check` | Optional `bodies` (uids) and `components` (uids or names, or `{"component", "occurrence"}`, as the `properties` query takes them: a component's bodies with its sub-components'); every body of the design when both are left out. Answers `printable` and `not_printable` (body uids), `bodies` (one per body: `body`, `name`, `component` and `component_name` (none for the root's), `printable`, and `places`, one per occurrence path that places it: `path` (`O1/O4`, none for the root's), `path_name`, `printable`, and for a place that is not printable `component`, `component_name` and `library` of the part that forbids it and its `message`), `parts` (each non-printable part's placement once: `component`, `component_name`, `occurrence` (its path by names), `library`, `designation`, `license`, `message`), `components` (those asked for) and `message` |

## Materials

What bodies are made of (`core/model-leaves/src/material.rs`,
`document/materials.rs`, `api/materials.rs`). A material is an object:

| Field | Meaning |
|---|---|
| `id` | letters, digits, `_`, `-`, and `/` between parts (`<vendor>/<product>`) |
| `name` | unique among the materials the design shows |
| `density` | g/cm³ |
| `appearance`, `appearances` | the default appearance a body gets with it (an id of the [appearances](#appearances)) and the others it offers, in order ([A body's appearance and its material](#a-bodys-appearance-and-its-material)) |
| `class` | `metal`, `plastic`, `fdm_plastic`, `resin`, `wood` or `other` ([Material classes](#material-classes)) |
| `filament` | values of the `Print Filament` set of the [print key map](printing.md#print-settings-key-map) by key: `filament_type`, `temperature`, `bed_temperature`, …; no `filament_colour`, which is its appearance's ([A filament's colour is its appearance](printing.md#a-filaments-colour-is-its-appearance)); the density is the material's own, not a `filament_density`. A key that names a slicer's own preset, `filament_settings_id`, holds `{"<slicer id>": "<name>", ...}`: the slicer's filament preset the material is based on, which a 3MF export writes as the filament's preset and as the preset it inherits from (in `inherits_group` for the Bambu Studio family, in PrusaSlicer's `inherits_cummulative`; an imported user preset inherits from its system preset instead, [A user preset's system preset](printing.md#a-user-presets-system-preset)); a material without one is written under its own name, inheriting from nothing (`print_files_tests`) |
| `slicer` | a slicer's filament settings the key map does not have, by slicer id: its keys as text, written back only to that slicer ([Print profiles](printing.md#print-profiles)) |
| `variants` | `[{"printer", "nozzle", "filament", "slicer"}]`: its values for other printers and nozzles, each only what differs from the material's own ([A filament's variants](printing.md#a-filaments-variants)) |
| `properties`, `reference` | mechanical and thermal values and where they came from ([Material properties](#material-properties)) |
| `sheet_process` | `metal`, `board` or `laser_sheet`: how a sheet of it is cut ([Sheet process profiles](sheet-metal.md#sheet-process-profiles)) |
| `machining` | `{"group", "numbers"}`: how it is machined ([What a material cuts like](#what-a-material-cuts-like)); left out: it has no cutting values |
| `based_on` | the material it was made from |
| `version`, `origin` | its version in its library, and `{"library", "id", "version"}`: where the design's copy came from (a library's or an import's; [Print profiles](printing.md#print-profiles)) |

| Command | Fields | Result |
|---|---|---|
| `create_material` | `id` (the next free `custom<n>` when left out), `name` (`Material 1`, `Material 2`, ... when left out, never `New …`; a copy `<its source's name> (copy)`, `(copy 2)`, ..., a copy of a copy counted on from its source's name; free among the design's and the libraries' names), `density`, `appearance`, `appearances`, `filament`, `slicer`, `variants`, `class` (stored on the material, but `plastic` for `fdm_plastic` when the material has print settings, which make it an FDM plastic anyway; left out, a copy keeps its source's class and a new one is stored as worked out, see `library_items`; a new `wood` one without `appearance` or `appearances` gets the class's look, `wood_oak`), `sheet_process`, `based_on` (a material whose fields it starts from, by id, or a library's item `{library, id}`: Duplicate, with the appearances it carries; 1 g/cm³ and nothing else without it), `version`, `origin`, `machining`, `properties`, `reference`, `dataset` (an entry of the [material dataset](#material-properties); not with `based_on`), `library` (`user` or `project`: made as a new item file of that library, [Items where they live](printing.md#print-profiles)), `project` | `id`; undo step `Create Material Acme PETG` (with a library item's appearances, one step). With `library`: `id`, `library`, `version` (1), `path`, the file's undo step; `version` and `origin` refused |
| `edit_material` | `id`, and the fields that change: `name`, `density`, `appearance` (null: none), `appearances`, `filament` (its keys are set, a key with null removed), `slicer` (a slicer's own keys by slicer id, a key with null removed), `variants` (every variant, in the place of those it has), `variant` (one: `{"printer", "nozzle", "filament"}` sets its values, a key with null removed, and makes it when the material has none of that printer and nozzle; `{"printer", "nozzle", "remove": true}` removes it), `class`, `sheet_process` (null takes it away), `version`, `origin`, `machining`, `properties`, `reference`; `library`, `project` (that library's item: the change applied key by key on its newest version and the design's copies) | undo step `Edit Material Acme PETG` unless nothing changes; a built-in one is refused (`create_material` with `based_on`, or with its id, makes one the design can change); `dataset` is refused. With `library`: `version` (the library's new one; the old one when nothing changed), `path`, one undo step for the file and the design's copies; `version` and `origin` refused |
| `delete_material` | `id`; `library`, `project` (that library's item file) | `bodies` and `components` that named it: they use the built-in of the same id when the deleted one took its place, else none of their own; its hand-set purge volumes go with it ([Purge volumes](printing.md#purge-volumes)); undo step `Delete Material Acme PETG`. With `library`: `path` (removed), `kept` (the design's copies that stay, its own unsaved items from then on: those bodies or components use), `removed` (unused copies taken out); one undo step with the file |
| `set_component_material` | `component` (uid, `C0` the root, or name), `material` (an id, or null: none of its own), `appearance_id` (one of the material's appearances for the component's bodies without one of their own; left out: the material's default; refused without a material), `library` (`base`, `user`, `project`: `material` is that library's item), `project` | `{}`; undo step `Set Default Material of Arm` unless nothing changes; a library's item is copied in first (or the design's copy of it reused) in the same step |
| `set_body_material` | `uid`, `material` (a built-in id below or one of the design's materials; with `library` that library's item; null: none of its own), `appearance` (`replace`: the material's appearance becomes the body's; `keep`: the body keeps its own; left out: replace unless the body's appearance was set by hand), or `appearance_id` (instead of `appearance`, refused together: the appearance for the body, one the material offers or one that joins its list), `library` (`base`, `user`, `project`), `project`, or `expression` (a text: a material id, else the name of one material; [Bindings](core.md#bindings-values-from-expressions)) | `{}`; undo step `Set Material of Body1` (material, appearance and the material's grown list together; a library's item copied in, or the design's copy of it reused, in the same step); nothing recomputed; the body must exist at the marker |

### Materials > Built-in materials

(`core/model-base/src/analysis.rs`, `core/model-leaves/src/material.rs`). Each
has the `properties` and the `reference` of an entry
(`material::BUILT_IN_DATASET`): `steel` ASTM A36's
(`carbonsteel/astm_a36/default`), `stainless_steel` AISI 304's,
`cast_iron` gray iron G2500's, `aluminum` 6061-T6's, `titanium`
Ti-6Al-4V's (its density too) and the plastics the dataset's printing
materials'; `steel_4140`, `stainless_316` and `aluminum_7075` AISI 4140's
(annealed), AISI 316's and 7075-T6's; `copper`, `brass`, `glass`, `water`,
`resin_standard`, `steel_1040`, `pom`, `carbon_fiber`, `wood_balsa` and
`wood_spruce` (typical densities) MitCad's own entries of their ids
(`core/model-leaves/data/built_in_materials.json`, values from public sources).
A value no source gives is not given
([material-files.md](../../../../docs/material-files.md), "The built-in
materials' values"). The
plastics have a `filament_type` (`ABS`, `PLA`, `PA`, `PC`), which makes
them FDM plastics. After them come common woods and panels of the bundled
dataset ([Material properties](#material-properties)), of the class `wood`, each with the dataset entry's density, a
solid wood's Young's modulus (nothing the dataset does not give), its look
and its `reference`, taken from `core/model-leaves/data/wood_materials.json`
(`material::BUILT_IN_WOODS`): `wood_pine` (Wood - Pine, `wood/pine`),
`wood_oak` (Wood - Oak), `wood_birch` (Wood - Birch), `plywood_birch`
(Plywood - birch, `panel/plywood_birch`) and `mdf_raw` (MDF - raw,
`panel_mdf`). Their ids hold `_`, which no library item's id (a slug of
its name) and no design's own (`custom1`) does; a design's own material
of one of their names (made from the dataset) opens unchanged and keeps
changing under its name, while a new one of such a name is refused as
for any built-in one.

### Materials > What a body is made of

- **The material:** its own material, else the default material of the
  nearest component up the occurrence path that places it (its own
  component first), else the root's, else steel. Without a path (a body's
  mass in `properties`, `print_estimate`, the computed `Material`
  property) the body's own component and the root count.

- **That last steel is no body's material:** Physical Properties
  (`properties`), the computed properties, the Center of Mass marker, the
  parts list's and drawing tables' material columns and a drawing's title
  block (MATERIAL, MASS) say a body without a material has none (`No
  material`, or nothing) and give it no mass, nor its component or the
  total while it has such a body; the marker leaves it out and says how
  many it left out. Only print analysis gives such a body the print
  default, `pla` ([Print profiles](printing.md#print-profiles)).

## Material properties

A material's mechanical and thermal properties, their units, the bundled
material dataset and materials as JSON and CSV files
(`core/model-leaves/src/material.rs`, `material_units.rs`, `material_dataset.rs`,
`material_exchange.rs`, `document/material_import.rs`,
`api/materials.rs`). Simulation studies use them (the elastic values, the
expansion and the conductivity, [simulation.md](simulation.md)); they are
shown on the material, in Physical Properties
(`properties`) and in a parts list, and carried by the design file, the
libraries and the files below.

- **Properties:** a material's `properties` holds the values given, in
  the model's units: `youngs_modulus` (MPa, above 0), `poissons_ratio`
  (above -1, at most 0.5), `yield_strength` (MPa, above 0),
  `tensile_strength` (MPa, above 0, the ultimate one), `elongation`
  (the elongation at break of a tensile test, % of the gauge length, 0
  or more), `max_service_temperature` (°C, above absolute
  zero), `thermal_expansion` (the coefficient, µm/(m·°C)),
  `thermal_conductivity` (W/(m·K), above 0) and `specific_heat` (the
  specific heat capacity, J/(kg·K), above 0); Mechanical the
  first five, Thermal the last four; a printed part's
  `tensile_strength_xy` (along its layers), `tensile_strength_z` and
  `youngs_modulus_z` (across them; MPa, above 0, Mechanical); and `stress_strain_curve` (Mechanical), the
  curve of a tensile test as `[strain, true stress in MPa]` points from
  the yield point on: the strain the total strain without a unit, the
  strains growing from point to point, the stress never falling, the
  first above 0, at most 500 points (the form of the nonlinear studies'
  plastic `curve`); an empty list or `null` takes it away, and a change
  gives it whole. A rubber's law is `rubber` ([Rubber in nonlinear
  studies](simulation.md#rubber-in-nonlinear-studies)). Mechanical too, for
  fatigue studies:
  `endurance_limit` (MPa, above 0, the fully reversed stress amplitude a
  smooth specimen stands without end) and `sn_curve`, `[cycles, stress
  amplitude in MPa]` points, the cycles from 1 up and growing, the stress
  falling and not under the endurance limit, at most 500, changed as the
  other curve is. `loss_factor` (Mechanical, no unit, above 0 and at most
  1) is how fast a swing dies out in the material, twice its share of
  critical damping. A value
  not given is left out, never 0; a file without
  them has none. `create_material` and `edit_material` take `properties`
  with the values that change (`null` takes one away; an unknown key is
  refused). The **printing** values are the print settings' own (no
  second set): the extruder temperature is the filament's `temperature`,
  the bed temperature its `bed_temperature`.

| Query | Fields | Result |
|---|---|---|
| `material_units` | `units` (`metric` or `imperial`: the design's when left out), `temperature` (`C` or `F`, the preferred unit when left out) | `units`, `temperature`, `quantities` (`density`, `stress`, `temperature`, `expansion`, `conductivity`, `strain` (the elongation, %), `specific_heat`, `ratio`: each `{symbol, scale, offset}`, a value in the model's unit shown as `value * scale + offset`: psi's scale is 145.0377), `properties` (`{key, name, group, group_title, quantity, unit}` in their order), `curves` (the stress–strain curve and the S-N curve, whose `strain_name` is Cycles, each `{key, name, group, group_title, strain_name, stress_name, strain_quantity, stress_quantity, unit, max_points}`, `unit` its stresses'), `printing` (the print settings' `temperature` and `bed_temperature`: `{key, name, quantity, unit}`) |
| `material_dataset` | `search` (words each found material's name, material, grade, id or other names hold, any case; all when left out), `region` (`european` or `american`: only the grades of that region's standards; every material, those of no region too, when left out; another word is refused) | `name`, `license` (the third-party dataset's), `caution` (to check the values against the supplier's data), `sources` (`{name, license}` of each part: `material-properties dataset`, `Apache-2.0`; `MitCad wood and panel materials`, `MIT`; `MitCad European material grades`, `MIT`), `count` (all its materials), `materials`: `{id, name, class, density, properties, filament, reference, appearance}` in the model's units (`appearance`: the look a material made from it gets), with `region` (`european`, or `american` for the third-party dataset's metals; none for the printing materials, woods and panels) and, for a European grade, `other_names` (its number, older names and American counterpart, by which it is found), `values` (by property, `density` too: `{kind, source, of, from, to, gauge}`, `kind` `minimum`, `typical` or `characteristic`, `source` in words with its address, `of` `thickness` or `diameter` and `from`, `to` the sizes in mm the value holds for, `gauge` an elongation's gauge length; what does not apply is left out) and `missing` (the properties no public source gives) |
| `export_materials` | `format` (`json` or `csv`), `ids` (the design's and built-in materials; the design's own when left out and no `materials` are given), `materials` (materials given whole, as `materials` or `library_items` list them: a library's items), `units` (the design's when left out), `temperature` (the preferred unit when left out) | `text` (the file), `count`, `format`, `units`, `temperature` |

`properties` (Physical Properties) takes `temperature` too and gives each
body with a material `material_properties`: `{key, name, group, text}`
for each value given ([Units, decimals and material
values](construction-measure.md#units-decimals-and-material-values)). A parts list's column named by a property's
name or key (`Young's modulus`, `yield_strength`) or `Density` shows the
row's material's value, in the design's units with temperatures in the
preferred unit: a body's material, a component's when all its bodies
share one (without bodies its default material); a stored property of
the component of that name comes first.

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

#### 2D drafting > Layer delete, merge and states > `drafting_layer_state`

A drawing's saved layer states, by `operation`:

- `restore`: on each of the state's layers the drawing has, the
  `properties` given (`on`, `frozen`, `locked`, `plot`, `vp_freeze`,
  `color`, `linetype`, `lineweight`, `transparency`, `plot_style`), or
  those it was saved with; the state's current layer made current when
  the drawing has it and it is not frozen; the current layer never
  frozen. `turn_off_others`: the layers the state does not have turned
  off, else left as they are. With `view`, its VP Freeze frozen and
  thawed in that viewport. One change `drafting_layer_previous` gives
  back. Answer: `state`, `layers` (how many it set), `turned_off`,
  `message`.

### 2D drafting: Quick Select and Image Adjust > `drafting_quick_select_choices` query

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
