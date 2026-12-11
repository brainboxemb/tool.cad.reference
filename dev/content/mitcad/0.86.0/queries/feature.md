{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "feature",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/feature.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/feature.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `feature` | `uid` | `uid`, `name`, `type`, `suppressed`, `status`, `error` (only a failure), `level`, `notices` (when any), `visible`, `visible_set`, `warnings` (when any; also as notices), `import` (the import note, when any), `missing_profiles` (when any: the `profiles` references of its definition that no region of their sketch shares a curve with any more, `{"sketch", "region"}`; an edit panel leaves them out, mitcad#1264), `def` (parameters by name) |

Tutorial pages read the design

| `query` | Fields | Answer |
|---|---|---|
| `feature` | `name` (optional: a name or uid), `type` (optional) | `name` given: that feature (of `type` when given); else the last feature before the timeline marker (of `type`): `uid`, `name`, `type`, `suppressed`, `status`, `error`, `rolled_back`, `operation` and `extent` where its definition has them, `def` (its definition with the parameters' values, mm and radians, in place of their names, cut to what a lesson checks, mitcad#2615: numbers, booleans, words of at most 64 characters without spaces or path separators, and the objects and lists of at most 64 of them, four levels deep; no field whose name has the word name, path, file, url, source, link or text) |

## Values

- **A feature value that uses the slot's own parameter** (mitcad#1536)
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
  nothing. `depth = depth * 2` is a circular reference, as above.

## Feature definitions

The `def` of `add_feature`, `edit_feature` and `preview`, and the `def`
the `feature` query returns. Design files store the same fields with
parameter names. Each type is a module `core/model/src/features/<type>.rs`.
Lengths in millimetres, angles in radians; every length, angle, quantity,
fraction and factor is a value ([Values](#values)).

Shared rules:

- What is worth knowing of how a feature was built but needs no action is
  information (mitcad#1106): its status stays `ok`, its `level` is `info`,
  each an `info` notice after the warnings, listed in the `feature` query's
  `infos` and a preview's `infos` (beside its `warnings`). A fillet or
  chamfer built 0.1 % smaller than asked says so: where OCCT fails at the
  exact size because the dressup takes a face away and builds 0.1 %
  smaller, which leaves a strip of 1e-3 of the size where the face was,
  the strip is removed (its neighbours extended to meet, the dressup's face
  taking its names) and the info stays. A strip with more than 16 faces
  beside it stays (mitcad#1337: OCCT's defeaturing grows every one of them
  by the strip's whole extent and intersects each with each; a strip along
  a rounding of 44 edges round a circle took minutes and gigabytes), and
  so does a strip beside a face on a torus that passes through its own
  axis with a hole narrower than a strip (major radius no larger than
  minor and below the strip width: grown into the whole torus, its
  intersections do not end, mitcad#3973). Where
  a strip stays (it has that many faces beside it or such a torus, or its neighbours
  cannot be extended to meet, as the disc a frustum's rim under a
  spherical cap leaves when rounded so that the ball touches the cap at
  its pole only), the feature has a warning instead of the
  info, its places the strips (mitcad#1783): "the fillet is built 0.1 %
  smaller than asked and leaves a sliver of a face it should take away: at
  its exact size the geometry kernel cannot build it". A
  dressup that takes a face away
  and that OCCT builds at its size (the port's patch 1100: a pocket's walls
  as high as the bevel of their top edges) has no note. Evaluators call
  `EvalContext::inform`; `Kernel::infos` gives the geometry's
  (`geometry::Shape::infos`).

- What a feature's panel points out while it is open, but the user
  accepts with the result, is a remark (mitcad#1914): a fillet's or a
  chamfer's tangent chain that stops where other sharp edges meet, the
  edges that continue it left sharp ([fillet](#fillet), `tangent_chain`).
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

### Feature definitions > Profile references after a sketch change

The main region (the piece with the most curves in common, by rule 2's
order) carries the referenced key, so that the faces made from it keep
their names (`F2:end(r{…})`); the other pieces carry their own keys. The
feature keeps its definition and succeeds with a warning, shown in the
`timeline` (status `warning`) and the `feature` query's `warnings`, as
renamed faces do ([Faces, edges and vertices a sketch change
renamed](#faces-edges-and-vertices-a-sketch-change-renamed)): `region
r{c5[c11,c13],c11[c5,c12],…} found as r{c3[c11,c13],…} + r{c3[c11,c13],…}
after a change in Sketch1` (the current keys, the main one first); its
notice reads "a region found again after a change in Sketch1" ("a region
found as 2 regions …" for a split one), the keys its places of kind
`region` with the sketch's uid ([Notices](commands-2.md#notices), mitcad#1334). A loft
section, one region, lofts the main piece and warns that the section was
split. Reverting the edit restores the keys and removes the warning.

### Feature definitions > box, cylinder, cone, sphere, torus

Placed on the plane at plane coordinates (the frame a sketch on the plane
has), height or axis along the plane's normal (negative height: against
it). Each coordinate of `corner` and `center` is a number or, like the
sizes, a value (mitcad#689): an expression or a parameter, such as
`"corner": ["-L/2", "-W/2"]`, which becomes a dimension of the feature
(slots `corner.x`, `corner.y`, `center.x`, `center.y`) and moves the
primitive when the parameters it uses change. A plain number stays a
number, without a parameter, as documents and imports have always
written it, so stored documents load unchanged; the `feature` query
gives a value's parameter name. `operation` and `participants` as for
extrude. Faces:
`<feature>:bottom`, `top`, `side0`..`side3` for a box (side0 at the
corner's y, side1 at x + length, counter-clockwise) and `side0` for
curved faces.

## Commands

A command that brings a warning to a feature that was there before it
says so in its result (mitcad#1729): `"warnings"` lists each warning such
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

## Sketch commands

The `sketch` query (`{"query": "sketch", "uid": "F1"}`) returns:

- `warning_entities` (mitcad#264): one list of entity ids per warning, in
  the order of `warnings`, of what the warning is about, so that a client
  need not read the text: a linked projection's warning lists all of its
  entities when it is `kept` or `lost`, else its `stale` curves when it has
  any, else its `unfollowed` entities; the warning about collapsed curves
  (mitcad#365: a line of no length, a circle or arc of no radius, which make
  no region) lists those curves, also as `degenerate` beside `dof` and
  `redundant`; a warning about redundant constraints lists the entities
  they name (an offset's or a pattern's own bindings: its results or
  entities; a fixed entity itself); a warning about anything else (a
  font replaced) has an empty list. The `warnings` entries stay strings
  (the `timeline` and `feature` queries' are the same strings), so their
  readers are unchanged;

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

## Saving a component as a design

- `references`, in timeline order: `feature` and `feature_name` (the
  feature that refers; for made bodies and joints the one outside),
  `kind` (`sketch_plane`, `projection`, `construction`, `body`,
  `made_bodies`, `cut_target`, `joint`, `point`, `axis`, `profile`:
  mitcad#3585), `target` (where
  it points: an
  occurrence path's name such as `Plate:1`, or the component a feature
  outside is in), `frozen` (false: left out) and `message`, one line for
  the user (`Sketch2: its projection of Plate:1, frozen at its current
  geometry`; `Move3: its point on Plate:1, frozen at its current
  geometry`).

## Joints

Joints connect occurrences and say how they may move against each other
(mitcad#55). They are timeline features of the component they are added
in (the active one, or `component`), recomputed in order like
`move_occurrence` and `capture_position`, and edited, suppressed,
reordered and deleted like other features (`edit_feature` takes the `def`
the `feature` query gives). Code: `core/model/src/joints.rs` (kinds,
frames, what recompute does), `features/joint.rs` (definitions),
`document/joints.rs` and `api/joints.rs`, the joint solver
`core/solver/src/rigid.rs` ([README](../../solver/README.md#joints-rigid-bodies));
tests `joint_tests.rs`, `joint_solver_tests.rs`, `core/solver/tests/rigid/rigid.rs`,
`tools/cli/tests/joints.json`.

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

### Import and export > FreeCAD import (.FCStd)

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

### Import and export > The import's outcomes on the timeline

A feature with a note has the status `warning` while it builds (the
note first in `error`, before its evaluation's warnings); a placeholder
stays `suppressed` with the note as its `error`; a failed feature shows
its error. The `timeline` and `feature` queries give the note as
`import`. A command that changes the feature's definition or one of its
dimensions (the parameters it owns) clears the note when the feature then
does not fail; renaming, suppressing and moving it do not, and undo
brings the note back. The report's texts are the source: the timeline's
notes are made from the report at the end of the import.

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

## A whole design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or
`config` too, see Options below) keeps the design's structure, read only, so that its occurrence can be made
Flexible ([Flexible subassemblies](#flexible-subassemblies-mitcad1793))
and moves as a flexible copy does:

- **The linked component** holds the bodies of the design's root as its
  base feature (the link's `feature`; it may hold none, as the root of an
  assembly often has no bodies of its own: the base feature's
  `linked_tree` is then true), and the design's mount frames as before.

The design file records what was made for what in the link's `tree`
(`components`: `source`, `name`, `component`, `feature`, `gone`;
`occurrences`: `source`, `occurrence`, `gone`; `features`: `source`,
`feature`), by the design's uids, its `envelopes` (`detail`,
`feature`, `occurrences`) and its `options` (above); Save Component as Design keeps it for
a linked component inside the saved one. The `components` query gives the
linked component `"link_tree": true` and each of its components
`"linked_in"` (the linked component's uid). A feature of one of its
components opens the linked design's notice.

### Point cloud tools > Reconstruct

A closed mesh of a cloud as a new mesh body (a base feature, its body
`<name> Mesh`, `source` the cloud's name) in the cloud's component, of
the points in that component's coordinates (a cloud of more than 500 000
points thinned evenly). The mesh tools then work on it. The steps
(`point_cloud_tools/reconstruct.rs`):

| Command | Fields | Result |
|---|---|---|
| `reconstruct_point_cloud` | `name`, `detail` (64, 8 to 256), `neighbors` (12, 3 to 100) | `feature`, `body`, `body_name`, `points` (used), `vertices`, `triangles`, `cell_mm`, `shells`, `dropped_shells` (away from the points), `small_shells` (bubbles under four cubes across), `closed` (every edge shared by two triangles, once each way), `volume_mm3`, `mean_deviation_mm` and `max_deviation_mm` (the cloud's points' distances from the mesh, of at most 20 000). Undo step `Reconstruct PointCloud1` |

## Construction sets

| Query | Fields | Result |
|---|---|---|
| `construction_sets` | | every set in the order added: `name`, `component`, `component_name`, `active`, `members` in the order they joined: each with `kind` (`feature`, `body`), its uid (`feature` or `body`), `name` (its current name), `type` (a feature's: `sketch`, `spatial_sketch`, `construction_plane`, …), `exists` (its item, or the feature that made the body, is in the design) and `active` (false for a feature suppressed or after the timeline marker, and a body not at the marker) |

## Gear Drive

| Command | Fields | Result |
|---|---|---|
| `add_gear_drive` | `drive` (above), `name` (the drive's component; after its type without it, `Planetary Drive`, `Gear Train`, `Rack and Pinion`, `Bevel Pair`, `Worm Drive`, `Crown Drive`), `transform` (its placement in the active component, as `create_component`'s) | `component`, `occurrence`, `name`, `feature` (the first gear), `members` (`name`, `component`, `occurrence`, `feature`), `joints` and `links` (`name`, `uid`), `input` (the joint to drive: the sun's with the ring fixed or the carrier fixed, the ring's with the sun fixed, the first shaft's, the pinion's, the first bevel gear's, the worm's, a crown drive's pinion's), `contact_set`, `made`, `values` (as `gear_drive_values`); one undo step `Add Gear Drive` |
| `edit_gear_drive` | `component` (the drive's component or one of its members, uid or name), `drive` | as `add_gear_drive`; one undo step `Edit Gear Drive` |

| Query | Fields | Result |
|---|---|---|
| `gear_drive_values` | `drive` | `type`; a planetary set's `ring_teeth`, `centre_distance`, `ratios` (`ring_fixed`: sun turns per carrier turn `1 + zr/zs`; `sun_fixed`: ring turns per carrier turn `1 + zs/zr`; `carrier_fixed`: sun turns per ring turn `-zr/zs`, negative as they turn opposite ways), `fixed`, `input`, `output`, `ratio` (the fixed member's), `pitch_diameters` (`sun`, `planet`, `ring`), `outside_diameter` (the ring's); a gear train's `ratio` (input turns per output turn, negative when the output turns the other way), `centre_distances`, `shafts`, `pitch_diameters`; a rack and pinion's `pitch_diameter`, `travel_per_turn`, `rack_teeth`, `rack_length`; a bevel pair's `ratio`, `pitch_angles`, `shaft_angle`, `cone_distance`, `pitch_diameters`; or `error` with the refusal in words |
| `gear_drive` | `component` (the drive's or a member's, uid or name) | `component`, `name`, `occurrence` (the drive's), `feature` (the first gear), `drive` (the definition), `made`, `contact_set`, `values`; refused for a component in no drive |

## Bead

The sheet keeps its thickness: across the bead the other surface is the
face's curve offset by the thickness (each bend of the bead has the inside
radius `radius`, so the face has `radius + thickness` where it is the
outside). Along a line the section is swept straight, about an arc it
turns about the arc's centre, a corner between two lines turns it on the
corner's outer side, a round end turns half of it half a turn. The body
stays a sheet: the bead is kept in the sheet's state (`sheet_state`'s
`overlays`, `{"type":"bead","feature":…,"panel":{…},"side":"front",
"chains":[…],"section":{…}}`, the centre lines in the panel's chart) and
pressed again wherever the panel lies, so Unfold, Refold, a flange or a
rules edit keep it. The Flat Pattern keeps the blank flat and lists the
beads (`flat_pattern`'s `beads`: `feature`, `direction` `up` when the bead
stands out of the viewed side, `outline` and `centerlines` as lines and
arcs in flat coordinates); the DXF draws them on the layer `BEAD`.

## Gear Drive: housing, lists, edit in place and the worm drive

The result's `housing`: `name`, `component`, `occurrence`, `feature`,
`inside` and `outside` (`min`, `max`, in the drive's coordinates) and
`bores` (`point`, `axis`, `diameter`, `through`); `gear_drive_values`
gives `housing` (`wall`, `clearance`). `housing_wall` or
`housing_clearance` without `housing` is refused.

## Paste a sketch as a new sketch

| Command | Fields | Result |
|---|---|---|
| `paste_sketch` | `sketch` (the planar sketch's uid) | `uid`, `name` (the next free `Sketch<n>`), `parameters` (the names made for the copy), `status` (as the `feature` query's), `warnings` (when any), and as every command's answer `error` (null, or the failure, with `failed_features`); undo step `Paste Sketch3` (the copy's name) |

## Punch

The sheet keeps its thickness: each form's other surface is its standing
surface offset by the thickness. A louver rises across its width from
its closed side to `height` at its open side, sheared open there, and
its ends ramp down to the face at 45 degrees along its length; a lance
is raised whole by `height` and sheared along both long sides, its ends
ramping at 45 degrees (a height below the thickness is a half-shear); a
dimple's wall slants by the draft to a flat top, its bends round; a
knockout cuts a ring of slots around its disc, broken by its tabs; a
flanged hole is a collar of the sheet's thickness with the hole through
it. The body stays a sheet: the punch is kept in the sheet's state
(`sheet_state`'s `overlays`, `{"type":"punch","feature":…,"panel":{…},
"side":"front","points":[…],"u_axis":[…],"v_axis":[…],"shape":{"form":
"louver",…},"flat":"formed","clearance":4,"thickness":1}`, the points and
axes in the panel's chart, `side` the surface the forms stand out of)
and pressed again wherever the panel lies, so Unfold, Refold, a flange, a
later cut or a rules edit keep it; a `sheet_fold` whose line leaves all
of a punch's forms on its moving side gives the punch to the moving
panel. The Flat Pattern keeps the blank flat and lists the forms
(`flat_pattern`'s `forms`: `feature`, `form`, `flat`, `direction` `up`
when the forms stand out of the viewed side, `points` and `curves` as
lines, arcs and circles in flat coordinates); the DXF draws them on the
layer `FORM`, as `flat` says. A sheet without forms has no `FORM` layer
and an empty `forms`.

## Reference Faces and Reference Edges

The link is changed by two commands, each one undo step (`Detach <name>`,
`Link <name>`):

| Command | Fields | Result |
| --- | --- | --- |
| `detach_reference` | `feature`: a linked `reference_faces` or `reference_edges` that built at the marker | `feature`, `linked` (false), `status` |
| `link_reference` | `feature`: a detached `reference_faces` or `reference_edges` | `feature`, `linked` (true), `status` |

## Parameters by model location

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

## Components in the patterns and Mirror

- **Follow** (`follow`, the three patterns): the copies go to the
  instances of an earlier Rectangular, Circular or Path Pattern or
  Pattern at Points (`feature`), in the component `occurrence` places
  (omitted: the feature's own): at each active element `T` of it
  (suppressed elements left out, the feature's own `suppressed_elements`
  too, by the followed pattern's numbers) the copy is `W ∘ T ∘ W⁻¹ ∘ P`,
  `W` that occurrence's placement in the feature's component. A fastener
  set grouped at the original hole is so placed at every other hole and
  follows the hole pattern's spacing, quantity, suppressed elements and
  the plate's placement; none lands on the original. The feature's own
  directions, axis or path are kept but unused. A mirror cannot be
  followed, nor a pattern whose copies are scaled (`… scales or mirrors
  its copies`). The followed pattern is not a reference: deleting it is
  allowed, and the feature then fails with `the pattern the components
  follow is no longer in the design` and keeps no copies; it must come
  before the feature in the timeline.

## Drawing picks take only what the view draws

GitHub mitcad/Mitcad#1098: a dimension from a board's edge to a small
through hole's centre could take a point next to the centre that the view
does not draw: with a first pick (`from`), the hole circle's extreme point
on the line from it lies within 2 mm of paper of a click by the centre,
and as it lies on the drawn circle it was ranked before the centre; or the
point where the hole's seam, seen end on, meets the rim. `drawing_pick`
(and `add_drawing_annotation`'s picks given as sheet points, which use the
same picker) now take only what the view draws, for every `type` and
`want` but `snap`:

- **Words**: each answer (the click's and each choice) has `seam: true`
  for a seam or a point of one, `rim: true` for a whole circle's rim point, and
  `feature`, the name of the feature that made the round face (a cylinder
  or a torus) the pick is of or bounds (`Hole1` for a hole's circle,
  centre, rim point or seam), so that the application can name a centre
  and a point beside it differently.

## Sketch profiles of another component

`source` is the occurrence path the region was picked at (one of the
sketch's component), `target` the one the feature's component is seen at;
an empty path (the root) is left out, as in other links. The sketch is
evaluated in its own component and its frame moved into the feature's
coordinates by `T = placement(target)⁻¹ · placement(source)` at the
feature's point of the timeline, so the feature follows the sketch's
edits and both occurrences' placements. The feature and its bodies stay
in the feature's component (the active one for `add_feature`), the sketch
in its own. Without `link` a profile is its own component's, as before,
and a sketch of another component is refused as before (`Sketch1 is in
Support; a feature of Avant cannot use it`). The `feature` query and the
design file keep the link as given; designs saved before read unchanged.

## Geometry links between components in the timeline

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

### An assembly's datums and patterns of components > Freeze a datum in place

| Command | Fields | Result |
|---|---|---|
| `freeze_datum` | `feature`: a construction plane, axis or point that references other components' geometry | `feature` |

## Linked faces followed by their names in the design, Update Link's preview and Re-attach

**Update Link's preview.** `update_link` takes `"hold_if_breaking": true`:
an update that would leave items broken is then not made, and the answer
says `"held": true` with them in `broken`, found as the update itself
finds them; the design and its undo history stay as they were. Either way
the answer lists `broken`: each `{"kind", "name"}`, `kind` one of
`joint`, `as_built_joint`, `constraint`, `motion_link`, `feature` (with
`feature`, its uid), `annotation` (the model's) or `drawing_annotation`
(with `drawing`, `sheet`, `annotation` (its number) and `type`).

## Clone Body

| Command | Fields | Result |
|---|---|---|
| `clone_body` | `body` (it must exist at the timeline marker, in a component that can be changed) | `feature` (the copy step, a `move` with `copy` and the identity), `body` (the clone, `<feature>.b0`), `body_name`, `component_feature` (the `component_from_bodies` step), `component`, `name`, `occurrence`; undo step `Clone Body1` |

## Moving features into components

A design often starts in the root: sketches, extrudes and fillets made
there, and components only later. The root then holds modelled bodies
and components (a hybrid assembly), and Create Components from Bodies
moves a body into a component without the features that made it.
`move_to_component` (mitcad#171, `document/move_features.rs`) moves the
features themselves into new components placed where they were, as if
they had been made there:

- `move_history_into_component` with `feature`, a `component_from_bodies`:
  the features that made its bodies go into the component it made, which
  then has their history (Paste New copies it), and the feature goes.
  Refused when one of them also works on a body that stays.

| Command | Fields | Result |
|---|---|---|
| `move_to_component` | `component` (default the root), `bodies`, `features`, or `groups`; `name` or `names`; `together` (default false); optional `source_occurrence` and `destination` below | `components`: `component`, `occurrence`, `name`, `bodies`, `features`; explicit destinations also return `created` |
| `move_history_into_component` | `feature` | `component`, `name`, `features` |
| `set_hybrid_assembly` | `allowed` (default true) | |

| Query | Fields | Result |
|---|---|---|
| `move_to_component` | as the command, without the top-level `name` and `names` | `component`, `name`, `everything`, `bodies` (the component's at the marker: `uid`, `name`), `hybrid_assembly`, `groups` (`bodies` with names, `features` with `uid`, `name`, `type`), `conflicts` (`feature`, `name`, `groups` (indices), `staying` bodies, `message`), `together` (the expanded groups, or null), `problems`, `destinations`, `keep_together` (the requested boolean) |
| `feature_references` | `def` (a definition as `add_feature` takes it) | `features` it refers to, `components` they are in |

## Sheet rules and base Face

`{"query":"sheet_rules","feature":"F2"}` returns
`{feature,status,version,rules}` with resolved numeric rules. An unavailable
rule returns `{feature,status:"unavailable"}`. Omitting `feature` returns all
available rule outputs. Both queries are available through MCP's read-only
query interface. Feature previews additionally report `sheet_states` from the
preview result; querying the committed document does not publish the preview.

### Sheet Unfold, Refold and Flat Pattern > Flat Pattern

Every bend is developed while the fixed panel stays where it is. The drawing
is in the fixed panel's material coordinates (its chart), so it does not move
with the body and does not depend on which bends the timeline has opened.
`reference_side: "back"` views the back surface: the drawing is mirrored
(`x -> -x`). A valid answer has `status: "valid"`, the source `sheet_version`,
`stationary`, `x_axis`, `reference_side`, `thickness`, the 3D `frame` of the
drawing on the viewed surface in the body's coordinates (`origin`, `x_axis`,
`y_axis`, `normal`), `regions` (the union of all developed charts: one closed
material region, exterior loop first, then holes, as exact bounded curves),
the developed `area`, the developed solid's `volume`, 2D `bounds`, `domains`
(`domain` and `to_flat`, each chart's isometry into the drawing) and `bends`.
Each bend has `bend`, signed `angle`, `radius`, `k_factor`, `allowance`,
`direction` (`up` when its inside is on the viewed side, otherwise `down`),
`centerlines` at `u = BA/2` and `tangents` at `u = 0` and `u = BA`, each line
clipped to the bend's remaining material. A sheet without a body or sheet state
at the marker gives `status: "unavailable"`; an invalid sheet, a stale or
inconsistent development, a self-overlap or a developed solid that does not
build gives `invalid`; a later failure that blocks the sheet gives `blocked`.
They return `diagnostics` and no `regions`, so nothing can be exported from
them. For an invalid or blocked sheet the one diagnostic says why in words,
as a sheet feature on that sheet does (mitcad#1636): the feature that took
the sheet meaning away by its name, its reason and what can be done
(mitcad#3407): a change that only removed material points to Sheet Cut
(`this body is no longer sheet metal: Extrude2 changed it in a way its sheet
metal cannot hold (the cut keeps the cutter's walls, …); to cut across
bends, use Sheet Cut instead`; so does a change without a sheet-metal form,
such as a Scale), one that added material to the sheet's features that add
it (`… (it adds material where it crosses a bend); to add material to sheet
metal, use Face, Flange or Extend instead`), and an import's fallback, the
body its file stores in place of an item the import could not rebuild (a
base feature that replaces the body), says so, why that body is no sheet in
words and that the feature's import note gives the import's reason (`this
body is no longer sheet metal: the import could not rebuild Flange5 and took
the body the file stores for it, which its sheet metal cannot hold (the
file's body adds material outside the sheet's flat faces); the feature's
import note says why it was not rebuilt; to unfold the finished part,
convert it with Convert to Sheet Metal`; where the feature carries the
import's note, the Flat Pattern names the import's reason from it instead,
mitcad#3560: `… could not rebuild Flange4 (sheet walls Flange4 (bend) and
Flange4 (bend 4) pass through each other) and took …`); or the feature that failed on a blocked
sheet (`this body's sheet metal is blocked: Move1 failed on it`), without
internal ids; the browser's Flat Pattern row shows it. The sheet's stored
diagnostics with the features' ids are its `causes` (`feature`, `message`),
for agents. Every other diagnostic is in words too (mitcad#1639): the body
is "this body", the walls a failed development names are named by their
features as the timeline names them (`SheetFlange3`, `SheetFlange3 (wall
2)`, `SheetFlange1 (bend)`), the feature of an overlay by its name; the
same diagnostics with the ids (`body F3.b0 has no Flat Pattern`, `panel F6
slot 0 does not develop flat: …`) are its `details`, given only where they
differ. Omitting `body` lists every item. Repeated queries reuse the evaluation
while the sheet state, rules, settings and algorithm are unchanged.

## Design policy

| Query | Fields | Result |
|---|---|---|
| `policy` | `component` (default: the active one), `preset` and `policy` (optional: report as if set) | `component`, `name`, `active`, `policy` (the nine settings and `preset`: `hybrid`, `part`, `assembly` or null), `settings`: per setting in the order above `setting`, `allowed`, `count`, `items` (each `type`: `sketch`, `feature` or `occurrence`, `uid`, `name`, `component`, `component_name`, `others`: `uid`, `name` of the owners on the other side); `refusals`: for each blocked containment setting the reason a new object is refused; `presets` (mitcad#3547): `hybrid`, `part`, `assembly`, each `preset` and `conflicts`, the blocked settings of that preset the owner's present objects would break, each `setting` and `count` (empty: the preset fits the owner as it is) |
| `policies` | | every owner: `component`, `name`, `policy`, `violations` (count) |
| `sketch_supports` | `component` (default: the active one) | `component`; `denied`: owners whose faces and planes its next sketch (made at the marker; while the component has no sketch or modelling feature before the marker, its first, and the first-sketch settings apply) cannot be attached to, `component`, `name`, `reason`; `denied_paths`: the occurrence paths (`O1/O4`, `""` for the root) that show them, with the reason; `sketches`: the reason the component refuses sketches, or null |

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
keeps (mitcad#1897). An error there has up to three parts, the same as a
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

## Mount frames

| Query | Fields | Result |
|---|---|---|
| `mount_frames` | `occurrence` (a path from the active component; empty: its own) | `component`, `frames`: the mount frames at the marker of the component the path ends in and of those placed in it, each `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `height` (when given; the number its value gives now), `feature`, `occurrence` (its path name), `path`, `frame` (`{origin, x_axis, y_axis, z_axis}` in the design) |
| `mount_preview` | `insert_component`'s fields (`link`, `name`, `transform` taken, not used; `parameters` and `config` configure the part as the insert does, so that its frames, their cells and its shape follow the options) | the part's `name` and `frames` (each `frame` in the part's coordinates, in those options); with `mount` what the placement would do: `frame`, `kind`, `joint`, `target` (`occurrence`, `path`, `geometry`, `frame_override` and `name`: side `b`), `at` (where the frame goes, in the design), `placement` (rows, in the active component), `world` (4x4, in the design), `grid` (a foot's: `feature`, `occurrence`, `path`, `pitch`, `cells`, `cell`, `footprint`, `turns`, `covers`: its cells, `height`: the grid's free height (the number its value gives now) or null, `part_height`: how high the part reaches above its foot, its foot's `height` or measured, or null), or `problems` with the refusal (a part too tall for the grid's `height` too); nothing changes |

## Parameter limits

**A feature's own limits** of the slots a parameter gives its value to are
reported in the same form, as fixed, read-only limits, so that a client
can show them before the feature fails: `intrinsic`, a list of `feature`
(uid), `feature_name`, `slot`, `fixed` (true), `describe` (`1 to 10000,
whole`) and the `<limit>_value`, `_text` and `_number` fields. They are
not applied to the parameter (the feature refuses the value). Known ones
(`parameters::slot_limits`): a pattern's `quantity` (also
`direction1.quantity`), a pattern's or mirror's `scale_copies` and
`scales[i].copies` (1 to 10000, whole), a gear's
`teeth` (at least 5, whole), `pressure_angle` (10 to 35 degrees) and
`profile_shift` (-1 to 0.8).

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

## Notices

- **Features.** The `timeline` and `feature` queries, and the `joints`
  query's joints, links, constraint sets and rigid groups, give a
  feature's `level` (null when it has nothing to say) and its `notices`
  (when any), from one function (`feature_level`, `feature_notices`):
  failed an error (its error), built with warnings a warning (one notice
  per warning; one for the references of a kind a change in one sketch
  renamed, mitcad#1334), built with infos information (one notice per info,
  mitcad#1106), an import note information, then its remarks information
  (mitcad#1914; listed in its `remarks` too, and not counted in its
  `level`, so a feature with remarks alone has a null level). An import
  note or infos alone no longer make the status `warning`: the feature is
  `ok` with the `info` level. `error` carries only a failure; until mitcad#1040 it
  also carried the warnings and the import note, joined with `; `.

## Auto Fix

A feature whose stored reference is no longer found exactly is computed
with what the model found instead and keeps a warning naming both: a
region `found as` another region or the sum of several ([Profile
references after a sketch change](commands.md#profile-references-after-a-sketch-change)),
a face, edge or vertex a sketch change renamed ([Faces, edges and
vertices a sketch change renamed](commands.md#faces-edges-and-vertices-a-sketch-change-renamed)).
The definition keeps the old reference, so the warning stays. Auto Fix
(mitcad#1223; `core/model/src/document/auto_fix.rs`, `api/auto_fix.rs`)
writes into the definitions what the model found and used, so that the
bodies stay as they are and the warnings go:

| Command | Fields | Result |
|---|---|---|
| `auto_fix` | `features`: uids (a selection, a timeline group's members); all features when left out or empty; `shared` (`parameter` or `own`): what a thread's fit does with a named parameter other places use (mitcad#1632) | `warnings` (the reference problems and the thread fit warnings of those features before), `fixed` (those gone after), `changed` and `followed` (the features whose definitions changed; `followed` those not asked for), `left` (each problem left: `feature`, `name`, `message`, `advice`), `fitted` (each face fitted to its thread: `thread`, `name`, `face`, `diameter`, `needed`, `internal`, `source`, `source_name`, `parameter`, `named`, `old` and `new` expression, `others`, `message`), `choices` (the named parameters a fit left for a choice: `feature`, `parameter`, `others`), `filament_faces` (with every feature: the [filament changes at faces](#filament-changes-at-planes-and-faces) an edit renamed, written with the names found, mitcad#1643), `label` (the undo step's name, null when nothing changed) and `message`: `Auto Fix: 2 of 3 warnings fixed; Hole1: the body has no edge E{…}, pick it again` |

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

### Flex > Queries

| Query | Fields | Result |
|---|---|---|
| `flex` | `uid`; `preview` (default false: true reads the previewed definition's evaluation instead, the uid left out for a previewed `add_feature`); `frames` (default false) | below |
| `flex_items` | | every Flex item before the timeline marker, in timeline order: `{"uid", "name", "item" (its name), "type" (its origin's id, when it has one), "body", "length", "length_parameter" (the name of the parameter that holds it), "mass" (grams, when the item has a mass per length), "warnings" (how many)}`; the rows of a cut list. The `parts_list` query's row of an item's body has the item's name as its `designation`, and `flex` (the item's uid), `length` and `flex_type` (its origin's id) beside it; the body's computed properties have its `Length` |
| `end_ports` | `feature` (optional: only that Pipe's or Flex item's), `body` (optional: only the ports of that body, the one under the pointer; only its faces are looked at), `occurrence` and `context` (optional: where the ports' component was picked, as a node's `on`), `component` (optional, with `occurrence`: the component of the item that will use the ports; the active one when left out) | [End ports](#end-ports) |
| `flex_types` | `text` (optional: only the types whose name or id holds every word), `project` (optional: the project's folder, for the project's types) | [Flex types](#flex-types) |

## A parameter's range tried on a copy

| Query | Fields | Result |
|---|---|---|
| `parameter_range` | `parameter` (name); optional `values` (1 to 50 numbers in mm, radians or plain numbers, as `set_parameter`'s `value`) or `steps` (2 to 50 values evenly from its min to its max, both included; 2 when neither is given), `time_limit_s` (1 to 600 seconds for all values together, default 30) | `parameter`; `current` (`value`, `text`, `body_count`, `bodies`, `failed_features`, `feature_warnings`); `values`, one per value: `value`, `text`, then `changed`, `body_count`, `body_count_change`, `bodies` (`uid`, `name`, `volume`, `bbox` {`min`, `max`}, and `volume_change` and `bbox_change` {`min`, `max`} against the same body now, or `new`; `changed`), `removed_bodies` (`uid`, `name`), `failed_features` (`feature`, `name`, `error`, `new` when it does not fail now), `new_warnings` (`feature`, `name`, `warning` as the feature gives it, `message` as a person reads it), `applied`, `applied_text` and `limited` when the limits held the parameter at another value; or `error` when `set_parameter` refused the value; or `timed_out`; `timing_ms` each; `timed_out`, `timing_ms` and `time_limit_s` of the whole query; changes nothing |

## Convert to Features

| Command | Fields | Result |
|---|---|---|
| `convert_derived_part` | `feature` (the `derived_part`) or `component` (the part's component: its derived part); `check` (default false: with true nothing changes, the answer says what it would make, or the refusal why not) | `check`, `component`, `features` (`uid`, `name` of each new feature, in timeline order), `history` (false: the source's bodies have no history, the part became a plain body), `bodies` (each body of the part and the body that took its place), `rewritten` (the features whose references were rewritten, by name) |
