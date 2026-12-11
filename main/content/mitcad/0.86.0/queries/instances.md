{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "instances",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/instances.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/instances.json)

Components and occurrences \> Component commands and queries

## Native reference text

Components and occurrences > Component commands and queries

| Query | Fields | Result |
|---|---|---|
| `instances` | `properties`, `hidden` (default false) | the bodies as placed: `path` (occurrence uids), `occurrence` (path name, empty for the root's), `component`, `component_name`, `body`, `name`, `visible`, `transform` (4x4); with `properties` the placed body's `volume`, `area`, `center`, `bbox` |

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

## Preview

`preview` takes an `add_feature` or `edit_feature` command and evaluates
it on a copy of the document without committing it. An `add_feature`'s
`component` (mitcad#1856) evaluates it in that component, as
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
  and no body is drawn without a pair's placement (mitcad#266; the app:
  `app/framework/PreviewBodies.hpp`).

## Components and occurrences

- **Shared definitions.** A component's bodies are built once, in its own
  coordinates; every occurrence shows them placed by its transform, and a
  component placed in another is placed again with every occurrence of
  that one. The `bodies` query lists the definitions, the `instances`
  query the bodies as placed in the design. For display, draw each
  instance's `body_shape` moved by its `transform`.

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

- So repeated parts share their B-rep: the `bodies` query lists each
  part's bodies once, the `instances` query each placed copy, the design
  file holds each part's data once, and the view meshes it once.

### Import and export > Design files of other formats as components

An `.ipt` part, an `.iam` assembly, an `.f3d`/`.f3z` design or a FreeCAD
document is imported with its history by the application's import
process into a design of its own (`import_ipt`, `import_f3d`,
`import_fcstd`, ...). Brought into the open design instead of opening as
a new one (the app's **Where to Import**, `app/COMMANDS.md`), that design
becomes a component through the commands that already exist, no command
of its own:

- Several files at once: each after the first moved along X with
  `set_occurrence_transform` so that its placed bodies' boxes (the
  `instances` query's `bbox`) start 10 mm past the ones before.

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

## Surrounding bodies

| Query | Fields | Result |
|---|---|---|
| `surrounding_bodies` | `body` (uid), `occurrence` (the path from the root by ids, `"O1/O4"`, that places it; none or `""` for a body of the root, and none for a component placed once), `within` (mm, default 1, 0 or more) | `within`; `anchor` {`body`, `occurrence`, `name`}; `bodies`: every other placed body whose shortest distance to it is at most `within`, the nearest first (then by body and occurrence), each `body`, `occurrence` (ids, `""` in the root), `name`, `visible` (as the `instances` query says: its own light bulb, its component's Bodies folder and every occurrence on its path), `distance` (mm, 0 for touching or overlapping bodies); `measured` (the pairs the kernel measured) |

## Export of the visible bodies

`export` with `"visible": true` and no `bodies` writes only the bodies the
design shows: a body with at least one placement whose body and every
occurrence on its path are shown (the `instances` query's `visible`,
which also leaves out a hidden Bodies folder's bodies); with `occurrence`,
a shown placement within it. In the design's coordinates each body is
written at its shown placements, as without `visible`; in the
components' coordinates (`coordinates: component`) once, as before. The
hidden bodies are left out, so a design that keeps hidden alternatives
of a body in the same place (an older version, a body before a cut)
gives a file with the shown body alone; without `visible` every body is
written as before.

## Annotations scoped to the shown bodies and the edited feature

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

## Body geometry in a sketch's plane

`{"query": "plane_geometry", "sketch": "F3"}` (mitcad#256,
`document/plane_geometry.rs`) lists the edges and vertices of the visible
bodies before the sketch that lie in its plane, in sketch coordinates:
what the sketch Dimension tool picks and the drawing tools snap to
(mitcad#258, mitcad#1967), each projected (`sketch.project`, linked) only when a
dimension or a point is made from it. The answer is an array:

- Visibility is the model's (the body and every occurrence on its path
  shown, as the `instances` query's `visible`); Hide Above Sketch only cuts
  what the view draws, so the edges in the plane stay in the answer.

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

## The eyes of a component's folders

- A hidden folder leaves everything in it out of the view: `bodies` the
  component's bodies (the `instances` query and what reads it, as an
  occurrence's light bulb does; the command previews too), `sketches`
  its sketches (planar and 3D), `construction` its construction planes,
  axes, points and Intersection Curves. The component's folder is one for
  all its occurrences. No item's own light bulb (`set_feature_visible`,
  `set_body_visible`) and no body's Show When condition changes, and
  they can still be changed while the folder is hidden: showing the
  folder again shows what they show.

## Sketch blocks

- **The block** (the design file's `sketch_blocks`): its `name` (unique),
  and its `content`, a copied fragment (*Copy and paste of sketch
  geometry*) in the block's own frame: the base point at the origin, the
  base direction along +x; its points and curves, the constraints and
  dimensions between them (a dimension keeps its value and, where it uses
  other parameters, its expression). Its `instances` are instances of
  other blocks inside it (nested blocks), in the content's ids; a block
  holding itself, directly or through others, is refused. Projected and
  intersected geometry and texts cannot go into a block (refused in
  words); the sketch's origin and axes are not taken.

- **Copy and paste:** a copy of a whole instance (`sketch_fragment`)
  keeps it as an instance (the fragment's `instances`) and brings the
  blocks it uses (`blocks`, with those they hold). A paste into the same
  design makes instances of the same block; into another design, a block
  of the same name and content is that block, another of the name takes
  the copy renamed `Slot (2)`, and a missing block is added, in the
  paste's undo step.

| Query | Fields | Notes |
|---|---|---|
| `sketch_blocks` | | `blocks`: `id`, `name`, `instances` (in sketches and blocks), `holds` (the blocks it holds), `entities`, `outline` (its curves as polylines in its frame, for a preview), `bounds` [x0, y0, x1, y1]; `open`: `sketch`, `instance`, `block` while a block is being edited |

## The order of occurrences among their siblings

A parent component's occurrences are kept in an order: the order the
browser and the queries (`components`, `instances`) list them in, kept
in the design file by the order of
`occurrences` (a file saved before opens as it is). A new occurrence comes
last.

## Assembly cuts

- **What shows them:** the `instances` query lists, for a machined
  occurrence, its pieces in place of the bodies they stand for, each with
  `machined_from` (that body's uid); its `name`, look and visibility are
  that body's. Everything that goes by the instances uses them: the view,
  drawings of the assembly, STEP, mesh and 3MF exports, mass properties,
  interference and contact sets. The `bodies` query and a component's
  bodies list the definition only; the Bill of Materials counts the
  occurrence as the part it machines (one row per part, as before).
  `body_component` of a piece is the component it machines; joints and
  references to a face the cut made name it on its piece.
