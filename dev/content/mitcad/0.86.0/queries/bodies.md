{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "bodies",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/bodies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/bodies.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `bodies` | `properties`, `volumes`, `versions`, `bbox`, `bbox_known` | `uid`, `name`, `component` (when not the root's), `visible`, `material`, `appearance`, `face_appearances` ([Appearances of faces](#appearances-of-faces)) (when set), `mesh`: true for a mesh body ([Mesh bodies in surface operations](#mesh-bodies-in-surface-operations)); with `"properties": true` also `kind` (`solid`, `sheet`: faces or open shells, `mesh`, `empty`), `volume`, `area`, `center`, `bbox` {`min`, `max`} (in the component's coordinates), `faces`, `edges` (counts); with `"volumes": true` only `volume` (cheaper); with `"versions": true` also `version`, the shape's version as 32 hexadecimal digits, which changes whenever the body's shape does (mitcad#689: MCP's command results list the bodies a command changed); with `"bbox": true` also `bbox` without the other properties (mitcad#714: the boxes in MCP's `changes`), measured beside each other, except for the bodies `bbox_known` names ({uid: version}) at their current versions (mitcad#2021: MCP's snapshot after a command measures only the bodies it added or changed) |

Tutorial pages read the design

| `query` | Fields | Answer |
|---|---|---|
| `bodies` | | `count`, `solids` (how many are solids), `bodies`: `uid`, `name`, `kind` (`solid`, `sheet`, `mesh`, `empty`), `solid`, `volume` (mm³), `visible`, `component` (a component's body) |

#### Feature definitions > extrude > Assembly scope for Extrude Cut

Exclusions are no references (mitcad#1236). An occurrence in `excluded` or a
body in `excluded_bodies` names what the cut leaves alone, so it makes the cut
a dependent of no feature that builds that occurrence's bodies or that body:
the `dependents` query does not list the cut for them, `delete_feature`
deletes them without refusing, `delete_feature` with `"dependents": true`
does not take the cut along, and they may be suppressed or moved after the
cut. An exclusion of an occurrence that is not placed yet at the cut, or of a
body that is not there at the cut, leaves nothing alone there and does not
fail it. When a delete (`delete_feature`, `delete_occurrence`, `build_remove`) takes the
excluded occurrence or body out of the design, or the feature that made the
body, the exclusion is dropped from the scope: the cut keeps working, and the
command's result has an `info` notice about the cut (`target`: its uid) for
each exclusion dropped. Undo restores it. The real references keep their
dependencies: an explicit scope's `included` components, `participants`,
`object_links`, the profile's sketch and its projections, and planes on
another component's geometry. The cut scope is the only stored list of what
something leaves out: `combine` (its tools and `tool_links`), `split_body`
(its tools and `tool_links`), the moves (the bodies and occurrences they
move), the patterns (their objects) and Section Analysis (its plane's and
axis' occurrences) name only what they use, so what they name stays a
reference; the `interference` query's `bodies` are a query's input, not
stored in the design.

### Feature definitions > Patterns

- `objects`: `bodies` (each copy a new body), `features` (their tool
  bodies combined with the bodies again by the feature's operation; only
  features that leave a tool, see [Adding to the API](commands-2.md#adding-to-the-api),
  and fillets and chamfers, below)
  or `faces` of one body (with planar caps where they meet the body they
  bound a boss, joined, or a pocket, cut). A pattern or mirror of
  features among the `features` (a pattern of patterns) stands for its
  originals at each of its elements (the original's too, not the
  suppressed ones): the copies go to every product of the inner and the
  outer elements, the inner one applied first. A feature that the
  `features` reach at the same place more than once (a mirror of a
  feature and of a mirror or pattern whose original it is) is copied once
  there. A pattern or mirror of bodies among the `features` (mitcad#547)
  stands for its bodies as they were before it, at each of its elements:
  the copies of those bodies go to every product of the elements, new
  bodies `<pattern>.b<k>` (k counting them in order) or, with `combine`,
  joined to the body (as the patterns before left it) where they touch —
  FreeCAD's MultiTransform of the whole body, each copy of the body
  scaled and skipped on its own. Such patterns cannot be mixed with
  features. Patterns of faces cannot be patterned again.

### Feature definitions > pattern_at_points

Preview adds `anchor:{point:[x,y,z],world:[x,y,z],mode,policy}` and the normal
pattern `elements` (identity first). `mode` is `automatic` or `selected`; `policy`
is `component_origins`, `hole_placements`, `thread_faces`, `source_bounds` or `selected_point`.
`instances:[{body,occurrence,transform,visible}]` lists added occurrence/body pairs
with 4×4 world-transform rows. `removed_instances:[{body,occurrence}]` removes
existing pairs during an edit preview; unchanged shared body IDs stay in `bodies`.

### Feature definitions > bounding_solid

A new body (`BoundingSolid<n>`, mitcad#460): the box around the bodies,
grown by `margin` on every side (a negative margin shrinks it; one that
leaves no box fails the feature). `bodies` empty or left out: every body
of the feature's component at its point of the timeline (an earlier
bounding solid too). The box is aligned with the component's axes and
holds the bodies' exact geometry (`Kernel::bounding_box`, the tight box
of their faces, not of a display mesh); it is built with the box
primitive (`Kernel::primitive`), so its faces are named as a box's:
`<feature>:bottom` at the lowest z, `top` at the highest, `side0` at the
lowest y, `side1` at the highest x, `side2` at the highest y and `side3`
at the lowest x. The bodies are only read: the box is built again from
them on every recompute and follows their edits and the margin's. A body
is listed once and must be of the feature's component; no bodies at all
fails the feature. Patterns and mirrors cannot repeat it as a feature (it
has no tool); its body is patterned, mirrored or moved like any other.

### Feature definitions > base

- `bodies`: B-rep data (OCCT's binary format, zlib-compressed, base64;
  `compression` may be `"none"`) with an optional `name` and `color`
  (sRGB, 0..1); `mesh` marks a mesh body (triangles only, from STL or
  OBJ). In a project the data is a reference into the project's store
  (`sha256` instead of `data`, see [Design files](commands-2.md#design-files)). A
  linked design's body records the `material` and `appearance` (ids in
  this design) its source design gives it ([Materials of inserted
  components](commands-2.md#materials-of-inserted-components-mitcad1921)); they do not
  change the body.

### Feature definitions > Mesh bodies in surface operations

A mesh body (triangles without surfaces: STL and OBJ files, the face sets
of IFC files and the meshes of other imported models; `kind` `mesh` in the
`bodies` query) has no surfaces for the operations that intersect, offset
or round faces (mitcad#399; OCCT's boolean read a face's null surface and
crashed on Windows, mitcad#392). The features refuse one before the
geometry kernel gets it (`features/surface_bodies.rs`), with an error
naming the body:
`body F5.b0 (from Base1) is a mesh body (triangles without surfaces), which Combine cannot use; it works on solid and surface bodies`.

### Commands > Visibility and display

- Body commands are undo steps (`Hide Body1`, `Show Body1`, `Set Material
  of Body1`, …) unless nothing changes; the body must exist at the
  marker. The `bodies` query and the design file list `"visible":
  false`, `"material"` and `"appearance"` when set, and `"appearance_set_by_hand":
  true` for an appearance that is not its material's. Built-in materials:
  `steel` (7.85 g/cm³, the default), `stainless_steel`, `cast_iron`,
  `aluminum`, `copper`, `brass`, `titanium`, `abs`, `pla`, `nylon`,
  `polycarbonate`, `glass`, `water`, `resin_standard`
  (`core/model-base/src/analysis.rs`, `core/model/src/material.rs`), and
  the woods and panels `wood_pine`, `wood_oak`, `wood_birch`,
  `plywood_birch`, `mdf_raw` (mitcad#1706, their values from the bundled
  dataset); a design's own materials and components'
  default materials are in [Materials](commands-2.md#materials).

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

### Commands > Appearances

| Command | Fields | Result |
|---|---|---|
| `create_appearance` | `id` (letters, digits, `_`, `-`; the next free `custom<n>` when left out), `name` (`Appearance<n>` when left out), `based_on` (a library or document appearance whose parameters it starts from; the defaults above without it), any parameters | `id`; undo step `Create Appearance Red` |
| `edit_appearance` | `id`, `name` and any parameters (`"texture": null` removes the texture) | undo step `Edit Appearance Red` unless nothing changes; the library's are refused (copy one with `based_on`) |
| `delete_appearance` | `id` | `bodies`: those that used it, which get the default look, and `faces` (`{"body", "face"}`) that used it, which get their body's, in the same undo step `Delete Appearance Red` |

- The `appearances` query lists the library's appearances in the
  application's order, then the document's: `id`, `name`, the
  parameters, `library` (true for the built-in ones), `display_color`
  (sRGB: the colour of the shaded view and exports; the base colour,
  times the texture's `tint` in linear light where it has one,
  mitcad#3712),
  `class` (its own, a library appearance's by its id, else `other`;
  mitcad#1102),
  `bodies` (the uids of bodies that use it, also those not at the marker)
  and `faces` (`{"body", "face"}` of faces that use it).

### Commands > Appearances of faces

- The `bodies` query lists them per body as `face_appearances`: `[{"face"
  (as assigned), "appearance", "faces" (a name of each face it finds at
  the marker; empty when the face is gone)}]`, left out when there are
  none.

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

## Preview

`preview` takes an `add_feature` or `edit_feature` command and evaluates
it on a copy of the document without committing it. An `add_feature`'s
`component` (mitcad#1856) evaluates it in that component, as
`add_feature` would add it there; the active one when left out. The
result:

- `bodies`: all bodies at the marker after the command (`changed`: new or
  modified by it); `removed`: the bodies it removes; `warnings`: what a
  feature that succeeded built with caveats (the `status` stays `ok`).

## Components and occurrences

- **Shared definitions.** A component's bodies are built once, in its own
  coordinates; every occurrence shows them placed by its transform, and a
  component placed in another is placed again with every occurrence of
  that one. The `bodies` query lists the definitions, the `instances`
  query the bodies as placed in the design. For display, draw each
  instance's `body_shape` moved by its `transform`.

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

| Query | Fields | Result |
|---|---|---|
| `components` | | `active`; `design_preset` (`hybrid`, `assembly`, `part` or null, [Design presets of new and closed designs](#design-presets-of-new-and-closed-designs-mitcad3547)); `components` (the root first): `uid`, `name`, `created_by`, `link` (path), `library` (a library part's record, or null), `features`, `bodies`, `occurrences` (count), `policy` ([Design policy](commands-2.md#design-policy)); `occurrences`: the tree from the root, each `uid`, `name`, `path`, `component`, `transform` (rows, in the parent, at the marker), `world` (4x4 into the design; inside a flexible occurrence where it is for that one), `grounded`, `visible`, `children`; a flexible occurrence also `flexible` and `joint_values` ([Flexible subassemblies](#flexible-subassemblies-mitcad1793)) |
| `instances` | `properties`, `hidden` (default false) | the bodies as placed: `path` (occurrence uids), `occurrence` (path name, empty for the root's), `component`, `component_name`, `body`, `name`, `visible`, `transform` (4x4); with `properties` the placed body's `volume`, `area`, `center`, `bbox` |

### Import and export > STEP assemblies as components

A STEP file whose product structure places parts (two placed parts or
more in all) comes in through `import_file` as components unless
`"structure": "base"` (code: `core/model/src/exchange/assembly_import.rs`,
the reader `geometry/io` `read_step_structured`, the kernel's
`read_file_structure`):

- So repeated parts share their B-rep: the `bodies` query lists each
  part's bodies once, the `instances` query each placed copy, the design
  file holds each part's data once, and the view meshes it once.

- The result: `uid` and `name` of the first part's base feature,
  `bodies` (every part's, once), `"structure": "components"`,
  `components` (in the order they were made: `uid`, `name`,
  `occurrences` (uids), `feature` (the base feature, null for an
  assembly), `bodies` (count)), `occurrences` (the count placed), and
  `warnings` when something was left out. A file without such a
  structure, and `"structure": "base"`, give the result of one base
  feature, without `structure`.

### Import and export > Coordinates and placements of exports

Every format has the bodies where the design shows them:

- `occurrence` (uids `O1/O4` or names `Arm:1/Pin:2`): only the placements
  by this occurrence and the occurrences in it. Listed bodies must be
  placed there (`Pin is not placed in Arm:1`); without `bodies`, the
  bodies it places. A hidden occurrence asked for is written.

### Import and export > 3MF

- Sheet and empty bodies cannot be printed: listed in `bodies` they are
  an error (`Surface is a sheet body; 3MF takes solids and mesh bodies`);
  when all bodies are written they are left out and listed in `skipped`.

### Import and export > USDZ

- **Hidden bodies:** without `bodies`, hidden bodies, bodies placed only
  by hidden occurrences and the placements of hidden occurrences are left
  out (`skipped`: `hidden`, `in hidden occurrences only`; empty bodies:
  `an empty body`). Listed bodies are written where they are shown, by
  all their occurrences when none is shown, as the other formats. An
  `occurrence` asked for is written even when it is hidden; hidden ones
  inside it are left out.

### Import and export > Base features from shapes

An importer that builds bodies itself adds them without files:

- C++: `Document::add_base_feature(const ShapeList&, json)` with
  `{"name", "source", "operation", "participants", "bodies": [{"name",
  "color"}, …]}` (all optional; `bodies` by shape index).

- `Document::import_f3d(path, json)` imports the bodies of an .f3d/.f3z
  file without history, one base feature per body (`{"history": true}`
  also takes the `.smbh` blobs, `{"owners": true}` bodies of which only
  faces are saved, `{"text": true}` returns a summary instead of JSON).
  The file's mesh bodies come in after them, one base feature each,
  placed as the import with the timeline places them, with the physical
  material and appearance their records name (mitcad#1376); the report's
  `meshes` lists each: `source` (its container), `triangles`, `feature`
  (and `feature_name`, as the bodies in `imported`), `bodies`, `appearance` and `material` (the body's ids, null where none
  came in), or `error` for one that could not be read; `mesh_gaps` says
  what of their materials and appearances did not come in. The import is
  one undo step.
  `mitcad::bridge::f3d_bodies` (`core/cpp/bridge/exchange.hpp`, also
  callable from Rust) builds the bodies of an .f3d file into a
  `ShapeList` with their blob, record and build report.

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

#### Import and export > .f3d import with the timeline > Appearances and materials of the file

The report's `appearances`: `bodies`, `bodies_set` (the stored design's
solids, and those whose replayed body got the file's appearance),
`faces`, `faces_set`, `materials`, `materials_set`, `overrides`,
`overrides_set`, `not_in_design` (body records of bodies the stored
design does not hold: a snapshot blob's copies of bodies the history
holds, bodies taken by later operations), `hidden` and `hidden_set` (the
file's bodies whose light bulb is off, and those hidden, mitcad#1175;
left out when none),
`appearances` (each made: `id`, `name`, `asset`, `schema`, `preset`,
`base_color`, `notes` on what MitCad's parameters do not hold —
translucency, emission, bump maps — and `texture`: the image the colour
comes from with its `size` and `offset` in mm and `rotation`, which the
file does not hold, and `maps`: the images of its other maps by
MitCad's map name, `roughness`, `normal`, `bump`, `cutout`, mitcad#313,
which it does not hold either, so no texture set is made from them), `physical_materials` (`asset`, `preset`, `name`,
`category`, `classification`, `density` kg/m³, `mitcad`, `bodies`) and
`gaps` (what did not come in, and why). The readable report gives a line
`appearances: bodies x/y, faces x/y, …`. Left out when the file has none.

#### Import and export > .f3d import with the timeline > From the dump IR

| IR `objectType` | MitCad | Fields |
|---|---|---|
| `FilletFeature` | `fillet` | each `edgeSets[]` item a set: `ConstantRadiusFilletEdgeSet` → `constant` (`radius`), `ChordLengthFilletEdgeSet` → `chord_length`, `VariableRadiusFilletEdgeSet` → `variable` (`startRadius`, `endRadius`; `midRadii` with `midPositions` → `mid`), an asymmetric set (`offsetOne`, `offsetTwo`, `isFlipped`) → `asymmetric` (`distance1`, `distance2`, `flip`; `offsetOne` on the face on the left of the file edge's direction, the other face with `isFlipped` (mitcad#3922), the other way round a guess the history may pick); `continuity` Curvature (or legacy `isG2`) → `curvature` with `tangencyWeight` → `tangency_weight`, except on an asymmetric set, which the file rounds with the conic whatever its flag says (that reading only after the conic ones, as a guess, mitcad#3922); `isTangentChain` → `tangent_chain`; `isRollingBallCorner` → `rolling_ball_corners`; entities that are faces → `faces`, a feature → its faces. a variable set takes `"law": "natural"` and, as one edge without a tangent chain, the `start_vertex` at the file edge's start point (mitcad#3687); a set with mid radii is matched within the plain tolerance. G2 and asymmetric sets and setback corners follow MitCad's own conventions, so they are matched against the history within 0.5 %; what the kernel cannot build falls back |
| `ChamferFeature` | `chamfer` | `EqualDistanceChamferEdgeSet` → `equal_distance`; `TwoDistancesChamferEdgeSet` → `two_distances` with `reference_face` = the face left of each edge (sets split by face), `isFlipped` → `flip`; `DistanceAndAngleChamferEdgeSet` → `distance_angle` with `reference_face` = the face right of the edge, `isFlipped` → `flip`; `cornerType` `ChamferCornerType`, `MiterCornerType`, `BlendCornerType` → `corner` `chamfer`, `miter`, `blend` (miter and blend matched within 0.5 %) |
| `ShellFeature` | `shell` | `inputEntities` faces → `faces`, a body → none; `insideThickness`, `outsideThickness`, `isTangentChain`, `shellType` RoundedOffset → `rounded` |
| `DraftFeature` | `draft` | `inputFaces` → `faces` (one feature per body), `plane` (a planar face or a plane) → `plane`, `draftDefinition.angle` → `angle`, `isTangentChain` → `tangent_chain`; `flip` for a face (the `.f3d` file pulls out of the material) or `_ipt_flip` (the `.ipt` decoder's, from the pull direction it read, mitcad#2789), the other way a guess after it; a second angle and a parting-line draft about one face as guesses; a zero angle, several neutral faces or parting faces → fallback (mitcad#1363) |
| `OffsetFacesFeature` (Press Pull) | `offset_face` | `faces` (one feature per body), `distance` |
| `DeleteFaceFeature` | `delete_face` | `deletedFaces` by their names (one feature per body); the faces are found among the replay's by a point on them |
| `ReplaceFaceFeature` | `replace_face` | `targetFaces`: a construction plane → `plane`, one face → `face` (a planar face of a body the replay lacks → a fixed plane), all faces of one body or a body → `body`. Dumps do not record the faces replaced (`sourceFaces` or `inputFaces` are read when a dump has them): the history gives them, the faces of the body the next state changed whose points it no longer has on its faces; listed in full with `tangent_chain` false. Matched against the history within 0.5 %; without a history, or with a target the replay lacks (a curved face of a surface body), fallback |
| `SplitBodyFeature` | `split_body` | `splitBodies` → `bodies`, `splittingTool` → plane / face / body / sketch (a plane the file no longer has comes with the geometry it kept), further tools of the file's selection (`splittingTools`) → `more_tools`, `isSplittingToolExtended` → `extend`; IR body names after the step name the pieces |
| `RemoveFeature` | `remove_body` | `itemToRemove` (a body) → `bodies`; the body leaves the history's states from the replay's on |
| `SplitFaceFeature` | | not translated (fallback) |
| `CombineFeature` | `combine` | `targetBody` → `target`, `toolBodies` → `tools`, `operation` (Join/Cut/IntersectFeatureOperation), `isKeepToolBodies` → `keep_tools` (tools consumed: the history's copies of them are left out from the combine's state on, mitcad#96); `isNewComponent`: the combine goes into the component the import puts the item in |
| `MirrorFeature` | `mirror` | `patternEntityType` + `inputEntities` → `objects` (Faces → faces of one body, Features, Bodies; not Occurrences), `mirrorPlane` (origin `XY`/`XZ`/`YZ` → origin plane; other construction planes → a fixed plane from `geometry`; face fingerprint → face), `isCombine` → `combine` (the stream decoder's, then the other way as a guess; not given: separate copies, then joined), `patternComputeOption` → `compute` |
| `RectangularPatternFeature` | `rectangular_pattern` | `directionOne/TwoEntity` → axes (origin X/Y/Z, edge, fixed from `directionOne/Two` when the entity is null or a sketch line), `quantityOne/Two`, `distanceOne/Two`, `isSymmetricInDirectionOne/Two`, `patternDistanceType` (Extent/Spacing), `patternComputeOption`, `suppressedElementsIds` → `suppressed_elements` matched by `outputs.patternElements[].transform`; without directions (the oldest item version, mitcad#74) the history checks guesses: direction one along an origin axis, two across it at 90°, 60° or 120°, both symmetric or not (`core/import/docs/f3d-history.md`). For this and the circular and path patterns, tapped holes among the features come with their threads, then (inferred) without them: a pattern whose copies the file keeps as plain bores (mitcad#733) |
| `CircularPatternFeature` | `circular_pattern` | `axis` (a sketch circle or arc: the axis through its centre, the line the stream decoder's `_f3d_axis` gives where the sketch faces the other way; an axis entity not found: that line), `quantity`, `totalAngle` → `angle`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds` |
| `PathPatternFeature` | `path_pattern` | `inputEntities` → `objects`, `path` (one sketch curve → `{"sketch", "curve"}`, lines and arcs of one sketch → `{"sketch", "curves"}`; edges are not translated), `quantity`, `distance`, `patternDistanceType`, `startPoint` → `start`, `isFlipDirection` → `flip`, `isOrientationAlongPath` → `along_path`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds` (mitcad#468). The stream decoder gives the flip, orientation and symmetry, and instead of `startPoint` the patterned objects' centre → `start_point`; a pattern of features that made no body → `combine` (mitcad#673). Where a flag is not given: the default, then the other way as a guess the history checks ([core/import/docs/f3d-history.md](../../import/docs/f3d-history.md#path-patterns-mitcad468)) |
| `MoveFeature` | `move` | bodies of `inputEntities`; `transform` (rigid, cm) → `free` matrix, or `moveFeatureDefinition` (`TranslateXYZ`, `TranslateAlongEntity`, `Rotate`, `PointToPoint`, `PointToPosition`) to keep it editable; moves of faces are unsupported |
| `CopyPasteBody` | `move` with `copy: true` | `sourceBody` (decoded from the file's item inputs), an identity `free` move; a cut and paste into another component is not translated, and one whose body the file lost keeps the cached result |
| Align (not in the API) | `move` (`free`) or `align` | |
| `ScaleFeature` | `scale` | `inputEntities` (bodies), `point` (origin point → origin, vertex, else fixed), `isUniform`, `scaleFactor`, `xScale`, `yScale`, `zScale` |
| `Box/Cylinder/Sphere/TorusFeature` | `box`, `cylinder`, `sphere`, `torus` | sizes from `parameters.model` by `createdBy` (`DistanceX` the width and `DistanceY` the length of a box); the placement (not in the API) from the stream decoder: `plane` (the plane or face), `frame` and `placement` (4x4 matrices in cm: the point `p` of the primitive's own frame is at `frame * placement * p`; the box's width along its x, its length along y, its height along z; the cylinder's, sphere's and torus' base or centre at the origin, the axis z), `operation`, `participantBodies`, a torus' `torusPosition`; the matrices are expressed in the frame MitCad gives the plane (a box whose edges run along it and whose base lies in it, an axis along its normal), a face the replay has not (the history state lacks it) by the replay's planar face in the same plane |
| `SweepFeature` | `sweep` | `profile` → `profiles` (as for extrude), `path` → `path`, `guideRail` → `guide_rail` with `rail_point` `plane` (mitcad#469), `orientation` (Perpendicular/ParallelOrientationType), `twistAngle` → `twist_angle`, `taperAngle` → `taper_angle`, `profileScaling` (SweepProfileScale/Stretch/NoScalingOption) → `profile_scaling`, `distanceOne`/`distanceTwo` → `extent` `partial` unless both 1, `isDirectionFlipped` → `flip` (with a guide rail the other way first; then the other direction where a partial extent or a rail makes it differ), `operation`, `participantBodies`; `guideSurfaces` → `guide_surfaces` (mitcad#157: each face found by its fingerprint, as other face inputs, with every piece of it the replay splits; a `guideRail` given with them is not used; perpendicular only; faces without geometry → fallback); a path or guide surface on another component's body → `body_links` (mitcad#161), the sweep in its profile's component; a path edge the replay splits → its pieces in order; `extent` FullExtents and `isSolid` false → fallback. From the stream decoder, which gives a profile's sketch only and neither `orientation`, `profileScaling` nor `isDirectionFlipped`, the history picks among the sketch's regions, `distanceTwo` 0 as none or as given, both directions, perpendicular then parallel (scale, then stretch and none with a rail) |
| `LoftFeature` | `loft` | `loftSections[]` by `index`: `entity` a profile → `profile`, a face → `face`, a path of a body's edges (`PathEntity` items of `BRepEdge`s, or one edge; the section of tangent and smooth conditions) → `face`, the face of that body the edges go round (each of them borders it and it has no others), a sketch point, a construction point or a vertex → `point`; first and last `endCondition`: `LoftFreeEndCondition` → none, `LoftPointSharpEndCondition` → `point_sharp`, `LoftDirectionEndCondition` → `direction` (`angle`, `weight`, `"fit": "quarters"`, mitcad#2794), `LoftTangentEndCondition` → `tangent`, `LoftSmoothEndCondition` → `smooth`, `LoftPointTangentEndCondition` → `point_tangent` (`weight`); `centerLineOrRails` with `isCenterLine` → `centerline`, else `rails`; `isClosed` → `closed`, `isSolid` false → `surface`; `operation`, `participantBodies` (the IR has no ruled loft). A loft with end conditions or rails is kept when it matches the history within 0.5 % (see [loft](#loft)). A profile without its area (the stream decoder gives its sketch only) is each of the sketch's regions in turn, the history picking, at most twelve choices of all sections |
| `PipeFeature` | `pipe` | `path`, `sectionType` (Circular/Square/TriangularPipeSectionType) → `section`, `sectionSize` → `size`, `isHollow` with `sectionThickness` → `thickness`, `distanceOne`/`distanceTwo` → `extent`, `operation`, `participantBodies`. Without `sectionType` and `isHollow` (the stream decoder): a solid circle first, then hollow with `sectionThickness`, square and triangular, the history picking |
| `CoilFeature` | `coil` | the sizes (`parameters.model` by `role`), `coilType` (`PitchAndRevolution`, `RevolutionAndHeight`, `PitchAndHeight`, `SpiralCoilType`) → `helix`, `sectionType` → `section`, `sectionPosition` → `section_position`, `isClockwise` (the default is true: a right-handed helix) → `clockwise` (inverted), `angle` → `angle`, `plane`, `frame` and `placement` as for the primitives (the coil must rise along the plane's normal and start on its x axis), `operation`, `participantBodies` |
| `RibFeature`, `WebFeature` | | not translated (fallback): no inputs are recorded besides thickness and depth |
| `RibFeature` of the `.ipt` decoder | `rib` | (mitcad#2790) `ribCurves` (`PathEntity` items of sketch curves in order along the chain) → `curves`, `thickness`, `thicknessLocation` → `thickness_location`, `extent` (`to_next` or `depth`), `_ipt_flip` (the decoder's flip that grows the rib to the side the file's does) → `flip`, the other side as a guess after it, `participantBodies` → `participants`; `_ipt_rib_error` (what the decoder could not settle) → fallback |
| `BoundaryPatchFeature` of the `.ipt` decoder | `patch` | (mitcad#2790) `profile` (profile references measured by area and centroid, as an extrusion's) → `profiles`, the sketch's regions picked as an extrusion's are; regions alike as guesses |
| `ThreadFeature` | `thread` | `inputCylindricalFaces` (resolved through `point_on_face`) → `faces`; `threadInfo`: `threadType` ISO Metric profile and other metric `M` sizes → `iso_metric`, ANSI Unified → `unified`, BSP Pipe Threads → `whitworth` with `G <size>-<tpi>` → `G <size>`, NPT and ANSI Taper Pipe Threads → `npt`, ISO Taper → `iso_taper` (mitcad#733), others fallback; `threadDesignation` → `designation`, `threadClass` → `class` when MitCad lists it for the face's side (else left out), `isRightHanded` → `right_handed`; `isModeled` true → `modeled` with `diameters` from `majorDiameter`, `minorDiameter` and `pitchDiameter` and the `angle` the next history state shows on each face (one `thread` per face; Whitworth and ISO 7-1 fall back); a taper pipe thread (`isTapered`, the stream decoder's `_f3d_taper`) takes `diameters` where it starts: the pitch diameter at its small end grown by the taper over its length, the height above and below it, tried first without sizing the faces; `isFullLength` false → `length` (`threadLength`), `offset` (`threadOffset`) and `location` (`threadLocation`, swapped where MitCad's cylinder axis runs against the face's `geometry.axis`). First with an `offset_face` of each face to the thread's major (external) or minor (internal) diameter, as the file sizes threaded faces, and one of each chamfer at the face's ends (a cone about its axis from an end circle, narrowing away from a shaft, widening away from a bore) by the radial step times the cosine of its angle to the axis, so that it moves along the radius with the face as in the file (mitcad#335); a rounding at the face's ends (a torus about its axis centred in an end's plane, its tube meeting the face along the end circle, with one other neighbour) keeps its radius and moves with the face, as the file moves the fillet under a screw's head: a `delete_face` of it before the offset and a `fillet` of the edge between the face and that neighbour with its radius after (mitcad#3924); then with a tube between the two radii (`cylinder`s and `combine`s) cut from or joined to the body, then without |
| `HoleFeature` tapped (`holeTapType` Tapped) | `hole` + `thread` | the hole with its diameter (then `tappedHoleInfo.minorDiameter`), and a `thread` on `hole<i>.wall` with the size of `tappedHoleInfo` (as for `ThreadFeature`; for `thread.isModeled` modelled with its diameters and the angle the thread's state shows on each wall, measured on the hole made alone first, one `thread` per angle, mitcad#733), and for `thread.isFullLength` false `length` and `offset` from the hole's start (`low_end`); a taper pipe thread (cosmetic too) with its `diameters` at the start and `low_end` (the hole's start, mitcad#733); then the hole without the thread. The stream decoder takes a hole's thread from its sub-items, else the thread that names the hole; a modelled or taper pipe thread's operations end the hole's state |
| `HoleFeature` | `hole` | `position` (the stream decoder: every point of `_f3d_positions`) on the planar face named by `holePositionDefinition` or through the point, `holeType` Simple/Counterbore/Countersink with `counterboreDiameter`/`Depth` or `countersinkDiameter`/`Angle`, `holeDiameter`, `tipAngle` (180° → `flat`), `extentDefinition` `DistanceExtentDefinition` → `distance`, `ThroughAllExtentDefinition` or `AllExtentDefinition` → `through_all` (others fall back; with the stream decoder's `_f3d_through_all` through all first, checked by the history), `isDefaultDirection` false → `flip`; one hole whose `holePositionDefinition` (`PlaneAndOffsetsHolePositionDefinition`) gives two edges and their distances → `face_offsets` first, on a cylindrical face one face and a distance from it → `cylinder_offset` first (mitcad#719), unless the hole they give does not lie where the item's state has its hole (points round the inside of its wall in the state's material) while the point's does: then after the point (mitcad#733); a tapped hole's modelled thread is checked against the thread's own state (the hole's last); without a position, the holes the history shows (tried after the decoded definitions) |
| `Joint` | `joint` | in the component its occurrence paths start in (`_f3d.context_component`); `occurrenceOne` → `a`, `occurrenceTwo` → `b` (`_f3d.path` of occurrence objects → occurrence uids, occurrences of components of other documents included: they are occurrences of empty components; a level inside one leaves the joint out); each side's stored frame (`_f3d.frames`, else `geometryOrOrigin*`) on geometry of the side's component that gives it (a joint origin, construction geometry, a circular edge, a planar face or a face of revolution, with a `frame_override` for the rest; on a component of another document its `"origin"`), else a fixed plane; `jointMotion` → `kind` (`slide_axis` by the motion's slot), the values the motions have where the file places the occurrences (from the frames, mitcad#87: a joint that cannot hold there is not added), `rotationLimits` → `rz`'s and `slideLimits` → the slide's `limits` where they hold those values (else left out), the values → `position` where the rest value is another; `_f3d.opposed` → `flip`, `angle` → `angle`, `offset` → `offset` (an offset the file stores rounded takes the placements' value, mitcad#81), `offsetX`/`offsetY` move `b`'s origin. Kept only where every occurrence stays where it was or goes where the file places it after the item or at the end of its timeline (the occurrences' `_f3d.placements`, else its last captured position, else its stored transform); else an `as_built_joint` of the placements with a warning ([core/import/docs/f3d-components.md](../../import/docs/f3d-components.md#joints)) |
| `AsBuiltJoint` | `as_built_joint` | `occurrenceOne`/`Two` → `a`/`b`, `relative` from the placements at its point of the timeline (`_f3d.placements` checked against them, a warning where they differ), `jointMotion` → `kind`, its motion frame `origin` the recorded frame (on geometry of `b`'s component, else of `a`'s, else fixed on `b`), its limits where the recorded placement is the file's and they hold 0 (a rest value other than 0 → `position` 0) |
| `RigidGroup` (an as-built joint of motion type 11) | `rigid_group` | `occurrences` → the occurrences of its component they are or are in (members below the top level and inside components of other documents move with them); with the component's own geometry among them, rigid `as_built_joint`s of each to it |
| `JointOrigin` | `joint_origin` | in the owning component: `geometry` → geometry that gives the frame before `angle` and `offsetZ` (`"origin"` for the component's origin point, a face or edge, else a fixed plane), `angle` → `angle`, `offsetZ` → `offset`; checked against the file's frame, else that frame fixed |
| `GroundOccurrence` | | `occurrence` → the occurrence is grounded; with `isGrounded` false (an unground item, mitcad#2706) it is freed again: an occurrence ends grounded where its last ground item grounds it |
| `Snapshot` (captured position) | `capture_position` | one per component whose occurrences it places: `positions[]` (`occurrence` paths from the item's component, `transform` there; for a captured position of joints' values, the occurrences whose `_f3d.placements` name it) → each occurrence at its placement in its parent; positions inside components of other documents and of grounded occurrences are left out (`partial`) |
| `GeometricRelationship` | `constraint_set` | in the component its rows' paths start in, a row per decoded constraint (`rows[]`): side two → `a`, side one → `b` (a point or an axis on a plane: it → `a`, the plane → `b`); each frame (`_f3d.frames`) on geometry of the component the path ends in that gives its plane, axis, circle or point (nearest the picked point first), else fixed geometry with the frame; on a component of another document fixed geometry there; two planes, a plane and a circle, a point or an axis on a plane, two axes → `align`, two circles → `insert`, a centring → `center` (`a`, `a2`, `b`, `b2`), an angle → `angle`; `flip` and the sign of `offset` (the parameter, negated where MitCad's normal is the other way) from the references where the file places the occurrences; a side inside a component of another document whose document is not linked goes on that component's occurrence in this design, its frame moved by where the file places the side's own occurrence inside it (the placement kept with its faces and edges, `_f3d.context`); rows that do not hold there, sides inside components of other documents without that placement and circles on components of other documents are left out with the reason ([core/import/docs/f3d-components.md](../../import/docs/f3d-components.md#assembly-relationships)) |
| `TangentRelationship` | `constraint_set` | one `tangent` row between the planar, cylindrical or spherical faces the file's points lie on (`flip` where they touch inside); else left out with the reason |
| Items the stream decoder names by their class only (`ComponentInsert`, `Group`, `FlangeFeature`, ...) | | those without geometry are skipped with what they are, the others are not translated (fallback) with the reason ([core/import/docs/f3d-components.md](../../import/docs/f3d-components.md#items-without-a-translation)) |

### Import and export > FreeCAD import (.FCStd)

The result: `file`, `design` (the document's label), `items` (objects),
`bodies`, `counts` (objects per outcome: `body`, `component`,
`occurrence`, `parametric`, `partial`, `fallback`, `included`,
`skipped`) and `report`:

- `program_version`, `schema_version`, `units`, `objects_by_type`;

- `items`: per object `index`, `name`, `label`, `type`, `outcome`,
  `note`, `bodies`, `component`, `stale` when its stored shape may be out
  of date;

- `bodies`: each with its `object`, `file` when from another document,
  `uid`, `name`, `component`, `kind`, `volume`, `area`, `center` in its
  component, `color`, `visible`;

- `placed`: where each body, part, link and array element of the
  document shows its geometry: `path`, `bodies`, world `volume`, `area`
  and `center`;

- `components`, `occurrences`, `files` and `missing_files` (linked
  documents), `stale`, `warnings`;

- `sketches`: per sketch `object`, `label`, `outcome`, `feature`,
  `component`, `plane`, FreeCAD's `geometry` and `constraints` counts,
  MitCad's `entities`, `mitcad_constraints`, `dimensions`, `error` of the
  solved points, `dropped`, `notes`, `dimension_sources`, `expressions`,
  `shape` against the stored shape, and the profile curves' `edges`,
  `length` and world `center`;

- `features`: the history in timeline order, per object `object`,
  `label`, `type`, `body` (its PartDesign Body), `outcome`, `features`
  (the MitCad features made), `mitcad` (their type), `check` against the
  stored shape (`volume`, `area`, `center`, `solids` and FreeCAD's,
  `distance`, `pass`), `notes` (which reading was kept, or why it fell
  back) and a fallback's `fallback_group` (mitcad#539): `missing` (a
  translation MitCad does not have yet: the reason says "not
  translated"), `no_counterpart` (a scripted object, a plain shape, or
  one FreeCAD failed itself), `other` (translated, but it did not build or
  give FreeCAD's shape); the readable report counts them (`fallbacks by
  group: …`);

- `parameters`: per parameter `name`, `source`, `object` and its `cell`,
  `property` or `constraint`, `describe`, FreeCAD's expression
  `freecad`, MitCad's `expression`, `value`, `freecad_value`, `outcome`
  (`parameter`, `value`, `mismatched`, `skipped`) and `note`;

- `expressions`: every expression FreeCAD binds to a property: `object`,
  `path`, `expression`, `mitcad`, `outcome` (`parameter`, `expression`,
  `value`, `mismatched`, `unused`) and `note`;

- with `reference`, `reference`: `checked`, `differences`, `pass`
  (volumes of solids and areas within 1e-9 relative, world centres of
  mass within 1e-6 mm, places with bodies of the history
  (`placed[].replayed`) within the replay's 1e-6; sketches' edge counts,
  lengths and centres within 1e-6 relative; parameters' values against
  FreeCAD's values of the cells, properties and constraints within 1e-9
  relative). A place of stored shapes also has `placed[].fixed`: their
  `volume`, `area` and `center` with the kernel's plain fixed-point
  integration, as FreeCAD measures; where FreeCAD's measures are those,
  a difference is listed as not compared (MitCad integrates faces bounded
  by B-splines of many spans more exactly, mitcad#139).

### Import and export > .ipt import

`{"cmd": "import_ipt", "path": "part.ipt", …}` (C++ `Document::command`,
or `Document::import_ipt(path, json)` for the report alone) imports an
`.ipt` part file (mitcad#60; `core/ffi/src/ipt_import.rs`, the reader is
[core/ipt](../../ipt/README.md)):

- **With its history** (the default when the file's definitions segment
  has features or parameters; stages 2 and 3): the part's parameters with
  their expressions, its sketches, work planes and features, decoded into
  the import's dump IR (`mitcad_ipt::design`) and replayed by the same
  importer as the `.f3d` import ([.f3d import with the
  timeline](#f3d-import-with-the-timeline)): each feature is checked
  against the state of the ASM history stored in the B-rep record that its
  operation made, and comes in as the bodies of that state where it
  cannot be replayed (`fallback`); the final bodies are compared with the
  stored ones. The report adds `history` (true), `parameters` (the
  definitions segment's parameter records: `records`, `model`, `user`,
  `outside` (not the part's: annotations, reference dimensions, features'
  own tables), `internal` (`RDxVar<n>`), `unread`), `expressions`
  (`translated`, `agree`: evaluated to the stored value, `differ`,
  `not_translated`, `computed` (parameters whose value the model computes,
  not their expression: the stored value comes in), each `name: why`),
  `features` (items with a history
  state), `features_with_states` (of them, those whose state the history
  has), `counts` (items per outcome), `design` (the importer's report:
  `items`, `parameters`, `history`, `bodies`, `warnings`, as for
  `import_f3d`), `design_text` (its text), `replayed` (false when the
  hang watchdog gave up on the replay outside its items, so that the stored
  bodies came in without the timeline; mitcad#507) and `seconds` {`read`,
  `import`}; `imported` lists the document's bodies after the replay
  (`feature` is the feature that made the body, `feature_name` its name
  for a person, mitcad#1741). Sheet-metal faces,
  flanges on one edge and cuts through the sheet replay as `sheet_rules`
  (named `Sheet rules <style>`, before the first face), `sheet_face`,
  `sheet_flange` and `sheet_cut` (mitcad#211; the `.f3d` import's base and
  edge flanges likewise, its open and flat hems as `sheet_flange`s of 180
  degrees, mitcad#1364, its rolled hems as flanges past 180 degrees with no
  wall and its teardrop, rope and double hems as flanges with that `hem`
  form, mitcad#1378; `core/import/docs/f3d-sheet-metal.md`, *Sheet metal*).
  Sketches and work planes come in shown or hidden as the file's browser
  shows them (mitcad#2649; the light bulb is a flag of each record,
  `mitcad_ipt::design::SHOWN`): a light bulb is kept where it differs
  from MitCad's default (a used sketch shown, an unused one hidden, a
  work plane hidden), and the design's report counts them in its
  `light_bulbs` (`light bulbs: …` in its text). `hidden_by_file` counts
  items with a known, off light bulb that came in hidden.
  `hidden_by_default` counts items hidden with no light bulb read from
  the file. An `.iam` import's components copy the part's light bulbs.

The command's result: `file`, `design` (the part number), `bodies` (the
number imported) and `report`: `format` (`ipt`), `part_number`,
`material`, `mitcad_material` (the material set, or null), `release` (the
release that saved the file, as it says), `units` (the document's new
length unit, or null) and `unit_code`; `records` (each B-rep record:
`source`, `asm_version`, `bodies`, `history_states` (the states of the
ASM history the record carries), `truncated`); `imported`
(each body: `source` `<segment>#<record>/<body>`, `solid`, `valid`
(OCCT's checker), `volume`, `raw_volume` (before the solids were
oriented), `area`, `faces`, `issues`, `messages` (the builder's, with what
the checker finds wrong), `feature` (its uid), `feature_name` (its name,
the one the import report dialog shows, mitcad#1741),
`bodies` with `uid`, `name`, `kind`); `skipped` (bodies not built:
`source`, `error`); `geometry` (the import of the stored bodies only:
`bodies`, or why there are none: `none` in the file, or listed bodies
`not found`, mitcad#1913);
`warnings`; `seconds` {`read`, `build`}; and with
`reference`, `reference`: `file`, `step_solids`, `solids` (pairs:
`step_body`, `step_volume`, `step_area`, `body`, `name`, `volume`,
`area`, `volume_difference`, `area_difference`), `unmatched_step`,
`unmatched_bodies`, `max_difference`, `max_relative`, `valid`, with
`deviation` `max_deviation`, and `pass` (every STEP solid and every
imported solid matched, all within `max_relative`, every imported solid
valid).

### Import and export > .iam import

`{"cmd": "import_iam", "path": "assembly.iam", …}` (also `import_ipt` with
an `.iam` file; C++ `Document::command`, or `Document::import_iam(path,
json)` for the report alone) imports an `.iam` assembly (mitcad#60, stage
4; `core/ffi/src/iam_import.rs`, the reader is
[core/ipt](../../ipt/README.md#assemblies)):

- Progress: every referenced file is resolved before the first part is
  imported, so that the parts are counted. With `MITCAD_IMPORT_TRACE` set
  each part file is traced on standard error, `import: [<s>] part <n> of
  <m>: <file>` when its import starts and `import: [<s>] part <n> of <m>:
  <file>: replayed in <s> s` (or `bodies`) when it is done; `<m>` counts
  the part files found. A part's replay traces its items as the `.ipt`
  import does, between those lines.

The command's result: `file`, `occurrences` (placed) and `report`:
`format` (`iam`), `release`, `units`, `unit_code`; `occurrences` (counts:
`placed`, `suppressed`, `hidden`, `of_missing_files`, `not_placed`,
`without_file`, `without_placement`, `copied`, `not_rigid`: a placement
that is not finite or flattens space, placed at the origin); `parts` (part files:
`files`, `imported`, `missing`, `failed`, `identity_confirmed`,
`identity_differs`, `replayed`, `as_bodies`, `copied_after_replay`
(members of `as_bodies` whose only placements are copies of replayed bodies);
`without_geometry`: parts whose files
hold no bodies, `without_geometry_reported`: of them those an assembly's
translation report says something of, `bodies_not_found`: parts whose
result lists bodies not found, mitcad#1913); `history` (the option);
`light_bulbs` (totals over the replayed part definitions, each counted
once regardless of the number of occurrences; `sketches_shown` /
`sketches_shown_in_file` and `construction_shown` /
`construction_shown_in_file`: of the items whose light bulb the file
tells, those shown after the import and those the file shows,
`differ_from_file`: those that differ; `copied` and `copies_differ`: the
parts' sketches and construction features copied into the assembly's
components, and of them those shown or hidden otherwise than in the part,
mitcad#2709);
`assemblies` (sub-assembly files); `resolution`
(files per way they were found); `files` (each: `saved`, `path`, `found`
(`as saved`, `relative to the assembly`, `by the saved path's tail`, `by
name`, `as chosen`, `in a searched folder`, `missing`), `found_by` (the
same as a key, mitcad#2658: `saved`, `relative`, `tail`, `folder_tree`,
`chosen`, `searched`, `missing`), `search_path` (the folder of
`search_paths` it was found in),
`kind`, `status`, `identity`, `occurrences`, `component`, `translation` (what
the translation report of an assembly converted from another format says
of a part without geometry, mitcad#1913), and for parts
`part`: the part import's `bodies`, `solids`, `valid`, `not_built`,
`history` (the part's design was read), `outcome` (`replayed`: its
design replayed and copied into the component; `bodies`: placed without
its design history), `copied_after_replay` (true when only mirrored or
scaled copies of replayed geometry were placed, omitted otherwise), `reason`
(why `bodies`: the placements mirror or scale the part,
`the stored bodies chosen` without `history`, `the part has no design history`,
`the replay failed: <error>`, `the replay hung: <notes>`; null when replayed),
`items` (the replay's timeline items), `verified` (of them, those checked against
the part's history), `parameters` (made), `counts` (items per outcome), `features`,
`hangs` (the watchdog's notes), `warnings` (how many), `units`,
`material`, `geometry` (as `import_ipt`'s), `light_bulbs` (as
`import_ipt`'s, for replayed part definitions), `seconds`);
`display`, `boxes`, `centers` (each `compared`, `agree`, `worst` in mm,
`failures`); `pass` (every display and range box check agrees);
`occurrence_list` (each placed or suppressed occurrence with its path
name, `file` index, `occurrence` uid, `grounded`, `hidden`, `copied`,
`checks`);
`warnings`; `seconds`.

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

### Import and export > .rvt import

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
`openings_missing_lines`, and `elements`: a line
per element (`id`, `link`, `global_id`, `kind`, `category`, `name`,
`level`, `outcome` (`features`, `mesh`, `reference body`, `box`,
`parts`, `not built`), `features`, `bodies`, `volume`, `checked_against`,
`reference_volume`, `volume_difference`, `box_difference`, `hidden`,
`notes`)), `warnings` and
`seconds`.

### Import and export > .solidcraft import

The result has `file`, `design`, `format` (`solidcraft`), `items`,
`bodies`, `counts` (features `parametric`, `partial`, `unmapped`,
`failed`, `skipped`) and `report`: per feature its id, name, kind,
outcome, the MitCad features it became and notes; the parameters (the
design's expression and MitCad's, a renamed one's MitCad name); the
sketches with their points, curves and constraint and dimension counts
(the file's and those that came in) and what was left out; the joints;
the motion links (`links`: per link its number, name, coupling, outcome,
feature and notes); the bodies measured (volume, area, world box per placed body; `valid` when `expected` asks for it); the kinds
without a MitCad counterpart with their counts; notes; and `check` with
`expected`.

### Import and export > .dwg import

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

### Import and export > Mesh files in a unit with a longest edge

The application's Save as Mesh (mitcad#734; a body's or a component's
context menu, [user guide](../../../docs/user-guide.md#save-as-mesh))
writes STL, OBJ and 3MF files with `export`; these are its options:

- **A file per body** is an `export` of each body alone (its `bodies` one
  uid, with the `occurrence` it was chosen in): each file one piece, so each
  body lies on its own print bed face.

### Import and export > Bodies coloured in STEP and IGES files as their appearances

- The `bodies` query lists the body's `appearance` (and its faces'
  `face_appearances`); the base feature keeps the colour, which exports
  write as before.

## Draft analysis

A draft analysis is kept in the document as an [analysis](#analyses)
with `"type": "draft"` (default name `Draft1`, `Draft2`, …):

| Field | Value |
|---|---|
| `bodies` | body uids, at least one |
| `pull` | the pull direction: a plane's normal (an origin or construction plane, a planar face, a fixed plane) or a line's direction (an origin or construction axis, a straight edge, a sketch line, a fixed axis) as a [reference](#references-to-geometry); `null` (the default): the design's +Z. A face or edge follows the model by its topological name (found again after a sketch change renames it, as features' references are), and the direction is taken where the reference is at the marker |
| `occurrence` | the pull reference's occurrence, a path from the root (`"O1/O3"`), as a section's `occurrence`: a component's face, edge or datum is moved through it into design coordinates; left out for the root, or inferred when the component is placed once. Assembly moves rewrite it as a section's |
| `flip` | the pull reversed (default false; written only when true) |
| `angle` | the least draft a face needs, degrees, from 0 to less than 90 (default 1) |

| Query | Fields | Result |
|---|---|---|
| `draft_analysis` | `bodies` (all at the marker when empty or left out), `pull`, `occurrence`, `flip`, `angle` (1) as above, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the areas only) | `pull` (unit, design coordinates), `angle`, `bodies`: [{`body`, `name`, `area`, `positive_area`, `under_area`, `negative_area` (mm²), `positive_share`, `under_share`, `negative_share` (0 to 1), `triangles`: {`positive`, `under`, `negative`: [[x, y, z, x, y, z, x, y, z], …]}}], and `area`, the three areas and the three shares of all of them |

## Print service check

| Query | Result |
|---|---|
| `print_service_check` | Optional `bodies` (uids) and `components` (uids or names, or `{"component", "occurrence"}`, as the `properties` query takes them: a component's bodies with its sub-components'); every body of the design when both are left out. Answers `printable` and `not_printable` (body uids), `bodies` (one per body: `body`, `name`, `component` and `component_name` (none for the root's), `printable`, and `places`, one per occurrence path that places it: `path` (`O1/O4`, none for the root's), `path_name`, `printable`, and for a place that is not printable `component`, `component_name` and `library` of the part that forbids it and its `message`), `parts` (each non-printable part's placement once: `component`, `component_name`, `occurrence` (its path by names), `library`, `designation`, `license`, `message`), `components` (those asked for) and `message` |

## Exploded views

A step, in commands, in the `explode_views` query and in the design file:

| Field | Meaning |
|---|---|
| `name` | its own name; left out, `Step <n>` |
| `occurrences` | the occurrences it moves, paths from the view's component (in commands by uids `O1/O4` or names `Arm:1/Pin:1`); what they place moves with them |
| `bodies` | bodies of the view's component itself it moves (in commands by uid or name) |
| `distance`, `direction` | how far it moves them, along what: a number (mm) or an expression (`40 mm`, `gap * 2`) read with the design's parameters |
| `angle`, `axis` | how far it turns them, about what: a number (degrees) or an expression (`90 deg`) |
| `trails` | trail lines (default on): from each moved part's reference point where the step found it to where it leaves it |
| `point` | the trails' reference point in the component's coordinates where the design has it assembled; left out, each part's bounding box centre |
| `seconds` | its time in the animation (default 1) |

| Query | Fields | Result |
|---|---|---|
| `explode_views` | | every view in the order added: `name`, `component`, `component_name`, `seconds` (the animation's length), `steps`: each with `index`, `name` (shown), `own_name`, `occurrences` (`path`, `name`), `bodies` (`body`, `name`), `distance`, `direction`, `angle`, `axis` (as kept, a geometry's `occurrence_name` too, and `resolved`: the unit direction it gives now in the component's coordinates, `flip` applied, left out when it cannot be found; mitcad#2328), `trails`, `point`, `seconds` |
| `explode_view` | `name`, `time` (seconds into its animation; every step done when left out), `placements` (also where the bodies are in the design) | `name`, `component`, `seconds`, `time`; `steps`: each with `fraction` (how far it has gone at the time), `distance` (mm), `direction`, `angle` (radians) and `angle_degrees`, `axis` (`point`, `direction`), `translation`, and `offsets` (each part it moves with the step's motion as a 4 x 4 `transform`); `parts`: each part the steps move with its whole offset (`translation`, `transform`), in the component's coordinates; `trails` (`step`, the part, `from`, `to`); `warnings`; with `placements`: `placements` (`path` from the root, `transform` in the design) of the occurrences that move, `body_placements` (`path`, `body`, `transform`) of the component's own bodies that move, and `design_trails` (`[from, to]` in the design), at each placement of the component |

## URDF

**Fields:** `path`, `package` (the ROS package's name: lower-case letters,
digits and single underscores, starting with a letter; by default the
file's name made one, `My Arm.urdf` → `my_arm`), `refinement` (as the other
mesh exports), `colors` (body uid or name: sRGB in [0, 1], over the
appearances), `effort` (default 100: N·m on turns, N on slides) and
`velocity` (default 1: rad/s, m/s), the limits URDF requires on `revolute`
and `prismatic` joints. The package is the whole design at the marker:
`bodies`, `coordinates`, `occurrence`, the print bed, slicer and animation
fields are refused.

**Result:** `path`, `format` (`urdf`), `folder`, `package`, `urdf` (the
file), `links`, `joints` (names, in the file's order), `meshes` (file
names), `bodies` (uids written), `skipped`, `left_out` (`joint`, `name`)
and `warnings` (in words).

## Continuity analysis

| Field | Value |
|---|---|
| `bodies` | at least one: `body` (uid), `occurrence` (the path from the root that places it, by ids or names; left out, its only placement, none in the root), `edges` (edge names) and `faces` (face names: every edge of each, once); neither: every edge of the body |
| `samples` | samples along each edge, 1 to 1000 (16): the points are one more |
| `gap` | mm, 0 or more (0.01) |
| `angle` | degrees, from 0 to less than 90 (0.1) |
| `curvature` | percent, 0 or more (2) |

## Minimum radius analysis

A minimum radius analysis is kept in the document as an
[analysis](#analyses) with `"type": "min_radius"` (default name
`MinRadius1`, `MinRadius2`, …):

| Field | Value |
|---|---|
| `bodies` | body uids whose every face is analysed (default none; always written) |
| `faces` | face references (`{"body", "face"}`) of any body, analysed besides `bodies`' faces; a face of a body in `bodies` adds nothing. Faces are named by their topological names, as a Point Cloud Deviation's |
| `limit` | mm, greater than 0: the faces whose smallest radius is under it are marked; left out: none is |

| Query | Fields | Result |
|---|---|---|
| `min_radius_analysis` | `bodies`, `faces` as above (every body at the marker when both are empty or left out), `limit` (mm; none when left out), `deviation` (mm, the marked faces' mesh; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers only) | `smallest` (mm, the smallest radius of all, null when no face bends), `at` (where it is, design coordinates), `body`, `body_name`, `face` (its face's name), `limit`, `under_count` and `under_area` (the faces under the limit, their exact area in mm²), `bodies`: [{`body`, `name`, `faces` (how many were analysed), `smallest`, `at`, `face`, `under_count`, `under_faces` (their names), `under_area`, `triangles`: the marked faces' triangles [[x, y, z, x, y, z, x, y, z], …]}] |

## Surface quality analyses

Zebra, Curvature Map, Isocurve Analysis and Environment Map (mitcad#2517):
how smoothly faces join and how their surfaces bend. They are analyses
only: no body, feature or export changes. Each is kept in the document as
an [analysis](#analyses) and works on `bodies` (all their faces) and on
`faces` of other bodies (face references, `{"body": "F2.b0", "face":
"F2:top"}`, which follow the model by their topological names); one of
the two is needed, and a body picked whole takes in its faces.

| Type (default names) | Field | Value |
|---|---|---|
| all | `bodies` | body uids analysed whole (default none; always written) |
| all | `faces` | face references of other bodies (default none; written when there are any) |
| `zebra` (`Zebra1`, …) | `direction` | where the stripes come from: a plane's normal or a line's direction as Draft Analysis' `pull`; `null` (the default): the design's +Z |
| | `occurrence` | the direction reference's occurrence, as Draft Analysis' |
| | `stripes` | stripes over the half turn from the direction to its reverse, 2 to 200 (default 12): their density |
| | `width` | the dark share of each stripe, more than 0 and less than 1 (default 0.5) |
| `curvature` (`Curvature1`, …) | `kind` | `gaussian` (the default; 1/mm²), `mean`, `maximum` or `minimum` (the larger or smaller principal curvature; 1/mm) |
| | `limit` | the colors' full strength at this value either way, more than 0; left out: the largest magnitude found |
| `isocurve` (`Isocurves1`, …) | `count` | u and v curves per face each, 1 to 100 (default 10): their density |
| | `curvature` | each curve colored by the normal curvature along it (default false; written only when true) |
| | `limit` | with `curvature`, as a Curvature Map's (1/mm) |
| `environment` (`Environment1`, …) | `image` | a picture file reflected in the faces; left out: the application's studio picture; an empty name is refused |

| Query | Fields | Result |
|---|---|---|
| `surface_analysis` | `analysis` (a definition as above with its `type`; a kept one as the `analyses` query lists it, its `name`, `visible`, `error` and `stripe_direction` left), `deviation` (mm; the 3MF export's 0.03 when left out), `geometry` (true; false: the numbers only) | `type`, and per type: **zebra** `direction` (unit), `stripes`, `width`, `bodies`: [{`body`, `name`, `faces` (count), `triangles`: {`dark`, `light`: [[x, y, z × 3], …]}, `dark_area`, `light_area` (mm²), `dark_triangles`, `light_triangles`}], and the four totals; **curvature** `kind`, `unit` (`1/mm^2` or `1/mm`), `limit` (given, else the largest magnitude), `automatic`, `bodies`: [{`body`, `name`, `faces`, `triangles`, `mesh`: {`positions` (x, y, z after each other), `indices` (three per triangle), `values` (per vertex, null for none)}, `min`, `min_at`, `max`, `max_at`}], `triangles`, `min`, `min_at`, `max`, `max_at`; **isocurve** `count`, `curvature`, `bodies`: [{`body`, `name`, `count` (curves), `points`, `curves`: [{`face` (its index among those analysed), `along` (`u` or `v`), `at` (0 to 1), `points`, `normals` (flat), `curvatures` (1/mm, null for none)}], `min`, `min_at`, `max`, `max_at`}], `curves`, `points`, the extremes, and with `curvature` `limit` and `automatic`; **environment** `image`, `bodies`: [{`body`, `name`, `faces`, `triangles`, `mesh`: {`positions`, `normals`, `indices`}}], `triangles` |

## Long analyses bounded

What made the long analyses of [Long live queries as model
jobs](#long-live-queries-as-model-jobs-mitcad2540) long, and what bounds
them now:

- **Whole-design interference.** An `interference` query without
  `bodies` over more than 1000 pairs (about 45 bodies; about 100 bodies,
  4950 pairs, took 159 s) answers with `warning`, which names the bodies
  and pairs checked and asks for `bodies` next time; the check itself is
  the same.

## Accessibility analysis

An accessibility analysis is kept in the document as an
[analysis](#analyses) with `"type": "accessibility"` (default name
`Accessibility1`, `Accessibility2`, …):

| Field | Value |
|---|---|
| `bodies` | body uids, at least one, each where Print Analysis places it |
| `method` | `direction` (the default) or `plane` |
| `direction` | towards the tool, as a [draft analysis](#draft-analysis)' `pull`; left out: +Z. Not with the plane method |
| `plane` | the plane method's plane (needed there; not with the direction method) |
| `occurrence` | the direction's or plane's occurrence, as a section's |
| `flip` | the direction reversed; not with the plane method |
| `tool_radius` | mm, 0 or more (default 0: a ray) |
| `obstacles` | picks `{"body"}` (its every placement), `{"body", "occurrence"}` or `{"occurrence"}` (every body it places; `""` all); empty: only the analysed bodies; left out: every shown body |

| Query | Fields | Result |
|---|---|---|
| `accessibility_analysis` | `bodies` (all at the marker when empty or left out), `method`, `direction`, `plane`, `occurrence`, `flip`, `tool_radius` (0), `obstacles` (every shown body when left out or null) as above, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers and faces only) | `direction` (unit, design coordinates) or `plane` {`origin`, `normal`}, `method`, `tool_radius`, `obstacles` (how many placed bodies are in the way), `bodies`: [{`body`, `name`, `area`, `accessible_area`, `partial_area`, `inaccessible_area` (mm²), `accessible_share`, `partial_share`, `inaccessible_share` (0 to 1), `reached_area`, `reached_share`, `faces`: [{`face` (its topological name; null for a mesh body), `index` (in the kernel's order), `class`, `area`, `reached_share`, `min`, `max` (the box around it, design coordinates)}], `triangles`: {`accessible`, `partial`, `inaccessible`: [[x, y, z, x, y, z, x, y, z], …] (each face's triangles in its face's class)}}], and `area`, the three classes' areas and shares, `reached_area` and `reached_share` of all of them |

## Interference checks kept in the document

An interference check is the `interference` query's check kept as an
[analysis](#analyses), so that the same check runs again while the design
changes: `"type": "interference"` (default names `Interference1`,
`Interference2`, …) with `bodies`, the bodies checked against each other
(uids, each once; a body picked at an occurrence as `{"body",
"occurrence"}` by ids, [mitcad#2685](#interference-where-the-design-places-the-bodies-mitcad2685)).
Without `bodies` (left out or empty) it checks every
body at the timeline marker when it runs, so bodies added after it was
kept are checked too. It changes no body and no feature.

The `interference` query with `name` runs a kept check on its bodies and
answers as for `bodies` given; with both `name` and `bodies` it is refused,
as is a name that is no interference check. Other fields of the
definition, and a body listed twice, are refused in commands and in
design files. `add_analysis` and `edit_analysis` refuse a body that is not
there at the marker. While a kept check's body is gone (deleted, or past
the marker) the `analyses` query gives its `error` in words without the
body's id ("one of its bodies is not in the design at the timeline
marker: edit the check to choose its bodies again", "2 of its bodies …"),
the query by its name is refused with the same words, and the check stays
until it is edited or the body comes back (an undo). A body's occurrence
that is gone (deleted, or placing another component since) is said the
same way, after the gone bodies: "the occurrence of one of its bodies is
not in the design at the timeline marker: edit the check to choose its
bodies again", "the occurrences of 2 of its bodies …". Moving an
occurrence into another component (`reparent_occurrence`) takes the paths
through it along.

## Thickness analysis

A thickness analysis is kept in the document as an [analysis](#analyses)
with `"type": "thickness"` (default name `Thickness1`, `Thickness2`, …):

| Field | Value |
|---|---|
| `bodies` | body uids whose every face is analysed; at least one |
| `minimum` | mm, greater than 0: walls thinner than it are marked; left out: the Plastic Rules' `min_thickness` (with `rules`), else 0.8 mm (Print Analysis' minimum wall) |
| `maximum` | mm, greater than the minimum: walls thicker than it are marked; left out: the Plastic Rules' `max_thickness` (with `rules`, when above the minimum), else none |
| `rules` | true (the default, left out of the file): limits left out are the design's [Plastic Rules](#plastic_rule)'; false: their defaults |
| `scale` | `found` (the default, left out): the colours from the thinnest wall found to the thickest; `limits`: from the minimum to the maximum (to the thickest found without a maximum) |

| Query | Fields | Result |
|---|---|---|
| `thickness_analysis` | `bodies` (every body at the marker when empty or left out), `minimum`, `maximum`, `rules`, `scale` as above, `deviation` (mm, the mesh; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers only) | `minimum`, `minimum_from`, `maximum` (null for none), `maximum_from`, `scale`, `low` and `high` (the colour scale's ends, mm), `thinnest` (mm) with `thinnest_at` (the sample point), `thinnest_to` (the other side), `thinnest_body` and `thinnest_body_name`, `thickest` likewise, `area` (mm²), `thin_area` and `thin_regions` (the walls under the minimum: their area and connected groups), `thick_area` and `thick_regions` (over the maximum; 0 without one), `bodies`: [{`body`, `name`, `area`, `thinnest`, `thinnest_at`, `thinnest_to`, `thickest`, `thickest_at`, `thickest_to`, `thin_area`, `thin_regions`, `thin_pieces`, `thick_area`, `thick_regions`, `thick_pieces`, `pieces` (their count), `mesh`: {`positions`: 9 numbers per piece, `values`: each piece's wall in mm, null where its ray met no other side}, `thin`: the walls under the minimum [[x, y, z, x, y, z, x, y, z], …]}] |

## Interference where the design places the bodies

What the check takes:

- no `bodies`: every placement of every body at the marker (the bodies the
  check took before, each where it is placed; a machined occurrence's
  pieces in place of the bodies they stand for);

A placement given twice (also once by its uid and once at an occurrence)
is checked once; a kept check refuses such a list ("lists a body more than
once"). `bodies` in the answer counts the placements checked. Each pair
keeps `a`, `b` (body uids), `names` and `volume`; where a component places
either body it adds `occurrences` (the two paths from the root by ids,
`""` for a root body) and `occurrence_names` (the same by names), which
tell two placements of one body apart. A design with only root bodies
answers as before. The minimum volume and a model job's Cancel work as
before; where one rigid motion places every body checked (a design whose
bodies are all in one placed component, or all in the root) the bodies are
checked where they are made, without moved copies.

## Circuit boards from .kicad_pcb files

| Command | Fields | Result |
|---|---|---|
| `insert_board` | `path` (a `.kicad_pcb` file), `holes` (`all` default: every pad's and via's hole; `mounting`: the holes without copper and those of mounting hole footprints; `none`), `copper` (default false: the outer copper as thin bodies), `silkscreen` (default false: the silkscreen as thin bodies), `stand_ins` (default true: a stand-in for each footprint without a model that can be read), `bom_excluded` (default false: the footprints left out of the bill of materials with their models; both: [Stand-ins and parts left out of the BOM](#circuit-boards-stand-ins-and-parts-left-out-of-the-bom-mitcad3193)), `transform`, `name` (the file's name by default), `base` (the folder of a relative path, the design file's), `model_folders` (only 3D models inside these folders are read: an agent's connection, left out otherwise) | `component`, `occurrence`, `name`, `bodies` (the board's own), `components` (`name`, `component`, `occurrence` of each footprint's), `boxes` (how many footprints a box stands for), `holes` (drilled), `options` (`holes`, `copper`, `silkscreen`, `stand_ins`, `bom_excluded`), `messages` (a line for each footprint without a model that could be read, and what else did not come in as the file has it) |
| `set_board_options` | `component` (a linked board: uid or name), and what changes: `holes`, `copper`, `silkscreen`, `stand_ins`, `bom_excluded`; `base` (as `update_link`'s) | `component`, `changed` (false: read with these options already, no undo step), `options`, `messages` |

## A body's print orientation

| Command | Fields | Result |
|---|---|---|
| `set_print_orientation` | `uid` (body), `face` (a planar face of the body at the marker by its topological name) or `down` ([x, y, z], any length; not both); neither takes the orientation away | `print_orientation` as the `bodies` query gives it (null when taken away); undo step `Set Print Orientation of Body1` / `Clear Print Orientation of Body1` unless nothing changes; it recomputes nothing but print-shaped and print-bridged holes, as `set_print_bed_face` |

- **The `bodies` query** gives `print_orientation`: `{"face", "faces"}`
  for a face (as `print_bed_face`, which stays), or `{"down": [x, y, z]}`
  for a direction, with `"error"` when it cannot be used (the face's
  reasons; `a surface body is not printed` for a direction too); left out
  without one.

## Library designs of several parts

A library component's design can be made of several parts that share
their options: a box and its lid, the two halves of an enclosure, the
jaws of a clamp. The manifest's component entry names them in `parts`
(`docs/libraries.md`, *Parts*): each part an `id`, a `name` and the
design's `bodies` that make it, by the names the design gives them, and
optionally `mounts`, the mount frames that are its own.

- **One component per part.** A linked `insert_component` of such a
  design makes a component of each part, or of the one `library.part`
  names (its id). Each component is made by a derived part of the one
  library source the design keeps, with the part's bodies only
  (`derived_part`'s `bodies`), the same row and the same options (the
  insert's `parameters`, none when left out). Each is named after the
  whole and the part (`Carry case Lid`); its designation likewise. A part
  the design does not have is refused with the parts it has; so is a
  `part` of a design without parts.

Code: `core/model/src/document/design_parts.rs`, the insert in
`component_options.rs` (`insert_library_read`, `insert_with_options`), the
derived part's `bodies` in `features/derived_part.rs`; the manifest's
`parts` in `core/vcs/src/library/parts.rs`. Tests:
`core/model-tests/links/src/design_parts_tests.rs` (mock kernel: a case of
two parts inserted as two components with their own frames, an option
changed on the lid reaching the shell and undone in one step, a second
case keeping its own options, the parts list's two rows, one part alone,
the refusals), `core/vcs/src/tests/library_parts.rs` (`library_add` with
`parts`, the round trip, `library check`'s errors and warnings,
`library_show`'s `parts`, a fetched case inserted through the resolver),
the ctest `cli.library-parts` (`library add --part`, `library check`, the
case fetched, inserted and listed).

## A Contour's leads and extension checked against the part

A milling Contour that cuts an open outline outside (beside it, away
from the part: the operation's Side, or an outline flipped to it) with a
lead (`lead`) or a `tangential_extension` checks them against the part
itself, not only against the operation's outlines
([A Contour beside an open outline](#a-contour-beside-an-open-outline-mitcad3016)):

- **The part:** the setup's bodies (its `bodies`, else every body but the
  stock's) cut level with the work plane just above the top of the cut
  and just above each of its depths (0.01 mm above, the geometric
  tolerance, so that a floor at a depth is not taken for a wall), their
  section curves chained into outlines in the work plane.

## New bodies take their source's material and appearance

Until it gets one of its own, such a body takes the material and the
appearance of the body it was made from, each on its own and live: a
copy of a copy follows the chain back, a later change of the source
changes the copies, and nothing is written into the copies' attributes,
so undo, saving and reopening keep only what the user set. The lookups
that follow it: `body_material` (its `source` is `body`, with
`made_from`: the body whose material it is), `body_look`,
`appearance_set_by_hand`, `Document::body_appearance` (the shaded and
rendered views, the picture, the 3MF/glTF/USDZ/URDF colours, the print
settings) and the masses, Center of Mass and lists that read
`body_material`. The `bodies` query gives such a body's `material` and
`appearance` as it takes them, with `made_from` (the body it was made
from) while it takes either from there.

## Copies of patterned features take their source's material

The `bodies` query gives each body also:

- `material_from`: the body whose material `material` is, when the body
  has none of its own and takes its source's.

- `default_material` and `default_material_from`: the material the body
  takes once its own is cleared (`set_body_material` with no material)
  and the body it comes from, when a body it was made from names one
  (`Document::made_from_material_holder`); left out otherwise (it then
  takes its component's default).

- `appearance_from` and `default_appearance_from`: the same of its
  appearance (`Document::made_from_appearance_holder`; left out: its
  material's look).

Tests: `core.model.appearance` (`made_from_3158_tests.rs`: a Rectangular
Pattern of a New Body extrude, Adjust and Identical, its copies' material,
appearance and density, a copy's own material through an edit of the
pattern and the source's later change, a Mirror of the extrude) and
`app.unit` (`material_default_entry.cpp`: the Default entry's material and
line from rows of the `bodies` query).

## Surrounding bodies

| Query | Fields | Result |
|---|---|---|
| `surrounding_bodies` | `body` (uid), `occurrence` (the path from the root by ids, `"O1/O4"`, that places it; none or `""` for a body of the root, and none for a component placed once), `within` (mm, default 1, 0 or more) | `within`; `anchor` {`body`, `occurrence`, `name`}; `bodies`: every other placed body whose shortest distance to it is at most `within`, the nearest first (then by body and occurrence), each `body`, `occurrence` (ids, `""` in the root), `name`, `visible` (as the `instances` query says: its own light bulb, its component's Bodies folder and every occurrence on its path), `distance` (mm, 0 for touching or overlapping bodies); `measured` (the pairs the kernel measured) |

## A preview's answer from mitcad-cli run

`mitcad-cli run <script> --preview <command.json> <answer.json>` evaluates
the `add_feature` or `edit_feature` command in `<command.json>` after the
script as a command panel previews it ([preview](#preview)), nothing
committed, and writes the preview's answer to `<answer.json>`: its
`status`, `bodies`, a pattern's `elements` and `element_points` and the
rest. The preview is cleared before `--save` and the report, which stay
as they are. A test reads there what a panel shows from the preview, such
as where a pattern's dots are ([Where a pattern's elements
are](#where-a-patterns-elements-are-mitcad3050)), with the real kernel.

## Check geometry

| Field | Value |
|---|---|
| `bodies` | at least one: a uid or name, or `{"body", "occurrence"}` for one placement (the path from the root, by ids or names) |
| `gap` | mm, 0 or more (1): free edges this far apart are a candidate gap; 0 looks for touching ones |
| `small` | mm, 0 or more (0.01): edges shorter and faces narrower are small; 0 looks for none |
| `intersections` | whether faces are checked for crossing each other (true), the slowest part |

Result: the limits; `bodies` (each `body`, `name`, `occurrence` when
placed by one, `kind` `solid` or `surface`, `valid` (the kernel's
checker), `intersections_failed` (only when the crossing check could not
finish), `faces`, `edges`, `vertices`, `counts` (every finding found per
kind, also those not listed) and `listed`); `findings` (by body, then by
kind in the table's order; at most 200 of a kind per body): `body`,
`name`, `occurrence`, `kind`, `severity`, `part`, the `faces`, `edges`
and `vertices` it is about by name (free edges have none), `opening` (an
opening's name as Patch's `opening` takes it, `{"faces": [...], "index":
k}`, the index left out when 0), the measures above, `detail`, `unnamed`
(what it is about without a name), `at` (a point of it), `min` and `max`
(its box) and `places` (as a notice's, in the body's coordinates: its
faces, edges and vertices by name, an opening's loop as an edge named by
the opening, a free edge as an edge named `{"at": [x, y, z], "opening":
{...}}` as the application names a single free edge, a gap's `segment`
between its closest points, a `point` where something has no name);
`counts` (the findings listed per severity), `unlisted` and
`gaps_between`. Points and
boxes are in design coordinates. A body that is not there, a mesh body
("bodies[0] is a mesh body: it has no exact faces to check"), an empty
`bodies`, limits out of range and unknown fields are refused. The
application runs it as a model job with its Cancel; so do live MCP
clients (`core/mcp/src/query_jobs.rs`).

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

The answer is the `export` answer: `bodies` lists the bodies written. A
3MF file leaves out shown sheet and empty bodies in `skipped`, as it does
for every body (a listed sheet body is refused instead). No body shown is
refused (`there are no visible bodies to export`) and nothing is written.
`visible` with `bodies` is refused (`give the bodies or visible, not
both`), and with `plates` or `plate` too (the print plates write the
bodies they hold: `leave out visible`).

## The replay's result: matching, replaced, differing or not replayed

The final comparison of a history replay (`.f3d`, `.ipt` with its history,
an `.iam`'s parts) runs after its last fallback, which brings the file's
stored bodies in where the replayed ones differ; the bodies compared then
match because they are the file's own. Each replayed design's report
(`import_f3d`'s `report.designs[]`, `import_ipt`'s `report.design`) now
says what its replay came to:

- `replaced` (when the result is `replaced`): `bodies` (the places, from 1 in the
  order of `bodies`, of the stored bodies the last step brought in),
  `taken_out`, `sheets`, `fallbacks` (timeline indices),
  `first_deviation` (the timeline index of the first item whose result
  deviates from the file's) and `cut_short_at`;

- each row of `bodies` the last step brought in has `stored: true`, and
  its `row_status` is `warning` ("came in as the file's stored body: the
  replayed body differed");

## Reference Geometry collections

A `reference_faces` ([Reference Faces and Reference
Edges](#reference-faces-and-reference-edges-mitcad3200); the UI's
**Reference Geometry**) collects whole bodies, faces and edges of bodies
of any component as one body that follows them. Each source, one body
seen through its occurrence link, holds one of:

- **Export:** the body is written with its name (`rename_body`) to STEP,
  IGES and BRep, its curves included, alone (`bodies`) and with the whole
  design. In STEP it is a product of its own named after it (a body with
  curves never shares the design's one part with other bodies, and alone
  in a component it is a part of its own placed in the component's,
  `geometry/io/src/xcaf.cpp`, `TreeWriter::is_part`), holding
  its solids (`MANIFOLD_SOLID_BREP`), its faces (`SHELL_BASED_SURFACE_MODEL`)
  and its curves (`GEOMETRIC_CURVE_SET`); a collection of faces only is
  written as surface bodies are (mitcad#2958). A body of curves only
  listed for a mesh format (STL, OBJ, 3MF, USDZ) is refused: `BC_1 holds
  only curves, which STL files cannot hold: export it to STEP, IGES or
  BRep`; with the whole design it is left out of such a file.

## A Combine Cut of Target Bodies picked one by one

A `combine` cut's explicit `cut_scope` (see "A Combine Cut across the
components of an assembly", mitcad#3176) may name the bodies it cuts:
`bodies`, beside `included`, each `{"component", "occurrence", "body"}`
where it was picked. Of the included occurrences only these bodies are
cut, so one cutter (one or more tools, united; a closed Form, a loft, a
sweep, an imported solid) cuts several bodies at once: folded sheets at
any angle and ordinary solids, in one component or in several
occurrences (`features/extrude_scope.rs`, `TargetScope::Explicit`):

```json
{"type": "combine", "tools": ["F9.b0"], "operation": "cut",
 "sheet_walls": "square",
 "cut_scope": {"context": {"component": "C0", "occurrence": ""},
   "targets": {"type": "explicit",
     "included": [{"component": "C1", "occurrence": "O1"},
                  {"component": "C3", "occurrence": "O3"},
                  {"component": "C0", "occurrence": ""}],
     "bodies": [{"component": "C1", "occurrence": "O1", "body": "F3.b0"},
                {"component": "C3", "occurrence": "O3", "body": "F8.b0"},
                {"component": "C0", "occurrence": "", "body": "F5.b0"}]}}}
```

- **Where each body is cut** is as for the scope's components: a body of
  a component placed once in its definition, one of a linked component or
  of a component placed more than once at the picked occurrence only
  (machined, mitcad#2131; its other occurrences and its design stay as
  they are), a body of the Combine's own component in its definition at
  the context occurrence (its bodies are named there). A body the tools
  reach that is not named, the tool bodies and every other occurrence keep
  their geometry. On a machined occurrence a named definition body stands
  for the pieces an earlier assembly cut shows in its place.

- **Walls.** `sheet_walls` as for any Combine cut: with `square` each
  sheet's walls are square to its own faces and it keeps its Flat Pattern;
  a body that is no sheet metal gets the ordinary Boolean cut in either
  mode.

- **A body the tools miss** is left as it is and said, as a one-body
  Combine's unchanged target is (a remark, not a failure): "The tools
  remove no material from one of the target bodies, so it is unchanged."
  (some of them / all of them, in the same words).

- **A failing target fails the whole cut** before anything changes: the
  preview's `cut_targets` row of its occurrence is not eligible and gives
  the reason, and no other target is cut. A named body that is gone fails
  it, in words: "A target body is no longer there: an earlier change
  removed it or moved it to another component. Pick the target bodies
  again."; a mesh body with its refusal. The cut's error names the
  failing target's occurrence first, as its row does (mitcad#3486, as a
  target whose Boolean fails): "Root / Bracket:1: A target body is no
  longer there: …", so that a panel without the rows (Combine's Target
  Bodies) still says which target it is.

- **Refused, in words:** a body named twice ("a target body is listed more
  than once"), one whose occurrence is not in `included` ("a target body
  lies in a component the cut does not include"), one also in
  `excluded_bodies` ("a target body is also left out of the cut"), and a
  tool among them ("a body cannot be both a target body and a tool body").

- **Kept** through saving and opening, copies (the bodies mapped as the
  excluded ones are), Save Component as Design (with their occurrences)
  and moves of occurrences and features (`places_mut`). An Extrude, a
  Revolve or a Hole may take `bodies` too; their panels do not write it.

## Coordinate System to Coordinate System; moved feature curves

**Moved feature curves.** A `move` takes `curves` beside `bodies`: the
uids of earlier features of its component that make a 3D curve (a Helix
Curve, an Intersection Curve, an Isoparametric Curve, a Blend Curve, a
Reference Edges, a cosmetic weld; `FeatureDef::makes_curve`). `bodies`
may then be empty (or left out); without curves at least one body is
still needed. The curves are moved by the same transform (any motion,
not only `frame_to_frame`) and are the move's own curve, as a curve
feature's (`FeatureOutput::curve`): later features take it as
`{"feature": "<move>"}` (a Pipe's path, a projection), its pieces named
`<move>:curve1`, … in the listed curves' order, and the move makes a
curve (`makes_curve`, a light bulb, the `feature_curves` query). Without
`copy`, the `feature_curves` query no longer lists a curve the move moved
(while the move is before the marker and evaluates), so the view draws
it only where the move put it; with `copy` both are listed. A feature
that names the original curve still takes it where it was. Refused: a
feature that makes no curve (`one of the curves to move is a feature that
makes no curve: …`), a curve listed twice; a curve of another component
fails the feature, as a path of one does.

## Material targets

| Query | Fields | Answer |
|---|---|---|
| `material_targets` | `component` (a uid) or `bodies` (uids) | `{component, default, source_edits, bodies, shared, mixed, bindings, overrides, source_link}` |

- `component`: the bodies the component owns directly at the marker, in
  the order of their uids: hidden bodies too, each once however many
  times the component is placed, never the bodies of its child
  components, and not a linked design's envelope body. A component with
  no bodies of its own has none. `bodies`: those bodies, each once (after
  the component's when both are given).

- `default`: the component's own default material (`set_component_material`),
  null without one or for `bodies`.

- Each of `bodies`: `uid`, `name`, `component`, `visible`, `material`
  (what it is made of as the `body_material` query finds it, null when
  nothing names one: never the built-in default), `material_name`,
  `source` (`body`, `component` or `default`, as `body_material`'s),
  `own` (its own assignment, null without), `expression` (its material
  binding, null without). A body a linked design makes (a component
  linked from a file, or a component of such a design linked with its
  components; not a library part) has `linked` (that linked component),
  `given` and `given_name` (the material the design gives it when the
  link was last read, null for none) and `override` (a material set on it
  here, or a binding, that differs from what the design gives: kept by
  Update Link, mitcad#1921).

## Export Drawing Pack

**`pack_items`** (`{"name": "<the design file's name>"}`), on a computed
design: what it offers a pack. The answer has `name`, `stem`,
`part_number` (the root's `Part number` property, or null), `units` (the
design's length unit, the DXF files') and `rows`: the design's first,
then each component that places bodies or has drawings, then each body.
A row has `row` (`design`, `component`, `body`), `name`, `stem`,
`part_number`, `component` (a component row's uid; a body's component),
`body` (a body row's uid) and its items:

| Field | Items |
|---|---|
| `step`, `3mf` | an item (`{"kind": "step", "bodies": [...], "stem"}`), or null: the design's has no `bodies` (all of them, as File › Export…'s All bodies), a component's the bodies it places (its own and those of the components placed in it), a body's itself |
| `drawings` | the drawings of the design (all) or of the component (its own), each `{"kind": "drawing", "drawing", "name", "stem"}`; cut sheets are not offered; a body row has none |
| `flat_patterns` | the sheet-metal bodies of the row with a Flat Pattern that is valid (or none yet, which its export makes with a new item's settings), each `{"kind": "flat_dxf", "body", "name", "stem"}` |
| `face_stem` | a body row's: the stem of its faces' DXF files (`<stem> face`) |
| `faces` | a body row's planar faces (mitcad#3531), each face the kernel names and gives a plane of (as `export_face_dxf` takes it), the largest first (equal areas by name): `{"kind": "face_dxf", "body", "face", "name" (the body's), "index" (from 1 in that order), "area" (mm²), "stem"}`, the stem `<face_stem> <index>` (`face_stem` alone for a body's only planar face). So a design read without a window offers its faces as the one open in a window does |
| `notes` | why a kind is not offered, in words: `step` (`the design has no bodies`, `the component places no bodies`), `drawings` (`the design has no drawings`, `the component has no drawings`, `drawings belong to the design or a component`), `flat_patterns` (`the design has no sheet-metal body`, `the component places no sheet-metal body`, `the body is not sheet metal`, `the Flat Pattern of Bracket is not valid`), a body's `faces` (`the body has no planar face`) |

**`export_pack_items`**: writes items of one design. The request:
`items` (each with `kind`, `path`, the fields of its kind and `replace`),
`title` (the design's file name: a drawing's title where it has none, as
its single export gives it), `colors` (the 3MF parts' colours by body uid,
the view's, as File › Export… gives them; filtered to the item's
bodies), `schema` (STEP, `ap214` default), `unit` (STEP, `mm` default),
`refinement` (3MF, `medium` default), `units` (DXF; the design's when left
out), `folds` (a Flat Pattern laid flat by triangulation: its fold lines
too; default false). Each item runs the command its single export runs:

| `kind` | Command |
|---|---|
| `step` | `export` with `format: step`, `schema`, `unit` and the item's `bodies` |
| `3mf` | `export` with `format: 3mf`, `refinement`, `colors` and `bodies` |
| `drawing` | `export_drawing` of the kept `drawing` as `pdf` with `title` |
| `face_dxf` | `export_face_dxf` of `body`, `face` and `occurrence`, in `units` |
| `flat_dxf` | `export_flat_pattern_dxf` of `body` with `folds`, in `units` |

## The features that insert, move or join picks

- **`features`**: every feature that matches one of the picks, each once,
  in Timeline order (suppressed and rolled-back features too). A feature
  matches a pick when it is:
  - an **insertion** of the picked occurrence: the feature that made its
    component (a new-component operation, Component from Bodies), the base
    feature of a linked component, or the pattern whose copy the
    occurrence is;
  - a **Move/Copy** of the picked body (`move` with the body in `bodies`;
    shared by every occurrence of the body's component), or a Move/Copy
    (`move_occurrence`) or **Capture Position** of the picked occurrence;
  - a **joint** or **as-built joint** with either side on the picked
    occurrence or on an occurrence inside it, a joint with a side on the
    picked body's own geometry (a side without an occurrence), or a
    **rigid group** with the picked occurrence among its members.

## Out-of-date views

- `add_drawing_view` with the whole design (`subject` left out or
  `design`) records the component's scope; with a list of bodies,
  `chosen`. `add_drawing` with a `layout` of the bodies shown records the
  whole design's; with `bodies` or `per_body`, `chosen`. A design file
  written before mitcad#1293 has its views pinned when it opens, now with
  the whole component's scope.

## Copies' looks and body names of a linked design

Each linked body is named after its body in the design (`BaseBody::name`,
written into `body_names` when the link is made): the `bodies` query and
the Browser show `Shutter Outline`, not a generated `Body<n>`. A
generated name of the design is not given. Names stay unique within a
component as `rename_body` asks: a name another body of the component
has gets the next numbered one (`Louver (2)`); two components, two links
of one design among them, may have bodies of one name. When the link is
read again, a body whose name is still the one the design gave it (or a
numbered one of it), a generated one or none takes the design's name
now; a name given with `rename_body` in this design stays. A file link
whose bodies show a generated name, or none, where the design names them
(a link saved before this) is read again once by `update_link` and
`update_links` although its file is unchanged, with the line `<component>
takes the body names of <file>`; it then takes its copies' looks too.
Library parts (named after their designation) and linked boards (named
after their layers) keep their naming.

## Wood grain in the view and edge banding

**A panel's grain in the view.** The `bodies` query gives a body of a
BUILD panel whose grain is set (`build_edit`'s `grain`) `grain`: the way
the grain runs as a unit vector in the body's coordinates, its design's
x `[1, 0, 0]` for `width`, y `[0, 1, 0]` for `height`
(`Document::body_grain`, `core/model/src/build/part_info.rs`). Other
bodies, and a panel whose grain runs along its longer side, have none.
Textures laid along the grain (`projection` `grain`, [Built-in wood and
panel textures](#built-in-wood-and-panel-textures)) follow it by a
seventh rule (`appearance::grain_axes_along`,
`core/model-base/src/appearance/grain.rs`): on a face of such a body, u
and v come from the six rules, then where the body's direction seen in
the plane of u and v keeps at least 0.5 of its length (`GRAIN_ALONG`:
within 60° of the plane), u is that direction seen in the plane and v =
(u × v) × u, so the face is not mirrored. The faces across it (a panel's
end grain) keep u and v. A panel's big faces and the edges along the
grain then show it the way it is set, whatever their longest side. The
application follows the rule exactly (`app/render/GrainProjection.hpp`)
in the shaded view, the rendered view, Render Image, `mitcad-cli render`
and the web page's glTF; the USDZ export reads `body_grain` itself.

## Nest Parts

`nest_parts` works the layout out and keeps it as it is, one undo step
(`Nest Parts`):

- Each sheet has a milling setup named by the nest and the sheet's id
  (`Nest 1 S03`, `nest` `{nest, sheet}` in `cam_setups`): nested again, a
  sheet's setup that is there keeps its operations, a new one copies
  `template`'s machine, post settings and operations (none: a new
  setup's defaults), and the setups of sheets no longer there are
  deleted. A nest setup's bodies are the copies on its sheet where the
  layout places them and its stock is the sheet's box, as thick as the
  job (its own `bodies` and `stock` are not used). An operation's face,
  edges, sketch or point is picked on a part's source in the design; on
  the sheet it machines every copy of that source there, and adds
  nothing on a sheet without one, so that one operation suits every
  sheet. Generate, Simulate and Post Process work on the setup as on any
  other; its work zero is the stock's top corner at the lowest X and Y
  unless it is changed.

## Shop drawings of the wooden parts

| Command | Fields | Result |
| --- | --- | --- |
| `add_shop_drawings` | `bodies` (body uids; left out: every BUILD panel's bodies, every body a `wood_joint` joins and every body whose material is a wood or a wood-based panel, in that order, each once), `name` (the drawing's; `add_drawing`'s next free `Drawing<n>`) | `drawing`, `name`, `sheets` `[{sheet, body, name, views, notes}]`; undo step `Shop Drawings <name>` |

## Thicken hides its surfaces

A command that makes a `thicken` start to thicken a surface body (`add_feature` of a
Thicken, or an `edit_feature` that gives one a body of `bodies` it did not
thicken before) hides that body in the same undo step (GitHub
mitcad/Mitcad#1299), so that the view shows the solid made of it, as a
sketch hides when a feature first uses it: the body's `visible` becomes
false (the `bodies` query lists it with `"visible": false`). The body
stays in the design with its faces and their names; Undo shows it again,
and `set_body_visible` shows it. Which Thicken thickens which body is
compared before and after the command, so an edit that keeps them (another
thickness, the operation), a recompute and a reopen leave a body shown by
hand shown; another Thicken of the body hides it again. A body that is
hidden already, or whose visibility follows a condition (`visible_when`,
mitcad#800), keeps it. Only `bodies` are hidden: the `participants`, and
the bodies a join, cut or intersection without participants works on,
keep their visibility; deleting or suppressing the Thicken later leaves
the body's visibility as it is. The `.solidcraft` import shows a
thickened surface again unless the file names it among its hidden bodies.

## Several features in one preview

A `preview` of `add_feature` takes `more` (GitHub mitcad/Mitcad#1338: the
application's Fillet and Chamfer on the edges of several bodies, a
feature for each body): further definitions added after `def` in the same
copy of the document, each as its own `add_feature` would add it (into
`component` when given, the active component otherwise), and computed
together, so that the report's `bodies` mark every body the batch changes
and `preview_body_shape` gives each of them. Nothing is committed; OK adds
them as `add_feature` commands of their own, merged into one undo step
(`merge_undo`).

## Names by formulas

- The `components` query's rows and the `bodies` query's rows have
  `name_formula`, `{"formula", "problem"}`, while the name has one:
  `problem` says why the name is not the formula's value now (null when
  it is), which Rename shows.

- Saved as `name_formulas` (`components` and `bodies`, formulas by uid;
  `core/model/src/file/mod.rs`); a design that has none saves none. The
  names are saved as they are, so a design opens with them. A script
  export names by the formulas after the parameters.

## Symmetry Check

A symmetry check is kept in the document as an [analysis](#analyses) with
`"type": "symmetry"` (default name `Symmetry1`, `Symmetry2`, …):

| Field | Value |
|---|---|
| `bodies` | solid body uids, at least one, each once; kept as given, so bodies made or shown later are not added |
| `mode` | how the infinite plane of symmetry is given (default `reference`): `reference`, one origin plane, construction plane or planar face (its own plane) or fixed plane; `faces`, two planar faces parallel within the model's angular precision (whatever the tolerance), their unit normals turned the same way and added, the plane through the middle of the faces' area centroids (exactly parallel faces: their mid-plane; coplanar faces: their common plane); `points`, two points (vertices, construction points, sketch points, fixed points), the plane through their middle square to the line joining them |
| `references` | the mode's [references](#references-to-geometry): one, or two (both kept); they may lie outside the checked bodies and follow the model by their topological names |
| `occurrences` | each reference's occurrence, a path from the root (`"O1/O3"`) or `null`, as a section's `occurrence`; left out when none has one. Assembly moves rewrite them as a section's |
| `tolerance` | mm, at least 0.0001 and finite (default 0.01) |

| Query | Fields | Result |
|---|---|---|
| `symmetry_check` | `bodies` (every solid body at the marker when empty or left out), `mode`, `references`, `occurrences`, `tolerance` as above, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the faces and areas only) | `plane` {`origin`, `normal`}, `tolerance`, `bodies`: [{`body`, `name`, `faces`: [{`face` (its name, or null), `class`, `area`}], `area`, `symmetric_area`, `asymmetric_area`, `unique_area` (mm²), `symmetric_share`, `asymmetric_share`, `unique_share` (0 to 1), `symmetric` (every face `symmetric`), `triangles`: {`symmetric`, `asymmetric`, `unique`: [[x, y, z, x, y, z, x, y, z], …]}}], and `area`, the three areas and shares of all the bodies together (weighted by their areas) and `symmetric` (every body's) |

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Linked:** each body of the base feature takes its source's material
  and appearance as its own (`material`, `appearance` in the `bodies`
  query), and its entry of the base feature's `bodies` records them.
  When the link is read again (`update_links`, `update_link`,
  `update_library_parts` with another version or row), a body whose
  material is still the one its source gave takes the source's new one;
  a material set on the inserted body by hand (`set_body_material`) or
  by a material binding (`set_body_material` with `expression`) stays.
  Appearances follow the same rule. A link shown by its envelope keeps
  its bodies' materials as they are.

## Moving features into components

A design often starts in the root: sketches, extrudes and fillets made
there, and components only later. The root then holds modelled bodies
and components (a hybrid assembly), and Create Components from Bodies
moves a body into a component without the features that made it.
`move_to_component` (mitcad#171, `document/move_features.rs`) moves the
features themselves into new components placed where they were, as if
they had been made there:

- **Everything** (no `bodies`, `features` or `groups`): every modelled
  feature of `component` (default the root) goes into one new component,
  placed in it at the identity and grounded; the component keeps only
  components and the features that place or relate them (Move and
  Position of occurrences, joints, rigid groups, assembly constraints).
  A feature that makes a component (a new-component operation, Component
  from Bodies) goes too when it uses what goes; the component it made
  stays placed where it is.

- **Bodies, features, groups:** `bodies` and `features` go into one new
  component with the features that made those bodies; `groups` (lists of
  bodies) into a component each, named after the body when it is one
  (otherwise `Component<n>`; `name` or `names` choose). Which features go
  follows the last recompute (the bodies each feature set, removed or
  read) and the references (for features after the marker, suppressed or
  failed): a feature goes with the features it refers to, those that
  refer to it and those that work on the same bodies.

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

## Motion studies and contact sets

- A stopped motion's answer has `contact`: `set`, `bodies` (each `body`,
  `name`, `occurrence` (path name), `path`), `fraction` (how far it went,
  0 to 1; not for drags) and `message` (`stopped at contact: Body2
  (Pin:1) and Body3 (Wall:1) in Contact1`). `drive_joint` also gives the
  message in `warnings` (a panel shows it) and keeps the value where it
  stopped as the joint's position (a number, not the expression given).

| Query | Fields | Result |
|---|---|---|
| `motion_studies` | | each study's `name`, `steps`, `keys` (`joint`, `joint_name`, `motion`, `points`) |
| `study_values` | `study`, `step` | `values` per joint uid and motion at the step |
| `contact_sets` | | each set's `name`, `occurrences` (`path`, `name`), `suppressed` |
| `contact_check` | | `overlaps`: the pairs of the active sets that pass through each other at the marker (`set`, `volume`, `bodies`) |

### Convert Mesh > Faceted solid

With `"mode": "faceted"` the feature takes any closed mesh (a printed
part's STL file, not only a straight-extruded profile) and makes a **new
solid body** of planar faces (`features/mesh_convert/faceted.rs`):

- **The mesh body** stays as it was. `add_feature` (also at a timeline
  position) hides it in the same undo step (`document/mesh_convert.rs`),
  and refuses a faceted conversion that fails with `ConvertMesh1: <the
  reason>`, so that nothing changes and the mesh body stays shown.
  Editing, suppressing or deleting the feature later leaves the mesh
  body's visibility as it is. A Show When condition on the mesh body
  (`visible_when`, mitcad#809) stays (mitcad#1157), but while a faceted
  conversion of the body is in the timeline (suppressed or not) it does
  not show the body, and the body's `warnings` (query `bodies`) say
  `show when: not followed while ConvertMesh1 replaces this mesh body`;
  once the feature is deleted, or edited to the analytic mode, the body
  follows the condition again.

## Body transfers

A `body_transfer` feature (mitcad#465, `features/body_transfer.rs`) moves
bodies of another component into its own component, an existing one, at
its point of the timeline. [Moving features into
components](#moving-features-into-components) moves the features that made
the bodies, as if they had been made in the destination; Create Components
from Bodies makes a new component of each body. A body transfer moves only
the bodies, from where it is on the timeline:

- The feature belongs to the destination. `bodies` are all of one other
  component at that point (the source), each named by its id.

| Command | Fields | Result |
|---|---|---|
| `transfer_bodies` | `bodies`, `source_occurrence` (optional: where they are seen, the first path to their component by default), `destination`: `{"component": "C2" or a name, "occurrence": "O2/O4"}` (the occurrence path optional, as `source_occurrence`), `name` (optional) | `uid`, `name`, `component`, `component_name`, `bodies` |

| Query | Fields | Result |
|---|---|---|
| `transfer_bodies` | `bodies`, `source_occurrence` | `component`, `name` (the bodies' component), `source_occurrence`, `bodies` (`uid`, `name`), `destinations`: every placed component by occurrence path, the root first, as `move_to_component`'s rows (`component`, `name`, `occurrence`, `path`, `parent_occurrence`, `eligible`, `reason`) |

## Drawings

| Field | Default | What |
|---|---|---|
| `path` | | the file; its extension (`.pdf`, `.svg`, `.dxf`, `.dwg`) gives the format |
| `format` | by the extension | `pdf`, `svg`, `dxf` or `dwg` |
| `bodies` | the shown bodies | uids or names; each where the design shows it (every placement of a component's body) |
| `sheet` | `A4` | `A4` … `A0` (ISO 216), `ANSI_A` … `ANSI_E` |
| `orientation` | `landscape` | or `portrait` |
| `scale` | `fit` | `fit`: the largest ISO 5455 scale (50:1 … 1:1000) at which the views fit; or `"1:2"`, `"2:1"`, a number (paper per model length) |
| `projection` | `third_angle` | or `first_angle` (ISO 5456-2) |
| `views` | `["front","top","right"]` | any of `front` (from -Y), `top` (from +Z), `right` (from +X), `iso` (from the front, right and above); Z is up |
| `section` | none | a section view: `{"analysis": "<Section Analysis>"}` (where it cuts) or `{"origin": [x,y,z], "normal": [x,y,z]}`; what lies on the normal's side goes, the view looks against the normal |
| `hidden_lines` | false | hidden edges dashed (not in the isometric and section views) |
| `tangent_edges` | false | edges between faces that meet smoothly, thin |
| `dimensions` | true | the width and height of each orthographic view, and one callout per hole size (`4x Ø6.6 THRU`, `CBORE Ø11 DEPTH 6.8`, a tapped hole by its thread; a thread along part of the wall with its own depth and the drill's size and depth on the line below, `M6x1 10` then `Ø4.92 15`, mitcad#3310) |
| `sketch_dimensions` | false | the distances, lengths, radii and diameters of the sketches whose plane faces a view square on, in that view |
| `hole_table` | true | the holes each view shows end on, tagged per view (`A1`, `A2`, … `B1`), with X and Y from the view's lower left corner, size, depth and thread |
| `units` | the design's length unit | the unit of the values (`mm`, `in`, …), and of a DXF file's coordinates: the sheet in that unit of paper (mitcad#1408, [DXF units](commands.md#the-length-unit-of-dxf-exports-mitcad1408)); with `drawing` only the DXF file's unit (each sheet's own, else the design's, when left out) |
| `title` | `Untitled` | the design's name in the title block |
| `date` | today (UTC) | the date in the title block |
| `per_body` | false | a sheet per body: pages of one PDF, or SVG, DXF and DWG files `<name>-2.svg`, … |
| `exact` | true | exact edges; false: from a triangulation (quicker on large bodies; also the fallback when the exact projection fails, and for mesh bodies). Views of bodies with free-form faces (not planes, cylinders, cones, spheres or tori), or with many edges on B-splines against many faces (mitcad#1033), or with many pairs of edges on B-splines whose lines lie on each other in the view (mitcad#2871: a railing seen along its posts, the handrail's notch edges on the posts' circles), come from a triangulation either way, their edges as lines and arcs where they follow them, polylines elsewhere (mitcad#962: exact edges took half a minute a view on modelled threads): within 0.02 mm of the edges on the sheet at the view's scale (0.1 mm in the model at 1:5), and never farther than 1.5 times a 2000th of the bodies' size (mitcad#1671). Only those bodies, and the bodies whose outline in the view overlaps theirs, take the triangulation: the others keep the exact edges when they are not slow on their own |
| `drawing` | none | a drawing kept in the design (`D1` or its name, *Drawings in the design*), written as it is: its sheets, views and title blocks; the fields above are then its own and refused, except `title` (where its sheets have none) and `units` (a DXF file's unit) |
| `sheet` | all | with `drawing`: one sheet's index (0 the first) |

The answer: `path`, `format`, `files`, `sheets`, `pages` (of a PDF; 1
otherwise), `sheet`, `orientation`, `scale` (`"1:1"`, of the first sheet)
and `scales`, `views` (per sheet), `bodies` and `body_names` (each body
drawn once), `placements` (mitcad#2147: the placements drawn over the
sheets written, each body once per occurrence path that places it: a
component placed 100 times adds its bodies once to `bodies` and 100 times
to `placements`; a laid-out drawing draws each body at every placement
the 3D view shows, a hidden occurrence's left out), `dimensions`,
`holes`, `hole_table_rows`, `units` (of the values), `file_units` (DXF:
the first file's length unit), `polygonal` (a view came from a
triangulation) and `warnings` (a view that shows nothing, views that do not
fit at the given scale, rows the table had no room for, holes that could not
be found). Refused: an unknown format, unit, view or sheet, no views, a
listed body that is not at the marker, an unknown Section Analysis, no
bodies to draw. File IO (`classes.rs`); MCP's `model_export` writes one
with `format: "pdf"` or `"svg"` (or `"dxf"` with `drawing`), the options in
`drawing` (`docs/mcp.md`); `mitcad-cli export-drawing` runs it. Tests:
`geometry.drawing` (the views, section and holes of a counterbored block),
`core/model-tests/drawing/src/drawing_tests.rs` and `core/model-tests/drawing/src/dwg_tests.rs`, `core/model-drawing/src/convention_tests.rs` (the line set, details smaller than the pen, threads), `core.dwg` (the DWG writer), `cli.export_drawing`, `app.ui-windows-drawing`.

## Print analysis

A print analysis is kept in the document as an [analysis](commands.md#analyses) with
`"type": "print"` (default name `Print1`, `Print2`, …):

| Field | Value |
|---|---|
| `bodies` | body uids, at least one: solids and mesh bodies |
| `bed_face` | a planar face of one of the bodies ([face reference](commands.md#references-to-geometry)) lying on the bed: its outward normal is the print direction (down). It follows the model by its topological name, as a section's plane does. `null` (the default): the design's −Z is down (or the direction of the one analysed body whose [print orientation](commands.md#a-bodys-print-orientation) is a direction, mitcad#2910) and each body lies on its lowest point |
| `overhang` | `enabled`, `angle` (degrees from the vertical, 0 to 90; 45 by default) |
| `thin_wall` | `enabled`, `minimum` (mm, greater than zero; 0.8 by default, two line widths) |
| `min_gap` | `enabled`, `gap` (mm, greater than zero; `null`, the default: the design's `print_in_place_gap`, else 0.3 mm): [Narrow gaps between bodies printed in place](#narrow-gaps-between-bodies-printed-in-place) (mitcad#1519) |
| `estimate` | `enabled`, `material` (a material id or name, [Visibility and display](commands.md#visibility-and-display) lists them; `null`: each body's own material, PLA for a body without one), `line_width` (mm, 0.4), `walls` (a whole number, 2), `layer_height` (mm, 0.2), `top_bottom_layers` (a whole number, 4), `infill` (a fraction from 0 to 1, 0.15), `filament_diameter` (mm, 1.75), `price_per_kg` (a number in any currency, `null` for no cost) |

Three queries do the work; the application asks them with a definition's
settings. All take `bodies` (body uids; all bodies at the marker when
empty or left out). A body is analysed where it is shown in the design:
moved by its first shown occurrence (else its first one; a mirroring
placement keeps its triangles facing out), so triangles and points are in
design coordinates.

| Query | Fields | Result |
|---|---|---|
| `print_overhangs` | `bodies`, `down` ([x, y, z], any length) or `bed_face` (a face reference; not both; neither: the one body's print orientation when it is a direction, mitcad#2910, else [0, 0, −1]), `angle` (45), `deviation` (mm; the 3MF export's 0.03 when left out) | `down` (unit), `angle`, `bodies`: [{`body`, `name`, `area` (mm²), `overhang_area` (mm²), `share` (0 to 1), `triangles`: [[x, y, z, x, y, z, x, y, z], …]}], `overhang_area`, `area` and `share` of all of them |
| `print_thickness` | `bodies`, `minimum` (0.8), `deviation`, `triangles` (true; false: the summary only, mitcad#689), `max_triangles` (at most this many pieces per body) | `minimum`, `bodies`: [{`body`, `name`, `thinnest` (mm, or `null` when no ray met the other side: an open mesh), `at` (the point of the thinnest wall on the surface, or `null`), `to` (the point on its other side), `regions` (connected groups of the thin pieces), `thin_triangles` (how many pieces), `triangles` (where the walls are under the minimum, as above: a thin triangle of the mesh whole, or the thin pieces of one thin only in part; left out with `"triangles": false`), `truncated` (true when `max_triangles` left some out)}], `thinnest`, `at`, `regions`, `thin_triangles` (and `truncated`) of all of them. Over MCP `triangles` is false unless the query gives it |
| `print_estimate` | `bodies`, the `estimate` fields (`enabled` taken and ignored) | `volume`, `area` (mm³, mm²), `shell_volume`, `infill_volume`, `filament_volume` (mm³), `mass` (g), `length` (m of filament), `cost` (or `null` without a price), `material` (its name; the names of several, comma-separated), `material_id` (`null` for several), `density` (g/cm³; of several, the filament's mean), and `bodies`: the same per body with `body` and `name` |

## Materials

- **Appearance:** setting a body's material sets its appearance to the
  material's (`appearance: "replace"`), keeps the body's (`"keep"`), or,
  left out, replaces it unless the body's appearance was set by hand: it
  has one, and it is not the appearance of the material it is made of.
  The `bodies` query marks such a body `appearance_set_by_hand`; the
  application asks before replacing one (`material_conflicts`). A
  component's default material does not change its bodies' appearances.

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

**A part per settings group** (mitcad#1061). A body's settings are
those of each placement written (of the `occurrences` picked, when some
are). A body whose placements all print alike (the same material,
values and slicers' own keys, wherever each comes from) is one part,
named after the body. One whose placements print otherwise (a material
or a value of an occurrence or of a component up their path) is one
part per group of placements that print alike, in the order of each
group's first placement: each part has its group's placements, its
filament slot (by its material, as any part's) and its own values, and
is named after the body and the group's occurrences, the first three
named (`Body2 (Box:2)`, `Body2 (Box:1, Box:3)`, `Body2 (Box:1, Box:3,
Box:4 and 2 more)`). The parts share the body's mesh; `bodies` and
`meshes` still list the body once, `filaments` and `printed` each part.
On the print bed, the pieces and the build's objects take each
placement in its part, as they are put on the bed.

## Measurement objects

When the values are worked out (mitcad#716):

- **Measured again only when changed.** The model keeps what each pair of
  picks gave, keyed by the picks as named, each picked body's shape
  version (the recompute's, which changes whenever the shape does: the
  `bodies` query's `version`), its component and placement, and each
  picked datum as placed. A command that changes none of these — a
  rename, a colour, a light bulb, a change to other bodies, an annotation
  hidden or shown — answers from what was kept; an undo back to a shape
  measured before as well. Failures are measured again each time. The
  last 256 kept are held, in memory only, or twice as many as there are
  annotations when that is more, so that every annotation's picks and
  plane's pick stay kept (mitcad#758).

## Purge volumes

| Query | Fields | Result |
|---|---|---|
| `purge_volumes` | `bodies` (uids of the bodies printed, in order; the design's when left out) | `multiplier`; `slots`: `{material, name, color, purge_into, purge_out, bodies}` (the values used: the material's own or its colour's); `volumes[from][to]`: `{computed, volume, edited}` (`volume` the one used, `edited` set by hand) |
| `purge_defaults` | `color` (`#RRGGBB`; mid grey when left out) | `{purge_into, purge_out}`: what a material of that colour without its own values takes (the material editor's empty fields) |

## Drawings in the design

Every view also takes `scale` (`"1:2"`, `"2:1"`, a number; a projected
and a section view take their parent's when left out), `style`
(`{"hidden_lines", "tangent_edges", "shaded", "polygonal"}`; a view other
than a base view takes its parent's when left out; an isometric view and
a section show no hidden edges; `shaded` fills the faces under the
lines from the kernel's triangles, each body in its display colour
(a face with an appearance of its own in that one's, a body without an
appearance in the neutral body colour) lit smoothly across curved faces
([Shaded views in colour](commands.md#shaded-drawing-views-in-the-bodies-colours-mitcad2660)); `polygonal` projects a
triangulation, as every view of bodies with free-form faces or many
B-spline edges is projected anyway, `export_drawing`'s `exact` above,
mitcad#962, mitcad#1033) and `label` (written under the
view; a section's `SECTION A-A` and a detail's `DETAIL B (2:1)` when left
out). A base view's `subject`: `{"type": "design"}` (default: every body
of the drawing's component and its occurrences that the 3D view shows
now, recorded as the view's `bodies`, below),
`{"type": "occurrence", "occurrence": "O2/O5"}` (every body of that
occurrence, a path from the drawing's component, and of its
occurrences), `{"type": "bodies", "bodies": [{"body": "F2.b0",
"occurrence": "O2"}]}` (each where the occurrence places it, or wherever
the design places it when `occurrence` is left out), `{"type":
"flat_pattern", "body": "F3.b0", "occurrence": "O2", "bend_notes":
false}` (a sheet-metal body's Flat Pattern, its developed blank with its
bend lines: *Flat Pattern views*, mitcad#2280). Views of other
types show their parent's subject.

## Print bed faces

- The `bodies` query gives a body's `print_bed_face`: `{"face"` (as
  assigned), `"faces"` (a name of each face it finds at the marker),
  `"error"}` (only when it cannot lie on the bed: `the print bed face is
  gone`, `the print bed face is not planar` when its surface is no plane,
  `a surface body is not printed` for a body that is no solid or mesh
  body (one that became a surface body, or a file that stored one; it can
  still be cleared, mitcad#737), else why its plane is not found, such as
  a renamed face that two faces fit alike); left out without one. A face
  that is gone stays kept, for when it comes back (undo).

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

## Cut sheets

| Command | Fields | Result |
|---|---|---|
| `add_cut_sheet` | `component` (uid or name; the root when left out), `name` (the next free `CutSheet<n>`), `width`, `height` (the material, mm; 600 × 300), `bodies` (parts to start with, below), `count` (1) | `drawing`, `name`, `component`, `parts` (their ids), `warnings`; undo step `Add CutSheet1` |
| `edit_cut_sheet` | `drawing`, `name`, `width`, `height` | undo step `Rename CutSheet1` or `Edit CutSheet1` |
| `add_cut_sheet_parts` | `drawing`, `bodies`, `face` (a planar face of the one body given; its largest when left out), `count` (1 to 1000), `at` (where the first one's middle goes; each in a free place of the sheet when left out, in rows from the top left 5 mm apart, beside the sheet when none is left) | `parts`, `warnings`; undo step `Add part 3 to CutSheet1` or `Add 4 parts to CutSheet1` |
| `edit_cut_sheet_part` | `drawing`, `part`, `place` or `move` (`[dx, dy]`), `rotation` (degrees) or `turn` (degrees more: 90 a quarter turn left, -90 right), `face` (null: the largest) | undo step `Move part 3 of CutSheet1`, `Turn part 3 of CutSheet1` or `Edit part 3 of CutSheet1` |
| `delete_cut_sheet_parts` | `drawing`, `parts` (ids) | `deleted`; undo step `Delete part 3 of CutSheet1` or `Delete 2 parts of CutSheet1` |
| `export_cut_sheet` | `drawing`, `path`, `format` (`dxf` or `svg`; from the extension when left out), `labels` (false), `units` (a DXF file's length unit; the design's when left out, [DXF units](commands.md#the-length-unit-of-dxf-exports-mitcad1408)) | `path`, `format`, `parts` (written), `outer`, `inner` (loops written), `labels`, `width`, `height`, `units` (a DXF file's unit; null for SVG), `warnings` |

A body in `bodies` is its uid or name (`"F2.b0"`, `"Rib 3"`), or
`{"body", "occurrence"}` with the occurrence that places it (a path from
the cut sheet's component, `"O2/O5"`); left out, wherever it is shown.
Refused: a body without a planar face (`Body1 has no planar face to lie
on`), a face that is not a planar face of its body, a body that shows
nothing along the face's normal, a face with several bodies, a count of
0 or over 1000, a material of no size or over 100 m, and a cut sheet's
views, sheets, notes, templates or revisions (`CutSheet1 is a cut sheet:
it holds parts only, on one sheet`).

## Center of Mass

| Query | Fields | Result |
|---|---|---|
| `center_of_mass` | | `center_of_mass` (mm, design coordinates; null without bodies of a material), `mass` (kg), `volume` (mm³), `bodies` (counted, one per placement), `without_material` (how many placements of bodies without a material were left out, mitcad#1817), `marker`: `{"visible": bool}`, or null without a marker |

## Print plates

Queries:

- `{"query": "print_plates"}` → `{"plates": [{"id", "name", "index",
  "items": [{"body" | "occurrence", "name", "count", "missing": true when
  gone}], "values": [{"key", "name", "value", "text"}], "pieces",
  "bodies": [{"body", "name", "occurrence", "occurrence_name"}]}],
  "unplaced": [{"body", "name", "occurrence", "occurrence_name"}]}`:
  `pieces` the objects the plate prints (the first plate's with the
  placements on no plate), `bodies` each placement it prints once, as
  the export makes them (a body item's first shown placement, an
  occurrence item's bodies by their paths, `occurrence` empty for a body
  not placed; mitcad#1807: `print_settings` of each gives the settings
  the export gives it), `unplaced` the placements on no plate.

Export (`export` of a 3MF; on the print bed, `on_bed` implied; no
`bodies`, `occurrence`, `occurrences`, `whole` or `bed_face` with it):

- `"plates": "one_file"`: every plate in the one file, for the slicers that
  keep several plates. The Bambu family (and no `dialect`) lays plates out
  on a grid of `ceil(sqrt(n))` columns (one more when the square root rounds
  down), each a plate's width and depth plus a fifth apart, rows towards
  −Y; each plate is a `<plate>` block of `model_settings.config` with
  `plater_id` (from 1), `plater_name`, `locked`, a `model_instance` per
  object on it (`object_id`, `instance_id` 0, `identify_id`) and the plate
  settings the family keeps per plate when the project does not set them
  for every part (`spiral_mode` `true`/`false`, `print_sequence` by its
  name), never as an object's override. PrusaSlicer 2.9 and later reads
  its beds from where the objects lie: the beds on its grid growing in
  rings from the first ((0, 0), (1, 0), (0, 1), (1, 1), (2, 0), …), a bed's
  size plus a gap of 3/10 of its diagonal (at most 100 mm) apart; it keeps
  `spiral_vase` and `complete_objects` for the whole project, so a part's
  own value of one is left out with a warning. Cura has one build plate:
  refused.

- `"plates": "file_per_plate"`: a file per plate beside the path,
  `<name> - <plate name>.3mf` (characters a file name cannot have become
  `_`; a name that gives the file of a plate before it, compared ignoring
  case, takes ` (2)`, ` (3)`, …: `A/B` and `A:B` write `<name> - A_B.3mf`
  and `<name> - A_B (2).3mf`, mitcad#1316), each plate a project of its
  own; an empty plate writes no file.
  For Cura and PrusaSlicer before 2.9.

- `"plate": "Vase"`: that plate alone, in the path.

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

## Envelope

An `envelope` feature (mitcad#1271; `features/envelope.rs`,
`features/envelope/wrap.rs`) makes a new body, a light outer skin of
bodies, with `add_feature` and `edit_feature`, preview, Undo and
persistence:

- **Source.** `occurrence` (an occurrence path from the feature's
  component, `"O1/O4"`; left out: the feature's own component) names the
  component whose bodies it wraps, with the bodies of the occurrences
  placed in it (and in those), each where its occurrences put it, at the
  feature's point of the timeline; a linked component's too. `bodies`
  (of that component) wraps only those. Hidden bodies and occurrences
  count: the source is what the timeline holds.

- **The new body** is named after the feature (`Envelope1`) unless that
  name is taken, takes the appearance of the first source body that has
  one when the feature is added (the listed bodies in order, else the
  component's own bodies before its occurrences'), and is marked
  `"envelope": true` in the `bodies` query. The feature's information
  (`infos`) tells the detail size, the faces and the grid
  (`detail size 20 mm: 10 faces wrapped on 27 × 27 × 27 cells of 10 mm`).

## Find Repeated Parts

A file whose parts are copies with their placements baked in (a STEP
file without an assembly, a flat export) comes in as one base feature of
many bodies, each its own B-rep. Find Repeated Parts
(`document/repeated_parts.rs`) finds the bodies of a base feature that
are copies of one another moved by a rigid motion and makes each kind
one component placed once per copy:

- **What stays:** bodies that copy none stay in the base feature, with
  their ids, names and face names: a body after one that was taken out
  keeps its number (`F1.b6`) and its first face (`F1:import(32)`) as
  `number` and `first_face` in its entry of the base feature's `bodies`
  (left out where they are its place and the faces counted before it).
  Mesh bodies, bodies of another component and bodies with face-level
  looks (face appearances, a print bed face) are not compared, nor are
  bodies that a print plate item (`{"body": …}`) or a comment names
  (mitcad#1312): they keep their items and comments where they are.

## Design review

| Query | Fields | Result |
|---|---|---|
| `design_review` | `scope` (`all` by default, a component uid or name, or an array of feature uids), `checks` (rule ids; all when omitted, none for an empty array), `print` (`auto` by default, `true`, `false`) | `findings`: `rule`, `level` (`error`, `warning`, `info`, the Notice levels), `target` (feature uid, body uid, plate id or user parameter name), `message`, `advice`, `guide` (`topic`, `anchor`); `errors` (print checks that could not run: `rule`, `target`, `message`); `print` (`enabled`, `bodies`, `contexts`, `default_nozzle_diameter`, `default_layer_height`) |

## Narrow gaps between bodies printed in place

| Query | Fields | Result |
|---|---|---|
| `print_min_gap` | `bodies` (body uids; empty or left out: the printed bodies at the marker, solids and mesh bodies), or `plate` (a [print plate](#print-plates) by id or name: the printed bodies that print on it; not both), `gap` (mm, greater than zero; left out: the design's user parameter `print_in_place_gap` when it is a length greater than zero, else 0.3 mm) | `gap`, `gap_from` (`query`, `parameter` or `default`), `bodies` (how many were checked), `pairs`: [{`a`, `b` (body uids), `names`, `distance` (mm), `on_a`, `on_b` (the closest points, design coordinates), `touches` (the bodies touch elsewhere: the gap is beside their contact)}], the closest first, `closest` (the smallest distance, `null` without pairs), `touching` (pairs that touch or overlap; their contact is `interference`'s), `unmeasured` (pairs that touch whose faces the kernel could not measure: a narrow gap beside their contact is not ruled out) |

- **Errors:** a body that is not there at the marker, or a distance the
  kernel cannot measure, answers `{"error": "..."}`; an unknown plate,
  `bodies` with `plate`, a gap that is not greater than zero and unknown
  fields are refused.

### Filament changes at print heights > Filament changes at planes and faces

| Query | Fields | Result |
|---|---|---|
| `filament_change_preview` | `bodies` (uids; every shown printed body when left out) | What Send to Slicer draws over the view while its Filament changes section is open: `bands` (`[{color: "#RRGGBB", triangles: [x, y, z, …]}]`, nine numbers per triangle, design mm: each shown placement cut at its plate's layer boundaries in the colours it prints with, as `print_colors`), `rings` (six numbers per segment: where each change's boundary crosses the placement), `notes` (events left out) |

## The last feature of each body

Code: `Document::body_last_features` (`core/model/src/document.rs`),
the `bodies` query (`core/model-api/src/lib.rs`). Test:
`core/model-tests/api/src/body_last_features_tests.rs`.

## CAM: setups, operations and machines

- **Occurrences:** CAM reads a reference in its component's coordinates
  and places it where the occurrence it was picked in places that
  component: an input's `occurrence`, a body's `{"body", "occurrence"}`
  in `bodies` (a body alone is its id, `"F2.b0"`), the stock body's and
  the work zero point's `occurrence`, and the axes' `z_occurrence`,
  `x_occurrence` and `y_occurrence` in `wcs`. An occurrence is a path
  from the design's root (`"O1/O4"`, as joints and sections keep
  theirs); left out for the
  root's own geometry and for a component placed once (its only
  placement). A component placed more than once needs it: the same face
  picked in each placement gives an outline at each. Refused: a path that
  is gone, or one whose component does not own the reference.

- **Stock** (`stock`): `{"kind": "around_bodies", "side", "top",
  "bottom"}` (the setup's bodies' bounding box in the work axes grown by
  margins; the default with no margins) or `{"kind": "body", "body",
  "occurrence"}`. `bodies` empty: every body as placed in the design (a
  component placed twice: both placements) but the stock body.

## A parameter's range tried on a copy

| Query | Fields | Result |
|---|---|---|
| `parameter_range` | `parameter` (name); optional `values` (1 to 50 numbers in mm, radians or plain numbers, as `set_parameter`'s `value`) or `steps` (2 to 50 values evenly from its min to its max, both included; 2 when neither is given), `time_limit_s` (1 to 600 seconds for all values together, default 30) | `parameter`; `current` (`value`, `text`, `body_count`, `bodies`, `failed_features`, `feature_warnings`); `values`, one per value: `value`, `text`, then `changed`, `body_count`, `body_count_change`, `bodies` (`uid`, `name`, `volume`, `bbox` {`min`, `max`}, and `volume_change` and `bbox_change` {`min`, `max`} against the same body now, or `new`; `changed`), `removed_bodies` (`uid`, `name`), `failed_features` (`feature`, `name`, `error`, `new` when it does not fail now), `new_warnings` (`feature`, `name`, `warning` as the feature gives it, `message` as a person reads it), `applied`, `applied_text` and `limited` when the limits held the parameter at another value; or `error` when `set_parameter` refused the value; or `timed_out`; `timing_ms` each; `timed_out`, `timing_ms` and `time_limit_s` of the whole query; changes nothing |

- `changed` is true when the body count differs, a body is new or gone,
  a volume differs by more than a millionth of it, a box corner moves
  more than 0.000 001 mm, a feature fails or stops failing, or a feature
  warns of something it does not warn of now (a region found as two
  regions after a sketch change, `region r{…} found as r{…} + r{…} after
  a change in Sketch1`). Bodies are those at the timeline marker, in
  their component's coordinates, as the `bodies` query gives them;
  without measurements from the geometry kernel a body has no `volume`.

## The eyes of a component's folders

| Command | Fields | Result |
|---|---|---|
| `set_folder_visible` | `component` (an id such as `C1` or a component's name; left out: the root, `C0`), `folder` (`bodies`, `sketches`, `construction`, `origins` (the component's origin and joint origins, mitcad#3997), or the root's `annotations`, mitcad#2041), `visible` | undo step `Hide Sketches` / `Show Bodies` / `Hide Construction` / `Hide Annotations` / `Show Origins` unless nothing changes; nothing recomputed; a component that is not there is refused, and `annotations` of another component than the root (`only the root has an Annotations folder`) |

- A hidden folder leaves everything in it out of the view: `bodies` the
  component's bodies (the `instances` query and what reads it, as an
  occurrence's light bulb does; the command previews too), `sketches`
  its sketches (planar and 3D), `construction` its construction planes,
  axes, points and Intersection Curves. The component's folder is one for
  all its occurrences. No item's own light bulb (`set_feature_visible`,
  `set_body_visible`) and no body's Show When condition changes, and
  they can still be changed while the folder is hidden: showing the
  folder again shows what they show.

## Folders of the Bodies folder

- The `bodies` query lists `"folder"` for a body in one (left out
  otherwise).

## Convert to Features

| Command | Fields | Result |
|---|---|---|
| `convert_derived_part` | `feature` (the `derived_part`) or `component` (the part's component: its derived part); `check` (default false: with true nothing changes, the answer says what it would make, or the refusal why not) | `check`, `component`, `features` (`uid`, `name` of each new feature, in timeline order), `history` (false: the source's bodies have no history, the part became a plain body), `bodies` (each body of the part and the body that took its place), `rewritten` (the features whose references were rewritten, by name) |

## Assembly paths

| Query | Fields | Result |
|---|---|---|
| `assembly_path` | `body` (the body that moves, as `measure` takes a body: a uid or name, or `{"body", "occurrence"}` for an occurrence's body as that occurrence places it, by ids or names), `against` (the bodies it moves past, the same way; at least one), and either `slide` {`direction` (a vector in the design's coordinates, or an axis reference whose direction is taken: `"z"`, a construction axis, a straight edge, a cylindrical face), `distance` (mm; negative: against the direction)} or `turn` {`axis` (an axis reference, or `{"origin", "direction"}` in the design's coordinates), `angle` (radians, right-hand rule about the axis; negative: the other way)}; optional `steps` (1 to 1000 equal steps the path is measured at, default 20), `tolerance` (mm of motion of the body's farthest point, 0.000 001 to 1, default 0.001), `min_volume` (mm³, the smallest overlap that counts, as `interference`'s; default 1e-6), `max_probes` (1 to 1 000 000 positions measured at most; default no limit) and `time_limit` (s the search may measure, more than 0 to 86 400; default 300) | `body` and `against` ({`body`, `name`, `occurrence`}), `motion` (`slide` or `turn`), `unit` (`mm` or `rad`: the unit of every position), `length`, `steps`, `tolerance`, `resolution` (the tolerance in the path's unit), `hit` (null: the body goes all the way; else {`step` (the first step at or past the contact deeper than the tolerance; 0 when the body overlaps another before it moves), `at` (the furthest position found clear: how far the body goes, within `resolution` of the contact; `at_deg` too for a turn), `contact` (the first position found overlapping), `at_start`, `bodies` ({`body`, `name`, `occurrence`, `volume_at_step`: mm³ of overlap at that step} the bodies it runs into), `faces` ({`moving_face`, `face` (topological names), `body`, `occurrence`, `distance`, `on_moving`, `on_other`} the pairs of faces that meet, measured at `at`), `point` (where they meet, design coordinates), `faces_error` when the kernel could not measure the faces}), `min_clearance` ({`clearance` (mm), `at`, `closest` (the body nearest there)}: the smallest clearance before the hit, 0 with a hit; null when the body overlaps at the start), `path` ({`at`, `clearance`} at each step from the start up to the hit), `touches_at_end` (the body meets another within the tolerance of the path's end: its seat, no hit), `certified`, `probes` (positions measured), `stopped` (null: the search ran to its end; else {`limit` (`probes` or `time`), `checked_to` (the path is checked from the start up to this position), `message` (for an agent)}: a partial answer) |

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

- the replay's `bodies` also get `name` (the body's name, without its uid),
  and the replayed bodies the file does not have are listed as
  `extra_body_rows` (`name`, `row_status`, `row_status_message`);

## Bill of Materials kinds and the Sheet Metal list

**Flat Pattern parts on cut sheets.** `add_cut_sheet` and
`add_cut_sheet_parts` take `"flat": true`: each body's part is then its
Flat Pattern instead of a face's silhouette, a new kind of part (`flat` in
the file's part and in the queries): its developed blank from the body's
own Flat Pattern settings and side, its outline (each region's exterior
and holes, pieces of one line or circle joined again) as cut edges on
`CUT_OUTER` and `CUT_INNER`, and its bends' centre lines on `BEND_UP` and
`BEND_DOWN` as the Flat Pattern's DXF has them (in the SVG, layers of open
paths). A body in `bodies` may give its own `count`
(`{"body": "F6.b0", "count": 2}`). A flat part takes no `face` (refused in
`add_cut_sheet_parts` and `edit_cut_sheet_part`). Adding a body whose
pattern cannot be developed is refused with the reason; a flat part whose
body is gone or whose pattern can no longer be developed stays on the
sheet with a warning (`part 2 (Body1): ...`), as a missing part does. The
`cut_sheet` query's parts add `flat` and `bends` (their count), with
`geometry` `bend_lines` (`[{"line": [a, b], "up"}]` on the sheet);
`export_cut_sheet` answers `bends` too.

## Print jobs: geometry only or a print project

The **`print_job`** query answers what a job sends, before Send:

| query | fields | answer |
|---|---|---|
| `print_job` | `bodies` (uid or name, in the list's order), `dialect` (the slicer), optional `materials` (the job's choices so far per body: a material id or `null`; bodies not listed take the design's material, their own or their component's, else `null`; unless every body is listed, a mixed list is made sendable: the bodies without a material take the first body's, so that the list shows what is sent), optional `choose` (`{"body", "material"}`: a choice in the list; without `body` it is Set to all) | `delivery`, `status`, `bodies`, `common`, `printer`, `process`, `notes`, `left_out`, `capabilities`, and `refused` for a refused choice (below) |

The answer: `delivery` (`geometry` or `project`), `status` (`receiver`:
geometry only, the receiver's own settings; `complete`: a printer, a
process and every material chosen; `partial`: some parts come from the
receiver's defaults, or the destination leaves chosen settings out),
`bodies` (`body`, `name`, `material`, `material_name`), `common`
(`{"material", "mixed"}`: the job-level value, the material every body
has or `mixed`), `printer` and `process` (`{"chosen", "name"}`), `notes`
(in words, what comes from the receiver's defaults: no printer, a printer
with only MitCad's own settings, no process), `left_out` (in words, the
chosen settings the destination does not take) and `capabilities`
(`project`, `printer`, `materials`, `sends`, `note`).

### Sheet process profiles > Finger Joint

Laser-sheet plates that meet at an edge get alternating fingers along it
(`core/model/src/features/finger_joint.rs`). Plates whose faces lie along
the component's axes are planned exactly from their boxes, as below; plates
at any other angle from their slabs (each plate's largest planar face, its
axes and its thickness behind it): where two plates' solids overlap, the
overlap is divided along the line their planes meet on (the cross product
of their normals), each segment's slab, wider by the clearance as below,
kept to the overlap and cut from the plate that does not own it, a third
plate's overlap at a joint's end kept by the first of the three. Plates at
an angle that only touch, one's end on the other's face, are joined where
the end meets the face: the end plate's slab carried on past its end runs
into the other plate there, and the end plate grows its fingers into it as
for touching plates below. Plates that neither overlap nor touch are
refused in words ("the plates do not meet: …"). Two plates meet where their boxes
overlap (a corner prism: each plate drawn to the outside of the joint) or
touch (one plate's end against the other's face). The joint's region is
the overlap, or for touching plates the end's footprint taken through the
other plate's thickness, and runs along its longest side. Its length is
divided into fingers of `finger_width` (default 2.5 times the joint's
thickness): the odd count nearest to the length over the width (the larger
on a tie), or `count` when given. The first plate in `bodies` (the second
with `flip`) takes the fingers at both ends of an odd count; `end_margin`
(default 0) keeps that much at each end whole for it. Each plate's fingers
keep their size and the other plate's slots are wider by `clearance`
(default 0.1 mm) on each side along the joint, so every finger has the
clearance on both sides. Touching plates: the end's plate grows its
fingers into the other plate, which loses them with the clearance. With
more than two bodies every pair that meets is joined; where three plates
meet (a box's corner) the part of the joint inside the third stays with
the plate listed first of the three. Both bodies keep their ids. Refused
in words: fewer than two plates, "the two plates do not meet: …", a count
that is not a whole number from 1 to 1000, "the fingers (… mm) are too
narrow for the clearance of … mm on each side", a plate its slots cut
apart. Slots are `finger_width`, `count`, `clearance` and `end_margin`
(the count unitless). Volumes with OCCT: `cli.sheet_laser_joints`.

### Sheet process profiles > Flat Pack

`add_flat_pack` turns a box solid into the six plates of a laser-cut
box: the `flat_pack` feature (`features/flat_pack.rs`) and a cut sheet with its
plates nested (`add_cut_sheet` with `nest`), one undo step "Flat Pack";
refused, it leaves nothing (mitcad#2527).
The answer has the feature's `uid`, its `bodies`, the cut sheet's
`drawing` and its `warnings`. `width`, `height` and `kerf` are the cut
sheet's.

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

## Linked parts of a design

- **The link records them** (`ExternalLink::parts`, in the design file as
  the component link's `parts`: each `occurrence` (uids from the design's
  root) or `body`, its `name` there and the numbers of the bodies it gave,
  `bodies`). A design file without `parts` links the whole design, so
  designs saved before do not change.

| Command | Fields | Result |
|---|---|---|
| `insert_component` | `parts` (`occurrences`: paths, `bodies`: uids) besides its other fields | as without, plus `parts` (below) |
| `set_link_parts` | `component` (a linked component: uid or name), `parts` (as `insert_component`'s; null or left out: the whole design), `base` (the folder of a relative link path; left out: the design file's) | `component`, `changed` (false: it linked those parts already, no undo step), `parts`, `messages` (a line per chosen part the design no longer has), `bodies` (the component's bodies now) |

| Query | Fields | Result |
|---|---|---|
| `link_parts` | `component` (a linked component), or `path` (a design file, against `base`), `base` | `file` (the file's name), `occurrences` (the design's tree from its root: `uid`, `name`, `path` (uids, `O1/O4`), `visible`, `children`), `bodies` (the root's bodies at its marker: `uid`, `name`, `visible`), `chosen` (the component's `parts`; null for the whole design or with `path`), `rows` (the design's configuration rows' names in its table's order; empty without a table), `default_row` (null without rows), which Insert Component offers (mitcad#2695), and `closed` (Only these rows; else the rows are presets, mitcad#2691) |
