{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "components",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/components.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/components.json)

Components and occurrences \> Component commands and queries

## Native reference text

Components and occurrences > Component commands and queries

| Query | Fields | Result |
|---|---|---|
| `components` | | `active`; `design_preset` (`hybrid`, `assembly`, `part` or null, [Design presets of new and closed designs](#design-presets-of-new-and-closed-designs-mitcad3547)); `components` (the root first): `uid`, `name`, `created_by`, `link` (path), `library` (a library part's record, or null), `features`, `bodies`, `occurrences` (count), `policy` ([Design policy](commands-2.md#design-policy)); `occurrences`: the tree from the root, each `uid`, `name`, `path`, `component`, `transform` (rows, in the parent, at the marker), `world` (4x4 into the design; inside a flexible occurrence where it is for that one), `grounded`, `visible`, `children`; a flexible occurrence also `flexible` and `joint_values` ([Flexible subassemblies](#flexible-subassemblies-mitcad1793)) |

Options of inserted components

| Query | Fields | Result |
|---|---|---|
| `components` | (mitcad#2691) | a component with options whose source keeps values per occurrence: `per_occurrence` ({parameter: text}); one with variants: `variants` (`name`, the Browser entry's; `components`, the family in the design's order) |

#### Commands > Visibility and display > Transparent bodies and occurrences

- The `bodies` query lists `"transparent": true` for a body set so, the
  `components` query's occurrences `"transparent": true` for an
  occurrence set so, and the `instances` query `"transparent": true` for
  a placed body that is transparent itself or lies in a transparent
  occurrence (left out otherwise). The design file keeps
  `"transparent": true` on the body and on the occurrence (left out when
  false). A copy of an occurrence (Paste) starts opaque, as it starts
  shown; Paste New copies the transparency of the occurrences inside it.
  The design comparison lists a change as `transparent` or `opaque`.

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

| Query | Fields | Result |
|---|---|---|
| `datums` | `origin` (also the origin datums) | per datum: `uid`, `name`, `type` and its geometry; `display_size` where set; a construction plane's or axis's `drawn` (where the application draws it: `rect` or `segment`, `source`, `size`; [Display size of construction planes and axes](#display-size-of-construction-planes-and-axes-mitcad1748)) |
| `datum` | `uid` (`F3` or `xy`) | `type` `plane`: `origin`, `normal`, `x_axis`, `y_axis`; `axis`: `origin`, `direction`; `point`: `point`; `display_size` and `drawn` as `datums` gives them |
| `properties` | `bodies` (default all), `components` ([Physical Properties' extent](#physical-properties-extent-mitcad1095)), `density`, `densities` {uid: g/cm³} | `bodies`, one entry per placement of a body ([placed bodies](#physical-properties-extent-mitcad1095)): `uid`, `name`, `occurrence` (a body of a component), `material`, `density`, `no_material`: true when no material is set for it anywhere (the built-in default gives `material`, `density` and `mass`; mitcad#1816), `component`, `component_name` and `component_bodies` (the body's component, its name and its own body count; not for the root's bodies), `path` (the occurrence path by uids, `O1/O4`; not for the root's bodies), `part` (a placed part's body: its definition with the values and the body's index as text, the same for equal parts), `volume`, `area`, `mass`, `center_of_mass` (design coordinates), `inertia` (3 × 3, at the centre of mass, along the design's axes), `principal_moments`, `principal_axes`, `bbox` {`min`, `max`, `size`} along the design's axes, `faces`, `edges`, `vertices`; `total`: `volume`, `area`, `mass`, `center_of_mass`, `inertia`, `bbox`, `faces`, `edges`, `vertices`; with `components` also `components`: `uid`, `name`, `occurrence` |
| `measure` | `a`, `b` (optional) selections | `a`, `b`: `kind` and `volume`, `area`, `length`, `point`, `circle` {`center`, `axis`, `radius`, `sweep`}, `axis` {`origin`, `direction`} (*Measure with axes*), `plane` {`origin`, `normal`} of a planar face or a datum plane (the middle of the face on its plane, the normal out of the material; mitcad#714) as they apply; with `b` also `between`: `main` (`"offset"` or `"distance"`), `main_points` (the main dimension's two endpoints), `distance` (the finite shapes' minimum), `on_a`, `on_b`, `inside`, `angle` (null unless both have a normal, a direction or an axis), `offset` (only for two parallel planes, *Measure in the design*), `axis_distance`, `axis_points`, `center_distance` (*Measure with axes*) |
| `interference` | `bodies` (default all; each a body uid, every placement of the body, or `{"body", "occurrence"}`, the body where that occurrence path places it, by ids or names; [mitcad#2685](#interference-where-the-design-places-the-bodies-mitcad2685)), or `name` (a kept interference check: its bodies, all when it has none; [mitcad#2664](#interference-checks-kept-in-the-document-mitcad2664)), `min_volume` (mm³, default 1e-6) | `bodies` (count of the placements checked), `pairs`: `a`, `b` (body uids), `names`, `volume`, and where a component places either body `occurrences` (the two paths by ids, `""` for a root body) and `occurrence_names` (the same by names); `warning` (text for an agent) when no `bodies` were given and the design's bodies make more than 1000 pairs ([Long analyses bounded](#long-analyses-bounded-mitcad2577)) |
| `section` | `plane`, `bodies` (default all), `world` (default false) | `plane`, per body `edges`, `faces`, `length`, `area`, `clip`, and the totals with `cut`, `kept` and `removed` ([Section Analysis past every body](#section-analysis-past-every-body-mitcad824)) |
| `compare_step` | `file`, `bodies`, `step_body` (name or index), `samples`, `fuzzy`, `max_deviation`, `max_relative`, `booleans_above` (mm, default 0: the volume booleans are left out when every point was sampled and none lies farther than this from the other side; of nearly coincident bodies they are slow, mitcad#2373) | `step_bodies`, `volume`, `step_volume`, `volume_only_mitcad`, `volume_only_step`, `relative_difference`, `max_deviation`, `mitcad_to_step` and `step_to_mitcad` {`max`, `rms`, `at`, `samples`} (exact distances of points sampled on one side's faces from the other side's faces, edges and vertices; each face's projection is set up once for all the points, so that lofted faces of hundreds of spans take seconds, not minutes, mitcad#2595), `bounds_difference`; with limits `pass` and `exceeded` |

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

### Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `create_component` | `name` (optional), `transform` (optional), `activate` (default true), `policy` (optional: a preset name or settings, [Design policy](commands-2.md#design-policy)) | `component`, `occurrence`, `name`; `placed_in`, `instead_of`, `placement_warning` when it went beside an active component that takes no components ([Design policy](commands-2.md#design-policy)) |
| `components_from_bodies` | `bodies` | `components`: `feature`, `component`, `name` |
| `activate_component` | `component` (uid or name; `C0` the root), `opening` (default false: one undo step; true: as the document opens, mitcad#426, with no undo step and no new revision, so the document stays as modified as it was and nothing is recomputed; the application activates again the component a design read from a file stores as active, mitcad#1678, which checks it can still be active, and the root of an import) | `component`; with `opening` also `previous`, the component that was active |
| `rename_component` | `component`, `name` (unique); or `formula` instead of `name`: a text formula the name follows ([Names by formulas](#names-by-formulas-mitcad3861)) | `renamed_body`: `uid`, `name` of the body renamed with it, or null (always null with `formula`); with `formula` also `name` |
| `ground_occurrence` | `occurrence`, `grounded` (default true) | |
| `set_occurrence_flexible` | `occurrence`, `flexible` (default true) | `flexible`; its component's joints move in its parent for it alone, and its free parts are placed there by the parent's joints alone ([Flexible subassemblies](#flexible-subassemblies-mitcad1793)) |
| `set_occurrence_visible` | `occurrence`, `visible`, or `expression` (a condition; [Bindings](commands-2.md#bindings-values-from-expressions)) | |
| `set_occurrence_transform` | `occurrence`, `transform`, `capture` (default false) | `feature`: the capture, or null |
| `copy_occurrence` | `occurrence`, `transform` (optional) | `occurrence`, `name` |
| `paste_new` | `occurrence`, `transform` (optional) | `component`, `occurrence`, `name` |
| `delete_occurrence` | `occurrence` | `deleted`: features; `notices` for the cut-scope exclusions it dropped. What a joint that goes with it placed stays where it is (mitcad#1811), a move of it on the timeline taken into account |
| `insert_component` | `path` or `library` ([Component libraries](commands-2.md#library-parts)), `link` (default true), `transform`, `name`, `base` (directory of relative paths), `mount` (placed by a mount frame instead of `transform`, [Mount frames](commands-2.md#mount-frames)), `parameters` (linked with options, [Options of inserted components](commands-2.md#options-of-inserted-components)), `config` (with `path`, linked: a row of the design's configuration table, alone or with `parameters`; an unknown row is refused with the rows; not with `library`, whose row is `library.config`), `copy_into_project` (default false: a linked file outside the project copied into it first, [Linked designs from outside the project](commands-2.md#linked-designs-from-outside-the-project-mitcad1719)) | `component`, `occurrence`, `name`, `bodies` (the new component's), `frames` (its mount frames: `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `feature` (the joint origin), `occurrence`), `joint` and `joint_name` (a mount placement's, else null), `mount` (what the placement did, as `mount_preview` answers); with `parameters` also `moves` and `refused`; with `copy_into_project` also `copied` |
| `update_links` | `base` (optional) | `messages` |
| `reparent_occurrence` | `occurrence` (path from the root), `parent` (path; empty: the root), `with` (more paths of the same parent that go along, mitcad#1847) | see [Moving an occurrence to another parent](commands-2.md#moving-an-occurrence-to-another-parent) |

- Design file (version 2 and later), when there are components:
  `root_component` (the root's name when renamed), `components` (`uid`,
  `name`, `created_by`, `link`), `occurrences` (`uid`, `component`,
  `parent`, `number`, `transform` rows unless the identity, `grounded`,
  `"visible": false`), `active_component`, and a feature's `component`
  when it is not the root. Files without them load with every feature in
  the root component.

### Joints > Flexible subassemblies

- **Where the occurrences inside it are.** Each placement inside a
  flexible occurrence is kept for that occurrence alone, in its
  component's coordinates; the occurrence's own placement (what the other
  occurrences show) stays. The instances (`instances` query, display,
  exports), path placements (`joint_frame`, joint origins, contact sets'
  bodies) and the `components` query's `transform` and `world` use them;
  its tree entry of a flexible occurrence has `flexible` and
  `joint_values` (per joint uid, the motions' values for it).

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
per outcome: `parametric`, `partial`, `fallback`, `skipped`) and
`report`: per design `parameters` (imported, as values, renamed,
skipped, mismatched), `items` (`index`, `name`, `type`, `outcome`,
`features`, `verified`, `note` (the agents' text, with the sketch's ids)
and `note_message` (the same in plain words, which the import report
shows; mitcad#1741), `component` when not the root,
`geometric_deviation`: the largest distance in mm beyond 0.001 mm at
which a lookup of its decoded inputs took the replay's geometry for the
file's, when one did; `exact_retry` when it was tried again on the
file's stored state before it: `state`, `bodies` (`keep` or `replace`),
the replayed bodies `kept` and `replaced` and whether it `matched`
there, mitcad#283), `retry_question` (`item`, `answer`: where the
import asked about those bodies, and the answer), `geometric_tolerance`
(the option used),
`history` (`states`, `built`, `matched`, `reached_end`), `bodies` (each
of the file's stored solids with `file_volume`, the replayed body it
matched, `volume_difference`, `max_deviation`, `relative_difference`;
the last is missing when the boolean differences did not finish in
time, were left out because every sample lay within 0.01 mm, or gave
more than the deviations allow; `file_faces` and `mitcad_faces`, the
faces of both, mitcad#1175),
`extra_bodies`, `warnings` (among them one that names the final bodies
that are not those stored in the file: a stored body the replay has none
for, a volume more than 1e-6 relative or a number of faces other than
the file's, a replayed body the file does not store, mitcad#1175),
`components` (`components` made,
`occurrences` placed, `external` occurrences of other documents placed
as occurrences of empty components, `linked` those of them filled from their
documents' files, `placed_inside` the captured positions inside them
that placed copied occurrences, `items` per component), `joints`
(`joints` that came in as joints, their `fixed_sides` and
`inserted_sides` (on components of other documents), joints
`kept_as_built`, `as_built` joints, joint `origins`, `grounded`
occurrences, captured `positions`, `skipped` items, `ungrounded`: unground
items, mitcad#2706), `references` (the
documents the design refers to, below), `appearances` (below), `stopped`
when the import was stopped, `low_memory` when it ran low on memory, and
`upright` for a design modelled with another up direction (below).

#### Import and export > .f3d import with the timeline > Components of other documents

`report.designs[0].references`: per document `document` (its URN),
`name` (the package description's or the reference folder's, else
the file's name without ` vN`), `version`, `file`, `found` (`chosen`,
`reference folder`, `package`, `by its GUID`, `beside the design`), `status` (`linked`, `missing`, `skipped`, `failed`),
`note`, `components` (MitCad's), `occurrences`, `items` (its own
import's items by outcome) and `references` (its own); and of its own
import (mitcad#2449) `fallbacks` (each item that fell back to the file's
bodies, `name: why`), `light_bulbs` (as the design's), `joints` (as the
design's, when it has any) and `seconds` (how long its import took; left
out where the import had already imported the document for another
reference, which the copies share); and `stored_bodies` and
`matching_bodies` (mitcad#2966: the solids its file stores and those its
import's bodies match by volume within 0.1 %; left out when 0, and in
its line of the text `; x of its y stored solids match by volume`). A
package's top design stores no solids of its own: the Import Report's
volume line then sums these over its linked documents, each document
once (`x of the y solids stored in its linked documents match by
volume`), and a design without any stored solid says so instead of
`0 of the file's 0`. A warning names
the documents not imported; their components stay empty, as before.
`references.json`:

```json
{"format": "…", "format_version": 1,
 "design": {"name": "Assembly", "versionId": "urn:…?version=1", "version": 1,
            "children": [{"name": "Part", "versionId": "urn:…?version=2", "version": 2,
                          "file": "Part v2.f3d", "children": []}]},
 "files": ["Part v2.f3d"]}
```

### Import and export > FreeCAD import (.FCStd)

The result: `file`, `design` (the document's label), `items` (objects),
`bodies`, `counts` (objects per outcome: `body`, `component`,
`occurrence`, `parametric`, `partial`, `fallback`, `included`,
`skipped`) and `report`:

- `components`, `occurrences`, `files` and `missing_files` (linked
  documents), `stale`, `warnings`;

### Import and export > .iam import

`{"cmd": "import_iam", "path": "assembly.iam", …}` (also `import_ipt` with
an `.iam` file; C++ `Document::command`, or `Document::import_iam(path,
json)` for the report alone) imports an `.iam` assembly (mitcad#60, stage
4; `core/ffi/src/iam_import.rs`, the reader is
[core/ipt](../../ipt/README.md#assemblies)):

- Referenced files are taken from `files` when a file is chosen for them
  (mitcad#2658; a chosen file that is not there is warned of and the
  search goes on), else found as saved, else relative to the assembly as
  it was when saved (the saved paths of both), else by the saved path's
  tail under the assembly's folder and the folders above it, else by name
  in the assembly's folder tree, then in the `search_paths` folders in
  order (with their subfolders; among several files of one name the one
  that is the referenced document, in whichever folder, else the first
  folder's whose path ends most like the saved one). A part found by
  name is checked to be the referenced document: its own file list names
  the version id the occurrence stores (`identity`). A file not found is
  an empty component with the occurrences placed, marked with the saved
  path (`Document::set_component_missing_file`; the `components` query's
  `missing_file`, kept by the design file) for Locate Missing File below,
  and the report names it. A mirrored or scaled copy of a missing file
  is not marked.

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
  `solids`, `meshes`, `valid`, `solid_volume` (mm³, every placement),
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
  scale or mirror. One undo step (`Import
  robot.glb`); nothing stays of a failed import. A file without
  triangles is refused (`robot.glb has no triangles to import: points and
  lines are left out: MitCad imports triangles`); a damaged one with
  words (`robot.glb: the glTF binary file is damaged`), its detail
  (offsets, indexes) in the log (`import: glTF: …`).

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

## A whole design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or
`config` too, see Options below) keeps the design's structure, read only, so that its occurrence can be made
Flexible ([Flexible subassemblies](#flexible-subassemblies-mitcad1793))
and moves as a flexible copy does:

- **Options (mitcad#2695).** With `parameters` (values of the design's
  user parameters, expressions of **this** design's parameters or
  constants) or `config` (a row; alone it is `parameters: {}`) the design
  is kept as a source in `library_sources` (as a design linked with
  options without components is) and read configured: its row, the
  values, the cascade of its rules (constants move, `moves`), a closed
  table's row setting its other parameters, its bindings settled; then
  read as above. The link's `tree.options` records `source`, `config`
  (null: the default row), `parameters` (option → expression text, after
  the cascade's moves; a number given is written in the parameter's unit,
  `450 mm`), `values` (the values they had, numbers as mm or rad, texts as
  they are) and `error` (null, or why the design is not read in the
  values now). The first component of a file is named after it (`slide`);
  an insert of the same file (the same link path) in the same `config`
  and `parameters` texts places another occurrence of that component;
  other options make a new component named after the row (`slide (L450)`,
  made unique). A copy with options is refused as before. Chosen parts
  with options, and `set_link_parts` of a design linked with options, are
  read in the options since mitcad#3958
  ([Chosen parts in a preset](#chosen-parts-of-a-design-linked-in-a-preset-mitcad3958)).
  - `set_component_parameters` (`component`, `parameters` with null
    dropping a value, so that the row's holds, no error when there is
    none; `config`) configures the kept source again (a design linked
    without options yet reads its file and keeps it) and updates the tree
    in place as Update Link does: uids stay, so a flexible occurrence's
    own values stay within the new limits and joints of this design on
    its parts hold. One undo step, `Change Options of slide`; the answer
    as for a derived part, `part` being the linked component's base
    feature.
  - **Bound values.** An edit of this design's parameters that changes
    the values of a design linked with options reads it again in its
    options in that undo step. A value its rules or closed table do not
    allow (or one that cannot be evaluated) leaves the tree as it was and
    sets `error` (the rule in words, `refused`'s `text`); the edit itself
    goes through (decision 11). A later value that is allowed reads it
    again and clears the error.
  - **Read again** (Update Link, Update All Links, opening): a changed
    file becomes the kept source and is read in the options; when a
    bound value breaks its rules now the tree stays, the options take the
    new source with the `error`, and `messages` says so.
  - **Queries.** The `components` query gives the linked component of a
    tree `link_options`: `config`, `parameters`, `row` (the row its values
    match, null when none), `closed` (mitcad#2691: whether the source's
    rows are its only combinations; an open table's rows are presets) and
    `error`; null for a tree without options.
    `configure` with `component` (and an optional `config` to try),
    `library_parts`' and `parts_list`'s `options` give its options as a
    derived part's (`part` its base feature). `link_parts` gives a file's
    `rows` and `default_row`. `links` gives it `options` true.

- **Show as Envelope** (mitcad#2252). `set_link_envelope` presents one body
  for the selected occurrence, or for each occurrence of the component
  with `all: true`. Its component and the linked tree stay in the document
  to keep parent relationships and flexible joint values. Showing the
  occurrence in full removes the presentation override. The `components`
  query gives the detail size as `envelope` and the body id as
  `envelope_body` on the occurrence.

The design file records what was made for what in the link's `tree`
(`components`: `source`, `name`, `component`, `feature`, `gone`;
`occurrences`: `source`, `occurrence`, `gone`; `features`: `source`,
`feature`), by the design's uids, its `envelopes` (`detail`,
`feature`, `occurrences`) and its `options` (above); Save Component as Design keeps it for
a linked component inside the saved one. The `components` query gives the
linked component `"link_tree": true` and each of its components
`"linked_in"` (the linked component's uid). A feature of one of its
components opens the linked design's notice.

## Print service check

| Query | Result |
|---|---|
| `print_service_check` | Optional `bodies` (uids) and `components` (uids or names, or `{"component", "occurrence"}`, as the `properties` query takes them: a component's bodies with its sub-components'); every body of the design when both are left out. Answers `printable` and `not_printable` (body uids), `bodies` (one per body: `body`, `name`, `component` and `component_name` (none for the root's), `printable`, and `places`, one per occurrence path that places it: `path` (`O1/O4`, none for the root's), `path_name`, `printable`, and for a place that is not printable `component`, `component_name` and `library` of the part that forbids it and its `message`), `parts` (each non-printable part's placement once: `component`, `component_name`, `occurrence` (its path by names), `library`, `designation`, `license`, `message`), `components` (those asked for) and `message` |

## The drawing book

`{"query": "drawing_book", "base": "<the design file's folder>"}` (`base`
left out: the folder the design was read from):

| Field | Meaning |
|---|---|
| `title`, `cover` | as kept |
| `drawings` | the book's drawings in its order: `source`, `design` (the file's name; empty for the design itself), `drawing`, `name` (its name now, or as kept when it is gone), `sheets` (now; 0 when it is gone), `source_index` (its source in `sources`; null when its design is no longer linked), `problem` when it cannot be printed |
| `problems` | the drawings' problems: `Drawing1 is no longer in b.mitcad`, `Drawing1 of b.mitcad: b.mitcad is no longer linked in this design`, `Drawing1 of a.mitcad: cannot read a.mitcad: …`, `Assembly is no longer in this design` |
| `sources` | what can go into the book: the design itself first (`source` null), then each linked design once, in the order of the components that link it (several components or placements linked to one file are one source): `source` (the first link's path), `design`, `file` (the file it is followed to), `components` (the linked components' names), `drawings` (`drawing`, `name`, `component_name`, `sheets`), `problem` when the file is not followed (outside the project, mitcad#929) or cannot be read |

## Circuit boards from .kicad_pcb files

| Command | Fields | Result |
|---|---|---|
| `insert_board` | `path` (a `.kicad_pcb` file), `holes` (`all` default: every pad's and via's hole; `mounting`: the holes without copper and those of mounting hole footprints; `none`), `copper` (default false: the outer copper as thin bodies), `silkscreen` (default false: the silkscreen as thin bodies), `stand_ins` (default true: a stand-in for each footprint without a model that can be read), `bom_excluded` (default false: the footprints left out of the bill of materials with their models; both: [Stand-ins and parts left out of the BOM](#circuit-boards-stand-ins-and-parts-left-out-of-the-bom-mitcad3193)), `transform`, `name` (the file's name by default), `base` (the folder of a relative path, the design file's), `model_folders` (only 3D models inside these folders are read: an agent's connection, left out otherwise) | `component`, `occurrence`, `name`, `bodies` (the board's own), `components` (`name`, `component`, `occurrence` of each footprint's), `boxes` (how many footprints a box stands for), `holes` (drilled), `options` (`holes`, `copper`, `silkscreen`, `stand_ins`, `bom_excluded`), `messages` (a line for each footprint without a model that could be read, and what else did not come in as the file has it) |
| `set_board_options` | `component` (a linked board: uid or name), and what changes: `holes`, `copper`, `silkscreen`, `stand_ins`, `bom_excluded`; `base` (as `update_link`'s) | `component`, `changed` (false: read with these options already, no undo step), `options`, `messages` |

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

## Board texts and curves, Board Options

The `components` query gives a linked board's options as `board`:
`{"holes": "all", "copper": false, "silkscreen": true}` (absent for other
components); the application's **Board Options…** on the board reads
them and changes them by `set_board_options` (`app/COMMANDS.md`,
"Circuit boards"); `set_board_options`, like `update_link`, follows the
board's file from the design's folder, so in a design not saved yet it is
refused (`the design is not saved yet, so the link is not followed`) and
the application asks to save first.

Tests: `core.pcb` (`tests.rs`: the texts of the sample and conventions
boards, their layout by justification, size, mirror, turn and lines; the
Bézier curve's and a wide arc's strokes; each convention),
`core.model` (`board_design.rs`: the texts' letters where the file
places them with the mock kernel's font, the lines about what is not
drawn, the bottom component on its pads, the model's turns),
`core.model.links` (`board_link_tests.rs`: the `components` query's
`board`, the silkscreen read with its texts), `tools/ui-board-import-test.sh`,
`app.ui-windows-board-import` and `app.ui-macos-board-import` (Board
Options… on the board's Browser row).

## A component's chosen color

The `components` query lists the chosen color as `color` (left out while
the component has its automatic one). The design file keeps it with the
component (`"color": 3`; a design file with one outside 0 to 7 does not
open); a rename keeps it, and a copy of the component takes it along.
`update_link` (Update Link, Update All Links) keeps the chosen colors of
the linked component and of the components made for the design's
components it keeps (mitcad#3170); a component it removes goes with its
color, and Undo of the update gives it back. A
design exported as a script sets it with `set_component_color` after the
components' policies. The application gives a variants' family (one
component to the user) its first component's color, and its Color ▸ sets
it there.

## Board markings: solder mask artwork, artwork-only footprints, embedded fonts

A board linked from its `.kicad_pcb` file ([Circuit boards from
.kicad_pcb files](#circuit-boards-from-kicad_pcb-files-mitcad2648)) brings
in the markings an enclosure is checked against
(`core/model/src/document/board_design.rs`, `core/pcb/README.md`):

- **Footprints that are only artwork.** A footprint that draws on the
  layers read (the outline, the outer copper, silkscreen or solder mask;
  its shown texts count) and has no pads, no 3D model and no courtyard is
  artwork of the board (a logo drawn on the solder mask): it makes no
  component, even when it is a part of the bill of materials, and no line
  says it has no body; its artwork comes in with its layer's body. A part
  with pads or a courtyard whose 3D model cannot be read keeps its box and
  its line, as before. The answer's `components` and `boxes` count only
  the components made.

## Circuit boards: stand-ins and parts left out of the BOM

Two options of a linked board ([Circuit boards from .kicad_pcb
files](#circuit-boards-from-kicad_pcb-files-mitcad2648)), so that it shows
the clearance its parts take in an enclosure. `insert_board` and
`set_board_options` take them, the `board_options` query and the
`components` query's `board` give them, and the link keeps them
(`BoardLink`):

| Field | Default | What it does |
|---|---|---|
| `stand_ins` | true | A footprint of the bill of materials without a 3D model that can be read has a stand-in 1 mm high of its outline. false: it does not come in (no component), a line saying so: `H1: it has no 3D model, and stand-ins are off, so it does not come in`. |
| `bom_excluded` | false | The footprints left out of the bill of materials (`exclude_from_bom`, not `board_only`) come in too, with their 3D models; their component's `Bill of Materials / BOM Structure` is `Reference` (source `pcb`), so no quantity counts them. One whose model cannot be read stays out, stand-ins on or not: `C2: its 3D model's file is not found, so this part left out of the bill of materials does not come in`. Footprints only of the board (logos, fiducials) never come in. |

## Components in the patterns and Mirror

GitHub mitcad/Mitcad#1094. `objects` of a Rectangular, Circular or Path
Pattern or a Mirror may be `components`, as Pattern at Points' (absolute
occurrence paths, each once, none containing the feature's component):
each copy is an occurrence of the source's component (a shared
definition, no new bodies), placed in the feature's component at
`element ∘ source placement`, the source placement carried into the
feature's component through `context` (the absolute path of the
occurrence that places the feature's component; omitted: its first
placement). Module `features/component_pattern.rs`.

## Design presets of new and closed designs

**The preset a design is** (`DesignPreset::of_layout`, `of_design`;
`Document::design_preset`), read from the root's policy and the structure,
or none for a custom layout: the root an Assembly is Assembly; the root a
Component with no occurrence placed in it is Component; the root Hybrid
with one component definition, a Component placed once directly in the
root, and no feature of the root's own is Component (the earlier start);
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
why the others do not ([app/COMMANDS.md](../../../app/COMMANDS.md),
"Design presets' question and icons"); the policy commands themselves keep
their rules (a policy governs new work only).

## An assembly's datums and patterns of components

An owner with the `assembly` preset ([Design policy](commands-2.md#design-policy))
holds components only, but an assembly also needs a layout of its own:
datums to place and turn its components on, and repeats of them. Since
mitcad#3657 its containment (`crate::policy::containment`) allows:

- **Patterns and mirrors of components**: Rectangular, Circular and Path
  Pattern and Mirror with `objects` `components`
  ([Components in the patterns and Mirror](#components-in-the-patterns-and-mirror-mitcad3111)),
  beside Pattern at Points of components, which was allowed before. They
  may use the assembly's own axes and planes (`"axis": "F4"` of a
  construction axis of the same owner) as well as the origin's and other
  occurrences'.

### An assembly's datums and patterns of components > Release a copy from its pattern

The `components` query names the pattern of each copy a pattern made:
an occurrence row has `pattern` (the feature's uid) only then; the
Browser offers Release from Pattern on such a row
([app/COMMANDS.md](../../../app/COMMANDS.md), "Release from Pattern and
Freeze in Place").

### An assembly's datums and patterns of components > Where repeats belong

- **Identical copies of one definition** are a **component pattern** in
  any design: Rectangular, Circular, Path Pattern, Mirror or Pattern at
  Points with `objects` `components`. Every copy is an occurrence of the
  same component, so an edit of the component changes them all, and one
  copy that must differ is released (above) and then made unique.

## A new linked subassembly starts Flexible

`insert_component` with `link` (its default) of a design with
components, with or without `config` and `parameters`, and another
placement of a linked component the design already has in the same
options (`reused`), make the new occurrence Flexible
([Flexible subassemblies](#flexible-subassemblies-mitcad1793)) when the
mechanism it keeps can move: a joint or as-built joint of the linked
component, or of a placement nested in it that the design makes
flexible, that is not suppressed (a row's suppression leaves it out of
the link), has a free motion that is not driven and whose limits leave it
travel, and does not join two parts the design holds fixed (grounded,
the component's own bodies, or tied to those or to each other by a
rigid group). Otherwise, and for a copy, a flat link (chosen parts, a
design without components) and a library part, the occurrence is rigid
as before. The default is part of the insert's undo step (`Insert
<file>`), so one undo takes the occurrence and its state away; nested
placements keep the states the design gives them. Nothing sets it later:
existing occurrences, opening a design, `update_link`, `replace_component`
(whose inserted occurrence goes) and copies keep their own state, and
`set_occurrence_flexible` with `false` keeps a new placement rigid
through saving, reopening and updating the link. The answer of
`insert_component` is unchanged; the `components` query's `flexible` of
the occurrence and the `joints` query's `flexible` entry show it.

## Assembly Pose

- **An occurrence's Assembly Pose** is on or off for the session. An
  occurrence that no joint, constraint row or rigid group holds
  (unjoined) has it off by default and shows where it is built: its own
  placement, moved by the timeline's features. One they hold (joined) has
  it on by default and shows where they place it. A Joint or Constraint
  added to an occurrence turns its Assembly Pose on (one more joint, row
  or group holds it). The `components` query's tree gives each occurrence
  whose state is not an unjoined one's default `assembly_pose`: `{"on",
  "posed", "joined"}`.

## Discard History

- **`flatten`:** the bodies of every visible occurrence inside the
  component (at its first placement in the design), placed as they are now
  (the evaluated placements; rigid moves by location, `Kernel::move_shape`),
  become bodies of the new base feature, each named `<occurrence> <body>`
  (`Bolt:3 Body1`). The occurrences placed in it go, and the components
  only they placed with their features (`occurrences`, `components`); its
  joints, rigid groups and patterns of components go
  (`assembly_features`). Linked, library and BUILD components and those
  with sheet metal bodies stay placed where they are, directly in the
  component (re-parented from deeper down, out of their patterns:
  `kept_components`). A body's material that a component inside gave it is
  written as its own. References through a flattened placement follow
  that placement's new body: an occurrence path and the body, face, edge
  and vertex names held with it (in one JSON object or list, or a link's
  `source`) are read together; the path ends at the component's
  occurrence. `one_body_per_component`: each placement's bodies of one kind
  (solids, surfaces, meshes) become one compound body named after the
  placement.

## Names by formulas

- The `components` query's rows and the `bodies` query's rows have
  `name_formula`, `{"formula", "problem"}`, while the name has one:
  `problem` says why the name is not the formula's value now (null when
  it is), which Rename shows.

- Saved as `name_formulas` (`components` and `bodies`, formulas by uid;
  `core/model/src/file/mod.rs`); a design that has none saves none. The
  names are saved as they are, so a design opens with them. A script
  export names by the formulas after the parameters.

## Replace Component with a STEP, IGES or board file

`replace_component`'s `path` takes, beside a design file, a STEP or IGES
file (`.step`, `.stp`, `.iges`, `.igs`, any case) and a circuit board's
`.kicad_pcb`:

- **STEP or IGES:** the file comes in as `import_file` with `wrap` brings
  it in (Import's New Component): a copy in a new component named after
  the file, placed in the active component, then put in the old one's
  places as a design is. `structure` (`components`, the default, or
  `base`, as `import_file`'s) says how a STEP assembly comes in; it is
  refused with any other file. A STEP or IGES file is never linked:
  `link` left out or false; `link: true` is refused ("a STEP or IGES file
  comes in as a copy; it cannot be linked"). A changed file is not
  followed: replace the component again.

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

### Component libraries > Library parts

| Query | Result |
|---|---|
| `library_parts` | `parts`: `component`, `name`, `linked`, `occurrences`, `library` (as recorded), `version` (`v1.0.0 (3f9a2c1)`) |
| `installed_libraries` | `libraries` (mitcad#2691): each library on this computer at its newest version, never fetched: `id`, `name`, `url`, `rev`, `label`, `components` (`id`, `name`, `category`, `configurable`, `options`, `published`, `rows`, `default_row`) |
| `parts_list` | `rows`, one per component other than the root in the order they were made: `component`, `name`, `designation` (a library part's, else the name), `quantity` (how many times the design places it, through every occurrence of the components it is in), `linked`, `library`, `version`, `config`, `license`, `authors`, `url` (with `properties`, a list of keys `Key` or `Set/Key`: each row's `properties`, the text of each key's value or null; [Properties](#properties)) |

## Moving features into components

A design often starts in the root: sketches, extrudes and fillets made
there, and components only later. The root then holds modelled bodies
and components (a hybrid assembly), and Create Components from Bodies
moves a body into a component without the features that made it.
`move_to_component` (mitcad#171, `document/move_features.rs`) moves the
features themselves into new components placed where they were, as if
they had been made there:

| Command | Fields | Result |
|---|---|---|
| `move_to_component` | `component` (default the root), `bodies`, `features`, or `groups`; `name` or `names`; `together` (default false); optional `source_occurrence` and `destination` below | `components`: `component`, `occurrence`, `name`, `bodies`, `features`; explicit destinations also return `created` |
| `move_history_into_component` | `feature` | `component`, `name`, `features` |
| `set_hybrid_assembly` | `allowed` (default true) | |

| Query | Fields | Result |
|---|---|---|
| `move_to_component` | as the command, without the top-level `name` and `names` | `component`, `name`, `everything`, `bodies` (the component's at the marker: `uid`, `name`), `hybrid_assembly`, `groups` (`bodies` with names, `features` with `uid`, `name`, `type`), `conflicts` (`feature`, `name`, `groups` (indices), `staying` bodies, `message`), `together` (the expanded groups, or null), `problems`, `destinations`, `keep_together` (the requested boolean) |
| `feature_references` | `def` (a definition as `add_feature` takes it) | `features` it refers to, `components` they are in |

## Moving an occurrence to another parent

It answers `occurrence`, `name`, `path`, `path_name` (`Root/Assembly:1/
Part:1`), `component`, `component_name`, `parent`, `parent_path`,
`grounded` (of the first occurrence), `occurrences` (every occurrence that
moves: `occurrence`, `name`, `path`, `path_name`), `rigid_group` (the
other members of the rigid groups that hold them, and of the groups that
hold those, in the same form: what Move to Component offers to move with
them, mitcad#1847), `contents` (`occurrences`: the paths placed in it
below it, each from its moved occurrence when several move, `components`,
`bodies`, `features`), `problems` (why the occurrence cannot move at all)
and `destinations`: every placement of the root and of each component, as
Move to Component lists them, with `current` (the current parent),
`eligible`, `reason` and `reasons` (each blocker on its own; `reason`
joins them with `; `):

```json
{"component":"C3","name":"Bracket","occurrence":"O4","path":"Root/Bracket:1",
 "parent_occurrence":"","current":false,"eligible":true,"reason":""}
```

## Design policy

| Setting | Allows | General default |
|---|---|---|
| `sketches` | creating or moving sketches directly into the owner | true |
| `features` | creating or moving modelling features directly into it | true |
| `components` | creating, inserting, pasting or moving components directly under it | true |
| `attach_to_others` | its sketches on another owner's face or plane | true |
| `attachments_from_others` | other owners' sketches on its faces and planes | true |
| `first_sketch_attaches` | its first sketch on another owner's face or plane, also when `attach_to_others` is false (mitcad#293) | true |
| `first_sketch_attachments_from_others` | other owners' first sketches on its faces and planes, also when `attachments_from_others` is false (mitcad#293) | true |
| `reference_others` | its sketches and features referencing other owners' geometry | true |
| `references_from_others` | other owners referencing its geometry | true |

- **Containment.** A sketch counts under `sketches` only; a child
  occurrence (also one a feature makes: Component from Bodies, a new
  component operation, a pattern of occurrences) under `components`.
  Assembly features that arrange occurrences (joints, as-built joints,
  joint origins, rigid groups, assembly constraints, occurrence moves,
  captured positions, patterns at points) are not modelling features.
  Nor are Rectangular, Circular and Path Pattern and Mirror of components
  and construction planes, axes and points (mitcad#3657): an owner with
  the `assembly` preset holds its own datums and lays out its components
  with patterns ([An assembly's datums and patterns of components](commands.md#an-assemblys-datums-and-patterns-of-components-mitcad3657)).
  The base feature that holds a linked design's bodies (a linked
  component's, and each component's of a design linked with its
  components) belongs to the link, not to the owner: a linked design whose
  root or sub-assembly has the `assembly` preset keeps it here, and a
  holder with it links designs.

**A new component beside a part** (mitcad#292). A new component that would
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
the command is refused as before, with that reason. Commands run without
policy checks (importers) place it where asked. Under the general
defaults every owner takes components, so this happens only below an
owner set to `part` or with `components` turned off (mitcad#421).

Violations list each object once per setting: for containment the
objects directly in the owner (not the whole subtree), for attachments and
references the consumer sketch or feature (not each projected edge), with
the owners on the other side. The `components` query includes each
component's `policy`, and the design file stores `root_policy` and a
component's `policy` when they are not the general defaults (missing
settings are their general default, true; a stored policy has every
setting except, when stored before mitcad#293, the two first-sketch
settings, which then read as on). The application leaves denied geometry
out of sketch-plane picking and its hover highlight
([app/COMMANDS.md](../../../app/COMMANDS.md), "Design policy").
`set_policy` is an MCP model command and the three queries are MCP
read-only queries. Tests: `core/model-tests/assembly/src/policy_tests.rs`.

### BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_place` | `part` (`{"library", "url", "rev", "component", "config"}`, or `{"source": "S1", "config"}` to reuse a source), `at` (below), `rotate` (an angle: 0, 90, 180 or 270 deg on a part's side or end, any angle on a plane or a face, mitcad#2046; a number is radians), `flip` (true: the other end first), `length` (a value, or `{"bind": {"occurrence", "geometry"}, "mode": "face"/"centre"/"through", "add"}`, or to a picked face `{"mode": "to_face", "face": {"occurrence", "geometry"}, "offset"}`, *Length to a face*; left out: the source's default), `mitre` (`{"angle", "cut": "new"/"existing"/"shared"/"none"}`; left out: none, also on a square corner; `shared` on a corner at another angle at offset 0, mitcad#427; every cut keeps the lengths as long points and a shared one makes the outer corners meet, mitcad#443), `tilt` (on a side, mitcad#444: an angle from -80 to 80 deg, positive towards the target's end B; *Tilt*), `parameters` (other source parameters), `name`, `limits` (a part that slides on another, a carriage on its rail, mitcad#2088: `{"min", "max"}`, lengths from the target's end A to the part's frame, each left out or null for its default; refused for another part; *BUILD: drags and travel limits*) | `component`, `occurrence`, `name`, `features` (everything it added), `joint`, `bound`, `adds`, `warnings`, `place` (`side`, `end`, `frame`, `geometry` or `grounded`); undo step `Place <designation>` |
| `build_edit` | `component`, and any of `at.offset`, `at.from` (on a side or a rail, mitcad#417: `a`, `b` or `middle`, on a side `gap`, mitcad#1401; an offset alone is from the part's reference, a `from` alone keeps the part where it is and recomputes its offset; on a plane or a face, mitcad#2046: `at.offset` is off it along its normal as `build_place` takes it, a bound length's ray moving with it, and a `from` is refused), `rotate` (quarter turns on a side or an end, any angle on a plane or a face), `flip` (true or false: which end meets), `length` (a value detaches, a `bind` binds), `ends` (`{"a": {"angle", "tilt"}, "b": ...}`; null squares an end; the length stays the long point, mitcad#443), `tilt` (a part on a side, mitcad#444: its tilt again, its ends recut; 0 squares it), `config`, `parameters`, `machining` (`[{"end": "a"/"b", "hole": {"diameter", "depth", "thread"}}]`: the part's own end machining, not a connector's; it replaces the whole list, an empty list takes it away), `shared_mitre` (`a` or `b`, on its own: the shared miter with the end this end meets, mitcad#1940, *Ends that meet*), `limits` (a part that slides on another, mitcad#2088: its travel limits again, as `build_place` takes them, each left out or null for its default; an offset outside the limits is refused), `joint` (`{"end", "condition", "through"}`, on its own: the condition of the joint an end of a profile along a sketch line is in, mitcad#2200, *Joint conditions*), `grain` (a panel's: `width`, `height` or null, mitcad#2604, commands.md *Panels in the cut list and wood grain*) | `changed` (`offset`, `from`, `rotate`, `flip`, `detached`, `length`, `bound`, `tilt`, `ends`, `config`, `parameters`, `machining`, `limits`, `grain`; a shared miter: `ends`, `length`, `moved`; a joint's condition: `joint`, `along`, `ends`); undo step `Edit <name>`, a shared miter's `Shared miter of <name> and <name>`, a joint's `Joint of <name> and <name>: <condition>`; a part's automatic name follows its new designation in the same step (mitcad#2030, *BUILD: a part's automatic name*) |
| `build_connect` | `junction` (an id from `build_junctions`), `part` (as `build_place`'s), `fasteners` (default true), `machining` (default true), `name` | `component`, `occurrence`, `adds`, `warnings` (a fastener that cannot be read is left out with a warning); undo step `Connect <designation>` |
| `build_panel` | `at` (`{"occurrence", "geometry", "point"}`: a face or a slot frame of one of the frame's profiles), `part`, `thickness` (for a part whose thickness is a parameter), `parameters`, `name` | `component`, `occurrence`, `bound`, `fits` (false, with `reason`, when a fixed-width sheet is too narrow or too wide), `adds` (the clamps of a surface panel); undo step `Place <designation>` |
| `build_remove` | `component` | `removed`: `components` (it and what it `adds`), `features` (its bound lengths, its holes in other parts, and what depends on them), `detached` (the bound lengths of other parts that end on it or start from it, detached first, so those parts keep their lengths) and `freed` (mitcad#1811: the parts placed on it, not grounded, that stay where they are, freed of it: their joint to it goes, they keep their pose as a part placed without a joint, their bound lengths to it become typed lengths as `detached` says); the joints of what goes, also those of a part joined to it from outside (a shaft through its hole), go, and what they placed stays where it is, a move of it on the timeline taken into account; `notices`: one information per freed part in words ("<part> stays where it was, no longer placed on <removed>.", its occurrence its place) and the cut-scope exclusions it dropped (mitcad#1236); the ends of profiles along sketch lines whose joints met a removed one's line are left square, one information each (mitcad#2234, *Joint conditions*); undo step `Remove <name>`, which brings all back |
| `build_upgrade` | | `upgraded` (the connectors and fasteners placed again) and `count`: the slot connectors and their fasteners that the first placing rule placed, placed by the current one (*Where a connector goes*, mitcad#1115), and the fasteners of the current rule held by a mount frame the wrong way round, set right (mitcad#2001); undo step `Place connectors by the current rule`, none when nothing changes. Then fasteners on a face frame whose source now lists hole frames go into the holes (commands.md, *BUILD: a connector's fasteners in its holes*, mitcad#3653; undo step `Put connectors' fasteners in their holes`). The application and `mitcad-cli` run it when they open a design; a refusal leaves the design as loaded, with a warning (mitcad#1151) |

### BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_preview` | `build_place`'s, `build_panel`'s or `build_connect`'s fields | what the command would do, without changing anything. A placing: `frame` (the new part's own axes at its end A, z running from A to B), `place` (`side`, `end`, `frame`, `geometry` or `grounded`, as `auto` decided), `length` (`value`: the length given, else what the part's ray gives in `mode`, else the source's default; `default`; `target`: what the ray meets first, `{occurrence, geometry}` with a frame of another BUILD part facing it, or the `bind` given, null when nothing; and `mode`), `ends` (`a`, `b`: `{angle, tilt}` or null; `target`: the target's end cut), `tilt` (radians, mitcad#444), `snaps` (on a side, mitcad#394: `{kind, offset, point}` for each place a click snaps to: `kind` `end_a`, `end_b`, `middle`, `gap` (mitcad#1401), `grid`, `inline` or `flush_face` (mitcad#1886, with `with`: `{component, occurrence, name}`, the profile it lines up with), `offset` the new part's near face from end A, `point` where its middle then stands on the slot, in the design), `side` (on a side: `{kind, from, offset, point, width, gap, with, across}`: the snap the click took (`end_a`, `end_b`, `middle`, `gap`, `grid`, `inline`, `flush_face`; `with` the profile of a line-up, else null), null between snaps, or `clamped` when the placement was kept within the target; the reference and the offset from it the click resolved to, or the typed ones, as `at.from` and `at.offset` take them (mitcad#417); where the part stands; its width along the slot; `across`, how it stands across a side with several slots (`middle`, `slot`; null on a side with one slot, mitcad#2002); `foot`, where the part's frame meets the slot, a tilted part's foot long point, in the design; null elsewhere), `end` (on an end, mitcad#417: `{zone, direction, turns, offset, mitre}`: `zone` `straight` or `edge` (what the click chose) or `given` (`at.direction`); `direction` the new part's axis in the host's coordinates; `turns` the four unit vectors square to the target in the host's coordinates, +x, +y, -x, -y of its end frame; `offset` a corner's offset, null when straight; `mitre` `{cut, angle}` the placement will use, the default resolved (`cut` `none`, `new`, `existing` or `shared`, `angle` in radians or null); null elsewhere), `host` (as `build_host` answers), `designation`, `warnings`. A panel: `frame`, `fits`, `reason`, `width`, `height`, `bound`. A connector: `frame`, `junction`, `fasteners` (`{frame, at}`), `fastener_parts`, `machining` (`{component, at, point, diameter, depth, thread}`). All: `body` (`"see analysis_shape"`) and `problems` (the refusal the command would give, then nothing else) |
| `build_parts` | | `parts`: for each BUILD component, `component`, `name`, `role`, `source`, `part`, `joint`, `designation`, `supplier`, `part_number`, `config`, `length`, `ends`, `bound` (`{feature, parameter, to: {occurrence, geometry}, mode, add}`, `add` the value in mm, a length to a face's offset, mitcad#1630; or null), `flip`, `rotate`, `tilt` (radians, 0 square, mitcad#444), `machining` (its own, as `build_edit` takes it), `added_by`, `adds`, `junction`, `from` (a part on a side or a rail: `a`, `b`, `middle` or `gap`, else null), `gap` (from `gap`, mitcad#1401: the two profiles it is centred between, `[a, b]`, null for an end; else null), `offset` (a part on a side or a rail: its offset from `from` in mm, as `build_edit`'s `at.offset` takes it, mitcad#1885; a part that slides with no `from` recorded, a bearing on a shaft: from end A, mitcad#2274; a part on a plane or a face: its offset along the normal, mitcad#2046; else null), `ground` (true for a part on a plane or a face, mitcad#2046), `slides` (true for a part that slides on another by its joint, a carriage on its rail, mitcad#2088), `limits` (such a part on a part cut to length: `{min, max, default_min, default_max}` in mm from the target's end A to the part's frame, `min` and `max` the joint's, null in a design saved without them; else null) |
| `build_junctions` | `components` (optional: only the junctions of these) | `junctions`: `id` (`<a's component>:<a's at>\|<b's component>:<b's at>`, stable while the two parts and their meeting stay), `kind` (`L`, `T`, `cross`, `inline`), `a` and `b` (`component`, `occurrence`, `at` (`end_a`, `end_b`, the slot frame, or `side` on a closed side), `frame` (the part's own axes at its end A), `at_frame` (the `at` frame)), `angle` (between the axes), `systems` (`B8/30`), `space` (the free room in the inner corner: `{"x", "y", "z"}`: along a, along b to its farther end, across), `connectors` (components already there) |
| `build_end_meets` | `component` (optional: the ends it meets of this part only), `meets` (false: where the ends are only, none met; default true) | `ends`: each end of a profile cut to length: `component`, `occurrence`, `end` (`a`, `b`), `point` (where its axis ends), `out` (its axis out of the part), `leans` (`x`, `-x`, `y`, `-y`: where each tilt leans the cut's outward normal), `meets` (null, or the end it meets in a corner: `component`, `occurrence`, `end`, `angle` (each end's cut, half the corner), `lengthen` and `other_lengthen` (how far each end moves out for the outer corners to meet, negative in), `tilt` and `other_tilt` (the shared miter's, each leaning towards the other part), `away`, `across` (this end's other tilts: away from the other part, across the corner one way and the other), `problem` (why `shared_mitre` would be refused, in words, else null)), `why` (why it meets none, in words), `joint` (null, or the joint it is in, mitcad#2200: `kind` (`L` or `T`), `component` (the other profile), `end` (an L's other end, a T's null), `condition` (`mitre`, `butt`, `square`, `near_side`, `far_side`), `through` (a butt's profile that runs through, else null), `problem` (why the condition cannot be kept and changed, in words, else null), `warning` (mitcad#2259: stored member sections that are out of date, in words, else null); *Joint conditions*); `near` (the gap still taken, mm). *Ends that meet* (mitcad#1940) |
| `build_cut_list` | `kerf` (optional, default 3 mm) | `rows`, one per group of identical results (source, row, length, ends, machining and own features the same): `source`, `designation`, `supplier`, `part_number`, `config`, `length` (the part's length, its long point: the body's length on the long side of its angled ends, mitcad#443), `ends` (`a`, `b`: `{angle, tilt}` or null), `machining` (`{at, diameter, depth, thread, connector}`: holes from connectors, and the part's own, `connector` null), `features` (how many own features the part has: holes, cuts), `quantity`, `mass` (each, kg; a section of a typed size, mitcad#1328: the value of its build block's `area_parameter`, the source's parameter of its area in the part's combination, times the density and the length), `components`, and for a section of a typed size `size` (its options' values but the length, `B 76.2, T 4.8`: its rows and stock apart from its source's other sizes). `stock`: per source and row (and typed size, whose `designation` is the source's name with its `size` in parentheses), cut from its longest stock length, `{"source", "designation", "stock_length", "pieces": [lengths in cutting order], "bars" (where each stock piece's cuts end in `pieces`), "needed", "offcut", "too_long"}`, longest pieces first into the first stock piece they fit (a kerf after each). `kerf`. `other`: the parts list's rows for everything else |
| `build_host` | | the BUILD host (mitcad#394, *Where parts go*): `component` (its uid), `name`, `path` (its first occurrence path from the root, uids joined by `/`, `""` for the root) and `active` (the active component); the app gives paths from it and points in its coordinates |

### BUILD: profile assemblies > End caps

- `build_cut_list` lists the plates apart, in `plates`: `designation`
  (`Plate 40 x 40 x 5`, a disc's `Plate D46.3 x 5`), `width`, `height`,
  `thickness`, `area` (mm²), `disc`, `material` (the members' species, if
  any), `quantity`, `mass` (each, kg, by the members' density),
  `components` and `members`; the caps are not among its `other` parts.
  The parts list (`parts_list`) gives each cap that designation, and the
  cap's body takes its member's material and look.

## BUILD: timber frames

**A frame is a component of its own** (mitcad#522). `build_frame` makes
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
answer's `components` lists the parts as before, not the component),
`joins` and a roof's `walls`. The definition's points (`start`, `end`,
`outline`, `direction`) are in the component's coordinates, the host's
until the component is moved: a frame moved as one (its occurrence
moved) is laid out again where it is, and the frames around it read it
there; a frame edit's points are in the component's coordinates too.
`build_parts` gives each member `frame_component`; the lead's record keeps
it with the definition (`framing.component`). **Frames saved before**
keep their members flat in their host and load and edit unchanged: laid
out again (MODIFY Timber Frame, or as a frame another one depends on)
they stay in the host, their fasteners there too; nothing is re-parented,
so paths other parts' joints and bound lengths name stay valid. Only a
new frame is made as a component. **The cut list** goes by frame: a
frame's members are grouped only with members of the same frame, each row
names its frame (`frame`, null for parts in no frame), the rows of parts
in no frame first, then each frame's by name; the stock is worked out
over all of them as before. Tests: `core/model-tests/build-frames/src/frame_component_tests.rs`.

## Materials

| Command | Fields | Result |
|---|---|---|
| `create_material` | `id` (the next free `custom<n>` when left out), `name` (`Material 1`, `Material 2`, ... when left out, never `New …`, mitcad#828; a copy `<its source's name> (copy)`, `(copy 2)`, ..., a copy of a copy counted on from its source's name, mitcad#655, mitcad#828; free among the design's and the libraries' names), `density`, `appearance`, `filament`, `class` (`metal`, `plastic`, `fdm_plastic`, `resin`, `wood` or `other`, mitcad#655, mitcad#1102, mitcad#1552: stored on the material, but `plastic` for `fdm_plastic` when the material has print settings, which make it an FDM plastic anyway; left out, a copy keeps its source's class and a new one is stored as worked out, see `library_items`; a new `wood` one without `appearance` or `appearances` gets the class's look, `wood_oak`, mitcad#1552), `based_on` (a material whose fields it starts from, by id, or a library's item `{library, id}`: Duplicate, with the appearance it carries; 1 g/cm³ and nothing else without it), `version`, `origin`, `project`, `properties`, `reference` and `dataset` ([Material properties](#material-properties)); with `library` see *Items where they live* ([Print profiles](#print-profiles)) | `id`; undo step `Create Material Acme PETG` (with a library item's appearance, one step) |
| `edit_material` | `id`, and the fields that change: `name`, `density`, `appearance` (null: none), `filament` (its keys are set, a key with null removed), `class`, `version`, `origin`, `properties`, `reference` ([Material properties](#material-properties)); with `library` see *Items where they live* ([Print profiles](#print-profiles)) | undo step `Edit Material Acme PETG` unless nothing changes; a built-in one is refused (`create_material` with `based_on`, or with its id, makes one the design can change) |
| `delete_material` | `id`; with `library` see *Items where they live* ([Print profiles](#print-profiles)) | `bodies` and `components` that named it: they use the built-in of the same id when the deleted one took its place, else none of their own; undo step `Delete Material Acme PETG` |
| `set_component_material` | `component` (uid, `C0` the root, or name), `material` (an id, or null: none of its own), `library` (`base`, `user`, `project`: `material` is that library's item), `project` | undo step `Set Default Material of Arm` unless nothing changes; a library's item is copied in first (or the design's copy of it reused) in the same step |
| `set_body_material` | `uid`, `material`, `appearance`, `library`, `project` | as `set_component_material` with a library; see [Visibility and display](commands.md#visibility-and-display) |

| Query | Fields | Result |
|---|---|---|
| `materials` | | the built-in materials the design does not replace, in their order, then the design's: the fields above, `built_in`, `replaces_built_in` (a design's material with a built-in's id), `class` (its own or worked out, as in `library_items`), `class_fixed` (true when print settings make it an FDM plastic, mitcad#1102), `display_color` (its appearance's), `bodies` (uids of bodies that name it) and `components` (whose default it is) |
| `body_material` | `body`, `occurrence` (the path that places it, `O1/O4` or names) | the material's fields and `source`: `body`, `component` (with `component`, whose default it is) or `default` (with `print_material`, `id` and `name` of what a slicer gets meanwhile: the print default `pla`, mitcad#1727); `appearance_set_by_hand` |
| `material_conflicts` | `bodies`, `material` (null: their components' default) | `bodies`: `{uid, name, appearance}` of those whose appearance was set by hand and would change |

## Print profiles

| Query | Fields | Result |
|---|---|---|
| `library_items` | `kind` (`material`, `printer` or `process`), `project`, `by_place` (mitcad#1135: see *By place* below) | `items`, each row: `kind`, `id` (where it lives: the library's id, else the design's), `name`, `place` (`mitcad`, `user`, `project`, `design`), `library` (`base`, `user`, `project`; null for a built-in material and the design's own: give its id alone), `read_only` (the `mitcad` place), `in_design` (the design's copy's id, null when it has none; a built-in material's own id), `changed` (the library item was changed elsewhere: see above), `chosen` (a profile the design, the root, chose), `item` (its fields: the design copy's when it has one, else the library's; a profile's without `raw`); a material also `class` (`metal`, `plastic`, `fdm_plastic`, `resin`, `other`, mitcad#1102: `fdm_plastic` for a material with print settings, `filament` values, `slicer` keys or `variants`, whatever it stores; else the material's own; without one, in a design or library file from before classes, a built-in metal or resin or a material based on one is `metal` or `resin`, one based on a built-in plastic `plastic`, else `other`), `class_fixed` (true when print settings make it an FDM plastic: the Class cannot change) and `group`, its class's (`metals`, `plastics` (General Plastic), `fdm_plastics` with the filaments, `resins`, `wood`, mitcad#1552, `other`), `display_color`, `bodies` and `components` (that use the design's copy); a profile also `chosen_by` (the owners that chose the design's copy), the design's chosen one `overrides` (mitcad#655: the owners below the root that set values of its set, `{owner, name, keys, values}`); for `printer` and `process` also `print_overrides`, the same owners whatever the design chose (mitcad#747: also with Slicer default, when no row is chosen; the export writes their values all the same); `problems` (library files that could not be read) |

**By place** (mitcad#1135: the Materials, Printers and Processes managers,
`app/COMMANDS.md`). `library_items` with `by_place: true` lists each item
where it lives and nowhere else, the managers' one list model:

- first every item of the kind the design has (`place` `design`, `library`
  null), a copy of a library item too: its `source` names that item
  (`library`, `place`, `id`, `name`) while the library has it, and its
  `changed` says that the library item was changed elsewhere; `chosen`,
  `chosen_by`, `bodies` and `components` are the design's as above;

## Selections by names and as entities

The `measure` query's selections (*Analysis queries*, *Measure in the
design*) also take what an agent has at hand without looking up ids
first, and every refusal names the values that would be taken
(mitcad#985; `api::analysis` `resolve_selection`, `occurrence_path`,
`selection_transform`):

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

## Joins that touch only another component's body

The `sketch` query's `frame` is in the sketch's component's coordinates
(as the bodies of the component are); a client that draws a direction
from it in the design moves it by the `world` placement of the occurrence
it shows the sketch at (the `components` query).

## Find Repeated Parts

| Command | Fields | Result |
|---|---|---|
| `find_repeated_parts` | `feature` (a base feature's uid), `tolerance` (mm, optional) | `components`: `component`, `name`, `feature`, `body`, `occurrences`, `copies`; `kept` |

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
  import's own undo step (`Import assembly.step`) with either `structure`
  (mitcad#1274): `base` (and a file without an assembly): on the one
  base feature; `components`: on each part's base feature, so copies the
  file holds inside one part become occurrences of a component in that
  part (the parts the assembly places more than once are shared by it
  already). Its reply adds `repeated_parts`, the result above, of all of
  them together. A failure takes the import back. The application's
  Import STEP dialog offers it as **Find repeated parts** (off by
  default, `app/COMMANDS.md`).

## Import reports: row statuses and the verdict

Every import command's result (`import_f3d`, `import_fcstd`, `import_ipt`,
`import_iam`, `import_ifc`, `import_rvt`, `import_solidcraft`,
`import_dwg`, `import_3dm`) says of each row of its report whether it is
fine, and of the whole import in one line
(`mitcad_import::report_status::annotate`, `core/import-base`):

- each row (an item of `items`, the replay's `bodies` against the file's,
  an `.ipt` part's `imported` and `skipped` bodies, an assembly's `files`,
  an IFC file's `products`, a SolidCraft design's `features` and `joints`,
  a building project's `import.levels`, a drawing's or a `.3dm` model's
  `components`) gets `row_status` (`ok`, `warning`, `error`) and
  `row_status_message`, what it means in plain words ("came in fully
  parametric", "came in as a fixed body: its history could not be
  replayed", "matches the file's body (volume +0.0002 %)");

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
  looks of its own takes the body's material and appearance (with
  `components` also the default material of the body's component, which
  its own component would not give it).

## Folders of a component's occurrences

- The `components` query lists `"folder"` on an occurrence in one (left
  out otherwise).

## The order of occurrences among their siblings

A parent component's occurrences are kept in an order: the order the
browser and the queries (`components`, `instances`) list them in, kept
in the design file by the order of
`occurrences` (a file saved before opens as it is). A new occurrence comes
last.

## Assembly cuts

- **Queries:** the `components` query's occurrence tree has, for a
  machined occurrence, `machined`: `{"cuts": [feature uids, timeline
  order], "bodies": [the definition bodies machined], "note": "Machined in
  this assembly; its own design stays as it is."}`.

## Linked parts of a design

`parts` in a result: `{"occurrences": ["O1", "O3/O4"], "bodies":
["F3.b0"], "names": ["Bracket:1", "Chip:1", "Body1"]}` (names in the
order of the parts: occurrences first, then bodies), or null for the whole
design. The `components` query lists a linked component's `link_parts`
in the same form.
