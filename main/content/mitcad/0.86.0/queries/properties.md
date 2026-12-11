{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "properties",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/properties.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/properties.json)

Queries \> Analysis queries

## Native reference text

Queries > Analysis queries

| Query | Fields | Result |
|---|---|---|
| `properties` | `bodies` (default all), `components` ([Physical Properties' extent](#physical-properties-extent-mitcad1095)), `density`, `densities` {uid: g/cm³} | `bodies`, one entry per placement of a body ([placed bodies](#physical-properties-extent-mitcad1095)): `uid`, `name`, `occurrence` (a body of a component), `material`, `density`, `no_material`: true when no material is set for it anywhere (the built-in default gives `material`, `density` and `mass`; mitcad#1816), `component`, `component_name` and `component_bodies` (the body's component, its name and its own body count; not for the root's bodies), `path` (the occurrence path by uids, `O1/O4`; not for the root's bodies), `part` (a placed part's body: its definition with the values and the body's index as text, the same for equal parts), `volume`, `area`, `mass`, `center_of_mass` (design coordinates), `inertia` (3 × 3, at the centre of mass, along the design's axes), `principal_moments`, `principal_axes`, `bbox` {`min`, `max`, `size`} along the design's axes, `faces`, `edges`, `vertices`; `total`: `volume`, `area`, `mass`, `center_of_mass`, `inertia`, `bbox`, `faces`, `edges`, `vertices`; with `components` also `components`: `uid`, `name`, `occurrence` |

## Queries

| Query | Fields | Result |
|---|---|---|
| `document` | | `features`, `marker`, `bodies` (count), `undo`, `redo` (labels or null), `undo_depth`, `units` {`length`, `angle`}, `warnings` (what loading the file changed, such as renamed parameters), `revision`, `modified` (not the state last marked saved), `display` {`origin`, `isolated`}; with components `components`, `occurrences` (counts), `active_component` |
| `timeline` | | `marker`, `groups` (when any: `name`, `features` in timeline order) and `features`: `uid`, `name`, `type`, `suppressed`, `status` (`ok`, `warning`, `error`, `suppressed`, `rolled_back`, `pending` before the first recompute), `error` (only the error of a failed feature, mitcad#1040; null otherwise), `level` (`error`, `warning`, `info` for an import note alone, or null), `acknowledged` (true for a warning the user acknowledged, left out otherwise; see [Acknowledged warnings](#acknowledged-warnings-mitcad1935)) and `notices` (when any: the error, the warnings and the import note with their levels; see [Notices](commands-2.md#notices)), `import` (what the importer said about it, when it did: a fallback, a partial item, a placeholder; see [The import's outcomes on the timeline](#the-imports-outcomes-on-the-timeline)), `component` (when not the root), `made_component` (for a feature that makes a component, a new-component operation or Component from Bodies: that component, which its bodies are in; the timeline marks the feature in its colour; see [Features that follow an operation change](#features-that-follow-an-operation-change-mitcad2185)), for a sketch before the marker `dof` (0 when fully constrained) and `project_again` (how many of its linked projections [Project Again](#project-again) repairs; left out when none), for a sketch or construction feature `visible` and `visible_set` (its light bulb was set), for a feature that uses sketches `sketches` (their uids in timeline order: profiles, paths, guides, curves or points it refers to, also while it is suppressed or after the marker; the browser lists the feature under each, mitcad#177) |
| `feature` | `uid` | `uid`, `name`, `type`, `suppressed`, `status`, `error` (only a failure), `level`, `notices` (when any), `visible`, `visible_set`, `warnings` (when any; also as notices), `import` (the import note, when any), `missing_profiles` (when any: the `profiles` references of its definition that no region of their sketch shares a curve with any more, `{"sketch", "region"}`; an edit panel leaves them out, mitcad#1264), `def` (parameters by name) |
| `parameters` | | `name`, `expression`, `unit` (`""` for unitless), `value` (mm or rad), `text` (the value in its unit, `"12.5 mm"`), `number_text` (the same without the unit, `"12.5"`; a text parameter's text), `shown_expression` (the expression as the parameters table shows it: the number alone when the expression is one literal in the parameter's own unit, `"10"` for `10 mm` in a millimeter parameter, else the expression as written; mitcad#2672), `comment`, `kind` (`user`, `model`, `reference`: a driven dimension's, read-only), `owner` (the feature of a model or reference parameter), `dependencies` (names its expression and its limits use), `favorite` and `published`, `type`, and when set `published_own`, `type_set`, the form fields, `overridden` ([Parameter forms](#typed-parameters-and-parameter-forms-mitcad2691)), `group` (a user parameter's group, only when it is in one; [Parameter groups](#parameter-groups-mitcad2180)); for a user parameter something uses `used_by` (what keeps `delete_parameter` from deleting it, in words: features, bindings, CAM setups and operations, `the rule <name>`, `the configurations`, and the parameters whose expressions use it, a feature's as `d1 of the feature Extrude1`; mitcad#2202); with limits also `limits`, `unclamped`, `unclamped_text`, `unclamped_number_text` (without the unit), `limited`, `limit_message`, `limit_references`, and `intrinsic` for a feature's own limits ([Parameter limits](commands-2.md#parameter-limits)) |
| `parameter_groups` | | `groups`: every group of user parameters, a parent before its subgroups, in the order they were made: `path`, `name` (its own), `parent` (`""` at the top), `parameters` (the names in it, not in its subgroups), its form fields ([Parameter groups](#parameter-groups-mitcad2180)); `order`: the top level's |
| `form` | | the design's form: `fields`, `sections`, `rows`, `row`, `problems` ([Parameter forms](#typed-parameters-and-parameter-forms-mitcad2691)) |
| `evaluate` | `expression`, `kind`: `length` (default), `angle` or `unitless`; `parameter` (optional, [Parameter limits](commands-2.md#parameter-limits)) | `value` (mm or rad), `text` (in the document's unit, `"40 mm"`), `references` (parameter names used), `expression` (with decimal points: `"d1 * 1,5"` gives `"d1 * 1.5"`); with `parameter` also `limited`, `limited_value`, `limited_text` |
| `appearances` | | the library's and the document's appearances with their parameters ([Appearances](#appearances)) |
| `appearance_image` | `id`, `map` (`base_color` default, `normal`, `roughness`, `metalness`, `occlusion`) | an embedded image of an appearance's texture set: `data` (base64), `format`, `sha256` ([Textures](#textures), [Texture map sets](#texture-map-sets)) |
| `render_settings` | | the document's render settings, every section and field ([Render settings](#render-settings)) |
| `bodies` | `properties`, `volumes`, `versions`, `bbox`, `bbox_known` | `uid`, `name`, `component` (when not the root's), `visible`, `material`, `appearance`, `face_appearances` ([Appearances of faces](#appearances-of-faces)) (when set), `mesh`: true for a mesh body ([Mesh bodies in surface operations](#mesh-bodies-in-surface-operations)); with `"properties": true` also `kind` (`solid`, `sheet`: faces or open shells, `mesh`, `empty`), `volume`, `area`, `center`, `bbox` {`min`, `max`} (in the component's coordinates), `faces`, `edges` (counts); with `"volumes": true` only `volume` (cheaper); with `"versions": true` also `version`, the shape's version as 32 hexadecimal digits, which changes whenever the body's shape does (mitcad#689: MCP's command results list the bodies a command changed); with `"bbox": true` also `bbox` without the other properties (mitcad#714: the boxes in MCP's `changes`), measured beside each other, except for the bodies `bbox_known` names ({uid: version}) at their current versions (mitcad#2021: MCP's snapshot after a command measures only the bodies it added or changed) |
| `profiles` | `hashes`, `sketch` (optional, mitcad#1269: a sketch's uid or name, as [Feature names are not unique](#feature-names-are-not-unique-mitcad1107) reads it; only that sketch's regions; a name or uid no sketch has is refused), `measures` (optional, mitcad#1587: each region's `area` and `center`; MCP asks for them), `point` (optional, `[u, v]` in sketch coordinates, mitcad#1587: only the region that holds it) | `sketch`, `sketch_name`, `component` (mitcad#3642: the sketch's component, `C0` for the root's; the profile commands take a region by themselves only of the active component), `region`, `consumed` (an extrude uses it), `face_bounded`: true when an implicit supporting-face boundary participates; `outline` (mitcad#2194: whether the region is in its sketch's outline set, false for a hole's disc; left out for a face-bounded region and for a sketch whose closed curves cross) and `curves_cross` (true on every region of a sketch whose closed curves cross, see [The outline set](#the-outline-set-mitcad2194)); with `"hashes": true` also `hash` (16 hex digits of the region's geometry and sketch frame: the same while the profile's face would be the same); with `"measures": true` also `area` (mm², the outer loop less the holes, exact on its curves: lines, arcs, circles, ellipses, elliptical arcs and splines, mitcad#3714) and `center` (its centre of area, `[u, v]`, exact too); `point` decides on the curves themselves (a point 1e-6 mm inside a curved edge is found), see [Exact profile measures](#exact-profile-measures-mitcad3714) |
| `faces` | `body`; `geometry`, filters `surface`, `min_area`, `max_area`, `normal`, `normal_tolerance`, and `offset`, `limit` ([Faces and edges with geometry](#faces-and-edges-with-geometry)) | per face: `names`, `surface` (`plane`, `cylinder`, …), `area`; with `"geometry": true` also its surface's geometry and `bbox`; with a filter, `offset` or `limit` an object: `total`, `offset`, `faces` (each also with `index`) |
| `edges` | `body`; `geometry`, filters `curve`, `min_length`, `max_length`, `radius`, `between`, and `offset`, `limit` ([Faces and edges with geometry](#faces-and-edges-with-geometry)) | per edge: `name`, `curve` (`line`, `circle`, …), `length`; with `"geometry": true` also its curve's geometry and `bbox`; with a filter, `offset` or `limit` an object: `total`, `offset`, `edges` (each also with `index`) |
| `dependents` | `uid` | `dependents`: `uid`, `name` of the features that refer to it, directly or through others, in timeline order (what `delete_feature` with `dependents` deletes too); a cut-scope exclusion is no reference, so a cut that only excludes the feature's component or body is not listed (mitcad#1236) |
| `can_reorder` | `uid`, `index` | `ok`, and `error` (the reason `reorder_feature` would give) when not |
| `sketch` | `uid` | see [Sketch commands](#sketch-commands) |
| `threads` | `cosmetic` (optional, false: only the cosmetic threads, the ones the view draws; a modelled thread is in the geometry, and measuring its face cost a design with modelled threads 0.3-0.6 s each time the window showed it, mitcad#878) | threads on the bodies (thread features and tapped holes): `feature`, `name`, `body`, `face`, `standard`, `designation`, `class`, `right_handed`, `modeled`, `major_diameter`, `minor_diameter`, `pitch`, a multi-start thread's `starts` and `lead` (mitcad#893), a tapped hole's thread along part of its wall its `depth` (mm from the hole's start: its offset and length, as the hole's callout gives it; the drawing sheet's hole callouts write it, mitcad#3310), and from the face `internal`, `radius`, `start`, `end` (points on the axis where the thread begins and ends; a cosmetic thread's end chamfers move them to where their cones meet the cylinder). A modelled thread whose crest lies on its face leaves pieces of the face between its grooves, and the face at the marker is measured. A modelled thread feature whose crest lies off its face (a class's diameters, a radial clearance) takes or covers all of the face along its part, leaving nothing of it (over the whole face) or only what lies outside the part, which does not show where the thread runs: it is listed with the face measured on the body before the feature, as long as the faces it made from it are on the body, and its end chamfers move `start` and `end` to where their cones meet the crest (mitcad#433, mitcad#628). A tapped hole's modelled thread whose crest lies off its wall (a radial clearance) is listed on the wall as the hole measured it before cutting the thread, as long as the thread's faces made from it are on the body (mitcad#436, mitcad#628); a result stored before mitcad#628 keeps only the walls left without any piece, and a part's wall in it is measured at the marker. A tapped hole's cosmetic thread is listed on every copy of its wall too, a mirror's or a pattern's (`F7:inst1(F3:hole0.wall)`, copies of copies and mirrored bodies too): under the hole's `feature` with the copy's `body` and `face`, its size, class, hand and part as the hole's, measured on the copy's wall from the copy's start (mitcad#2501); a modelled one's copies are in the geometry and are not listed. A cosmetic thread feature is listed on the copies of its faces the same way (`F6:inst1(F4:side(c1))`, mitcad#2537): under the thread's `feature` with the copy's `body` and `face`, its size, class, hand, part and end chamfers as the thread's, measured on the copy from the copy's own end, for the copies of a mirror or pattern whose features include the thread (or a mirror or pattern that does), or of a mirror or pattern of bodies or faces after the thread; a copy made without the thread (its feature mirrored alone, the body mirrored before the thread) is listed under no thread. A copy that a thread feature threads itself (a hole's wall's too) is listed under that feature only. Copies are listed in the order of their names |
| `thread_sizes` | `standard` (`iso_metric`, `unified`, `whitworth`, `npt`, `tyre_valve`, `forming_screw`, `trapezoidal`, `iso_taper` or `custom`; all when left out) | `standards`, ISO metric first, then Unified, Whitworth (bolt sizes, then the pipe sizes `G 1/4`), NPT, tyre valve, forming screw and trapezoidal threads (`Tr8x1.5`, the preferred pitch first), ISO 7-1, and last `custom` (mitcad#893: `"custom": true`, no sizes and no classes; its size is given): `standard`, `title` (the thread type's name), `default` (true for ISO metric), `sizes` (smallest first: `size` as the table names it, `10`, `1/4`, `#10`; `major_diameter` mm; `designations`, the coarse pitch or UNC first, each one `thread` and `hole` accept), `classes_external`, `classes_internal`, `default_class_external` (6g, 2A, Medium, Standard, 7e), `default_class_internal` (6H, 2B, Medium, Standard, 7H); a taper pipe thread's size also `tap_drill` (mm: the minor diameter of the internal thread its effective length into it, NPT's L2 and ISO 7-1's gauge length, mitcad#733) |
| `thread_chamfer` | `designation`, `standard` (`iso_metric` when left out), `internal` (false when left out); for `custom` (mitcad#893) `major` and `pitch` instead of `designation` | the size's default end chamfer ([thread](#thread), mitcad#304): `diameter` (mm, from the size table), `angle` (45, degrees to the axis) |
| `named_views` | | in the order added: `name`, `eye`, `target`, `up`, `perspective` (when true), `orthographic_faces` (when true), `height` |
| `recompute_times` | | the features the last recompute evaluated (cache hits left out), in timeline order: `uid`, `name`, `type`, `ms` (wall time of its evaluation); and `ms`, their sum |
| `changes_since_saved` | | `known` (the state last marked saved is on the undo or redo stack, or is this one), `steps`: oldest first, the labels of the undo steps made since (`Change d3`), or `Undo <label>` for those undone since, leaving out those that changed only the display state; empty when nothing else changed or not known (never saved, a step dropped by a new command after undo) |
| `report` | | `timeline` and `bodies` with properties; with components also `components` and `instances` (with properties) |

### Queries > Analysis queries

- `Document::analysis(query, json)` (C++ `analysis`) answers
  `properties`, `measure`, `interference`, `section`, `compare_step` and
  `datums` as text (`mitcad-cli`) or pretty JSON.

### Queries > Physical Properties' extent

The `properties` query places the bodies as the design places them and
also gives each body's overall size and its topology, and their totals
(`physical_extent.rs`):

- **Placed bodies** (mitcad#1110): a body counts once per occurrence that
  places it, as the [Center of Mass](commands-2.md#center-of-mass) query counts it.
  `bodies` has one entry per placement, in the document's order of the
  bodies and the assembly's order of the occurrences; the entry of a
  body of a component has `occurrence`, the path's name (`Arm:2`,
  `Frame:1/Arm:2`), and the root's bodies have none. Each entry's
  `center_of_mass`, `inertia` and `principal_axes` are in the design's
  coordinates, moved and turned by its occurrence (mass, volume, area and
  the principal moments do not change with a rigid placement), and its
  `material` and `density` are what the body has on that occurrence
  path: its own material, else the nearest component default up the
  path, else the root's, else none (`no_material`, no mass, mitcad#1817).
  Each body's properties are computed
  once per density. A body asked for in `bodies` and also in a component
  of `components` counts once per occurrence. The total adds every entry,
  so a component placed twice counts twice; over every body (neither
  `bodies` nor `components`, every body of a material) its `mass`,
  `volume` and `center_of_mass`
  are the `center_of_mass` query's. A body that no occurrence places (a
  component placed nowhere) has one entry, in its own coordinates; the
  `center_of_mass` query leaves it out.

- `bbox` {`min`, `max`, `size`}: the axis-aligned box along the design's
  axes, of the body at its entry's placement; the total's is the box
  around all the entries'.

- `faces`, `edges`, `vertices`: how many distinct faces, edges and
  vertices the body has (`Kernel::topology_counts`: an edge two faces
  share counts once, a seam edge once); the total's are the sums over the
  entries, a body counted once per placement (as its mass is). A **mesh body** (STL,
  OBJ, an imported model's mesh) has its box but no counts: its faces are
  groups of triangles, not faces on surfaces, so the three fields are
  left out, and the total sums the other bodies (it has no counts when no
  body has them).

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

- A kernel without boxes or topology counts leaves the fields out.

- The text answer (`Document::analysis`, `mitcad-cli`) names an entry's
  occurrence after the body (`Body1 (F4.b0) in Arm:2: Steel, …`) and adds
  a body's `bounding box [min] to [max], size X x Y x Z mm` and `F faces,
  E edges, V vertices`, and the totals' before the `Total:` line.

### Components and occurrences > Component commands and queries

| Query | Fields | Result |
|---|---|---|
| `components` | | `active`; `design_preset` (`hybrid`, `assembly`, `part` or null, [Design presets of new and closed designs](#design-presets-of-new-and-closed-designs-mitcad3547)); `components` (the root first): `uid`, `name`, `created_by`, `link` (path), `library` (a library part's record, or null), `features`, `bodies`, `occurrences` (count), `policy` ([Design policy](commands-2.md#design-policy)); `occurrences`: the tree from the root, each `uid`, `name`, `path`, `component`, `transform` (rows, in the parent, at the marker), `world` (4x4 into the design; inside a flexible occurrence where it is for that one), `grounded`, `visible`, `children`; a flexible occurrence also `flexible` and `joint_values` ([Flexible subassemblies](#flexible-subassemblies-mitcad1793)) |
| `instances` | `properties`, `hidden` (default false) | the bodies as placed: `path` (occurrence uids), `occurrence` (path name, empty for the root's), `component`, `component_name`, `body`, `name`, `visible`, `transform` (4x4); with `properties` the placed body's `volume`, `area`, `center`, `bbox` |

## Print service check

| Query | Result |
|---|---|
| `print_service_check` | Optional `bodies` (uids) and `components` (uids or names, or `{"component", "occurrence"}`, as the `properties` query takes them: a component's bodies with its sub-components'); every body of the design when both are left out. Answers `printable` and `not_printable` (body uids), `bodies` (one per body: `body`, `name`, `component` and `component_name` (none for the root's), `printable`, and `places`, one per occurrence path that places it: `path` (`O1/O4`, none for the root's), `path_name`, `printable`, and for a place that is not printable `component`, `component_name` and `library` of the part that forbids it and its `message`), `parts` (each non-printable part's placement once: `component`, `component_name`, `occurrence` (its path by names), `library`, `designation`, `license`, `message`), `components` (those asked for) and `message` |

## URDF

- The `inertial` combines the bodies' masses, centres and inertia as
  `properties` gives them (parallel axes), turned into the link's frame.
  Bodies without a material use the default material's density, counted
  in one warning. A link without bodies weighs 1e-6 kg (1e-9 kg·m²).

## Physical Properties in metric or imperial units

The `properties` query gives, besides its fields above:

| Field | Meaning |
|---|---|
| `units` | The design's unit system, `metric` or `imperial` (inches, feet, yards, miles and mils make a design imperial): the units the Properties window shows by default |
| `material_properties_by_units` (each body with a material) | `{metric: [...], imperial: [...]}`: the rows of `material_properties` (`{key, name, group, text}`) written in each unit system, temperatures in the query's `temperature` (the preferred unit) in both; `material_properties` itself stays in the design's system |

## Decimals of physical properties

- **The `properties` query** (Physical Properties) answers `decimals`
  when the design has them; the window then shows the mass, volume and
  area of its summary, its table's rows and a body's details with them
  (density, principal moments, lengths and points keep theirs).

Tests: `core/model-tests/drawing/src/physical_decimals_tests.rs` (the
command, its query, undo, the file, the `properties` answer, the title
block's worked-out and stored mass, a weighed note, a computed volume
field, the exported sheet; mitcad#3370: area and volume parameters in a
title field beside lengths, a parts list's Mass column, both exported),
`core/model-base/src/properties.rs`
(`physical_decimals_tests`). The window:
[app/COMMANDS.md](../../../app/COMMANDS.md#decimals-of-physical-properties-mitcad3189).

## Bill of Materials editing

Each `parts_list` row (every view) of one owner has `owner`: its
component's id (`C3`, shared by its occurrences) or, for a body listed on
its own, the body's (`F7.b0`); and `edit`: `part_number`, `supplier` and,
in `properties`, each column's key, each the `{set, key}` to
`set_property` with that owner (the set the owner stores it in, its own
sets first; else the set `Set/Key` names; else the set the design keeps
that key in; else `Identity`), or null for a value worked out or a
library's alone (`Computed`, `Library`, `Mass`, `Designation`, `Version`…),
which stays read-only. A row combining several owners (Group identical
parts) has `owners`, their count, and no `edit`.

## Import Template…: a drawing template read from a file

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

### Component libraries > Library parts

| Query | Result |
|---|---|
| `library_parts` | `parts`: `component`, `name`, `linked`, `occurrences`, `library` (as recorded), `version` (`v1.0.0 (3f9a2c1)`) |
| `installed_libraries` | `libraries` (mitcad#2691): each library on this computer at its newest version, never fetched: `id`, `name`, `url`, `rev`, `label`, `components` (`id`, `name`, `category`, `configurable`, `options`, `published`, `rows`, `default_row`) |
| `parts_list` | `rows`, one per component other than the root in the order they were made: `component`, `name`, `designation` (a library part's, else the name), `quantity` (how many times the design places it, through every occurrence of the components it is in), `linked`, `library`, `version`, `config`, `license`, `authors`, `url` (with `properties`, a list of keys `Key` or `Set/Key`: each row's `properties`, the text of each key's value or null; [Properties](#properties)) |

## Properties

| Query | Fields | Result |
|---|---|---|
| `property_sets` | `body`, `occurrence`, `component` (at least one; the component follows from the occurrence or the body), `computed` (also the computed values) | `levels`, the given ones most specific first: `level` (`body`, `occurrence`, `component`), `owner`, `name`, an occurrence's `component`, `sets`: `name`, `properties`: `set`, `key`, `type`, `base`, `value` (as stored), `text` (in the shown unit, `1.2 m`), `unit`, `source`, `read_only` (computed), `inherited`, `overrides`, `edited`, `source_value` (the source's value as text, where it differs), `choices` (an own type's values as text), `standing` (true on a component's empty `Identity/Part number` and `Identity/Description` rows: listed while the component stores no property of that key in any set, never stored, not on the root, an occurrence or a body; mitcad#2138) |
| `property_types` | | `standard` (the standard types' names), `types`: `name`, `base`, `values` (`value`, `text`), `unit`, `default`, `description`, `uses` |
| `property_search` | `text`: `Key` or `Set/Key`, with a comparison `=`, `!=`, `<`, `<=`, `>`, `>=` (numbers and dates in order, quantities in units: `Mass > 10 kg`) or `~` (contains), or without one (the key is there) | `matches`: every component, occurrence (with its inherited values) and body at the marker with a matching property, in that order: `level`, `owner`, `name`, `component`, `set`, `key`, `text`, `inherited`. Computed values only when the search names one |

The `properties` query of this API is a different one: the bodies'
physical properties ([Analysis queries](commands.md#analysis-queries)).

The design file keeps the own types as `property_types` and the stored
properties as `properties`, one entry per owner (`owner`, `sets`: `name`,
`properties`: `key`, `type`, `value`, `source` unless `user`, `imported`,
`unit`), only for owners the design has (a deleted component's are left
out). Copies of components, and a design placed as a component, bring
their components', occurrences' and bodies' properties (another design's
root's become the new component's) with the own types they use.

## Materials

- **What a body is made of:** its own material, else the default material
  of the nearest component up the occurrence path that places it (its
  own component first), else the root's, else steel. Without a path (a
  body's mass in `properties`, `print_estimate`, the computed `Material`
  property) the body's own component and the root count. That last
  steel is no body's material (mitcad#1817): Physical Properties
  (`properties`), the computed properties, the Center of Mass marker, the
  parts list's and drawing tables' material columns and a drawing's title
  block (MATERIAL, MASS) say a body without a material has none (`No
  material`, or nothing) and give it no mass, nor its component or the total while
  it has such a body; the marker leaves it out and says how many it left
  out. Only print analysis gives such a body the print default (below).

| Command | Fields | Result |
|---|---|---|
| `create_material` | `id` (the next free `custom<n>` when left out), `name` (`Material 1`, `Material 2`, ... when left out, never `New …`, mitcad#828; a copy `<its source's name> (copy)`, `(copy 2)`, ..., a copy of a copy counted on from its source's name, mitcad#655, mitcad#828; free among the design's and the libraries' names), `density`, `appearance`, `filament`, `class` (`metal`, `plastic`, `fdm_plastic`, `resin`, `wood` or `other`, mitcad#655, mitcad#1102, mitcad#1552: stored on the material, but `plastic` for `fdm_plastic` when the material has print settings, which make it an FDM plastic anyway; left out, a copy keeps its source's class and a new one is stored as worked out, see `library_items`; a new `wood` one without `appearance` or `appearances` gets the class's look, `wood_oak`, mitcad#1552), `based_on` (a material whose fields it starts from, by id, or a library's item `{library, id}`: Duplicate, with the appearance it carries; 1 g/cm³ and nothing else without it), `version`, `origin`, `project`, `properties`, `reference` and `dataset` ([Material properties](#material-properties)); with `library` see *Items where they live* ([Print profiles](#print-profiles)) | `id`; undo step `Create Material Acme PETG` (with a library item's appearance, one step) |
| `edit_material` | `id`, and the fields that change: `name`, `density`, `appearance` (null: none), `filament` (its keys are set, a key with null removed), `class`, `version`, `origin`, `properties`, `reference` ([Material properties](#material-properties)); with `library` see *Items where they live* ([Print profiles](#print-profiles)) | undo step `Edit Material Acme PETG` unless nothing changes; a built-in one is refused (`create_material` with `based_on`, or with its id, makes one the design can change) |
| `delete_material` | `id`; with `library` see *Items where they live* ([Print profiles](#print-profiles)) | `bodies` and `components` that named it: they use the built-in of the same id when the deleted one took its place, else none of their own; undo step `Delete Material Acme PETG` |
| `set_component_material` | `component` (uid, `C0` the root, or name), `material` (an id, or null: none of its own), `library` (`base`, `user`, `project`: `material` is that library's item), `project` | undo step `Set Default Material of Arm` unless nothing changes; a library's item is copied in first (or the design's copy of it reused) in the same step |
| `set_body_material` | `uid`, `material`, `appearance`, `library`, `project` | as `set_component_material` with a library; see [Visibility and display](commands.md#visibility-and-display) |

## Tables on drawing views

`add_drawing_annotation` takes a table's place, `at` (its upper left
corner on the sheet, mm; needed), and `table`, its settings:

- `columns`: the columns shown, in order. A hole table's: `tag`, `x`,
  `y`, `size` (`Ø6.6`, with a counterbore or countersink), `depth`
  (`THRU` or the depth), `thread` (the designation, `-` without). A
  parts list's own: `item`, `quantity`, `name` (a library part's
  designation, else the component's name), `part_number` (the parts
  list's: the component's own `Part number`, else its library or BUILD
  entry's, mitcad#2138), `description`
  (the property `Description`), `material` (the computed `Material`);
  any other column is a property of the components, `Key` or
  `Set/Key`, as the `parts_list` query's `properties` give them (its
  header the key in capitals). Left out: all of a hole table's; `item`,
  `quantity`, `name`, `description`, `material` of a parts list's.

## Center of Mass

- **Placed bodies.** The query counts the bodies the `properties` query
  counts, each once per occurrence that places it, at the occurrence's
  place in the design and with the material it has there: its own, else
  the nearest component default up the occurrence path, else the root's;
  a body with none has no mass and is left out (mitcad#1817), never
  steel. Each body's properties are computed once per density and
  their centers moved by the placements, so a component placed twice
  counts twice and moving a component moves the center. It is the
  `properties` query's total over every body when every body has a
  material (mitcad#1110): both walk
  the bodies' placements the same way and give each the same material
  ([Physical Properties' extent](commands.md#physical-properties-extent-mitcad1095),
  placed bodies); only a body that no occurrence places counts in
  `properties` and not here. A body the kernel cannot measure
  fails the query with its name.

## Read-only BOM grouping

`{"query":"parts_list","group_identical":true}` returns the Bill of
Materials with equal measured parts combined; `group_identical` defaults to
false. Single-body components have component rows; root bodies and the bodies
of unstructured multi-body components have `body` rows instead of also being
counted as a component row. Explicit feature-created, linked and library
parts retain their component identity (including multi-body parts and their
separate purchased-item rows). So does a component with a part number of its
own (the row's `part_number`: Identity › Part number, which Insert ›
Component from Web sets from the file's name, or a library or BUILD part's;
mitcad#1663): it is one row with `body` null and its quantity by its
placements, whatever its body count, so a downloaded bearing of nine bodies is
one bearing. A multi-body component without a part number keeps a row per
body. Bodyless component rows remain available, and purchased items
remain separate. Each row has `group_names` for the source names and its
summed `quantity`. Existing library, supplier and requested `properties`
columns come from the first source. Grouping is a query only: it changes no
saved state, body or undo item. The model's internal component/library list
and the BUILD cut list retain their existing contracts.

## How volumes and areas are computed

Every volume, area, centre of mass, mass and inertia a query gives comes
from one integration of the body's faces in the geometry facade (the
analysis library's `volume_properties` and `surface_properties`,
mitcad#140): the `bodies` and `instances` queries' `volume`, `area` and
`center`, `properties` (Physical Properties: `volume`, `area`, `mass`,
`center_of_mass`, `inertia`), `measure`'s `volume` and `area`,
`section`'s `area`, `interference`'s `volume`, the BOM's and the
reports' masses and volumes, the print estimates ([Print analysis](commands-2.md#print-analysis) and
the Make tab's), the design checks (`"volume"`, `"area"`) and the
imports' reports. So the same body gives the same value everywhere.

## Material properties

A material's mechanical and thermal properties, their units, the bundled
material dataset and materials as JSON and CSV files (mitcad#1213;
`core/model/src/material.rs`, `material_units.rs`, `material_dataset.rs`,
`material_exchange.rs`, `document/material_import.rs`,
`api/materials.rs`). The properties are data: no analysis uses them yet;
they are shown on the material, in Physical Properties (`properties`)
and in a parts list, and carried by the design file, the libraries and
the files below.

- **Properties:** a material's `properties` holds the values given, in
  the model's units: `youngs_modulus` (MPa, above 0), `poissons_ratio`
  (above -1, at most 0.5), `yield_strength` (MPa, above 0),
  `tensile_strength` (MPa, above 0, the ultimate one, mitcad#3353),
  `max_service_temperature` (°C, above absolute zero),
  `thermal_expansion` (the coefficient, µm/(m·°C)) and `thermal_conductivity` (W/(m·K), above 0, mitcad#3277); Mechanical the first
  four, Thermal the last three; and `stress_strain_curve` (mitcad#3353,
  Mechanical), the curve of a tensile test as `[strain, true stress in
  MPa]` points from the yield point on: the strain the total strain
  without a unit, the strains growing from point to point, the stress
  never falling, the first above 0, at most 500 points (the form of the
  nonlinear studies' plastic `curve`); an empty list or `null` takes it
  away, and a change gives it whole. A value not given is left out, never 0;
  designs and library files from before have none and read as before.
  `create_material` and `edit_material` take `properties` with the values
  that change (`null` takes one away; an unknown key is refused). The
  **printing** values are the print settings' own (no second set): the
  extruder temperature is the filament's `temperature`, the bed
  temperature its `bed_temperature`.

| Query | Fields | Result |
|---|---|---|
| `material_units` | `units` (`metric` or `imperial`: the design's when left out), `temperature` (`C` or `F`, the preferred unit when left out) | `units`, `temperature`, `quantities` (`density`, `stress`, `temperature`, `expansion`, `ratio`: each `{symbol, scale, offset}`, a value in the model's unit shown as `value * scale + offset`: psi's scale is 145.0377), `properties` (`{key, name, group, group_title, quantity, unit}` in their order), `curves` (mitcad#3353: the stress–strain curve, `{key, name, group, group_title, strain_name, stress_name, strain_quantity, stress_quantity, unit, max_points}`, `unit` its stresses'), `printing` (the print settings' `temperature` and `bed_temperature`: `{key, name, quantity, unit}`) |
| `material_dataset` | `search` (words each found material's name, material, grade or id holds, any case; all when left out) | `name`, `license` (the third-party dataset's), `caution` (that the values are typical), `sources` (`{name, license}` of each part: `material-properties dataset`, `Apache-2.0`; `MitCad wood and panel materials`, `MIT`; mitcad#1552), `count` (all its materials), `materials`: `{id, name, class, density, properties, filament, reference}` in the model's units |
| `export_materials` | `format` (`json` or `csv`), `ids` (the design's and built-in materials; the design's own when left out and no `materials` are given), `materials` (materials given whole, as `materials` or `library_items` list them: a library's items), `units` (the design's when left out), `temperature` (the preferred unit when left out) | `text` (the file), `count`, `format`, `units`, `temperature` |

`properties` (Physical Properties) takes `temperature` too and gives each
body with a material `material_properties`: `{key, name, group, text}`
for each value given (`group` `mechanical`, `thermal` or `printing` for
the print settings' extruder and bed temperature; a stress–strain curve,
mitcad#3353, after the mechanical values as its first and last point,
`250 MPa at a strain of 0.00125 to 360 MPa at 0.05`), its text in the
design's units (`29007500 psi`, `212 °F`). A parts list's column named by
a property's name or key (`Young's modulus`, `yield_strength`) or
`Density` shows the row's material's value, in the design's units with
temperatures in the preferred unit: a body's material,
a component's when all its bodies share one (without bodies its default
material); a stored property of the component of that name comes first.

## Bill of Materials kinds and the Sheet Metal list

Kind is usable wherever properties are: a `parts_list` query's
`properties` column (`Kind`), a drawing parts list's column (`Kind`,
sortable as any column), `property_search` (`Kind = Sheet part`).

## BOM Structure and the Bill of Materials' views

A filtered answer adds `bom_structures`, the filter as read. A view's rows
are those of the list (the same fields and `properties` columns) for each
component it lists, with `level` (1 right below the design; deeper in the
structured view), `item` (`2`, `2.1`; null for a Reference), `quantity`
(how many its parent holds in the structured view, how many the whole
design needs in the parts-only view; 0 for a Reference), `placed` (how
many times it is placed there, a Reference's too), `bom_structure`, and
`mass` (kg; null while a body has no material) and `volume` (mm³) of one:
its own bodies and those of what it holds, References left out. The
design's own bodies are rows of their own after its components. The answer
adds `view` and `totals`: `quantity` (the rows' quantities), `mass` and
`volume` of the whole design, References left out. The parts-only view
lists the hardware to buy for printable bearings (mitcad#577) too, each a
numbered Purchased item. `group_identical` combines equal parts in the
views too ([mitcad#2215](commands.md#group-identical-parts-in-the-bill-of-materials-views-mitcad2215)).
