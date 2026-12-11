{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "parameters",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/parameters.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/parameters.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `parameters` | | `name`, `expression`, `unit` (`""` for unitless), `value` (mm or rad), `text` (the value in its unit, `"12.5 mm"`), `number_text` (the same without the unit, `"12.5"`; a text parameter's text), `shown_expression` (the expression as the parameters table shows it: the number alone when the expression is one literal in the parameter's own unit, `"10"` for `10 mm` in a millimeter parameter, else the expression as written; mitcad#2672), `comment`, `kind` (`user`, `model`, `reference`: a driven dimension's, read-only), `owner` (the feature of a model or reference parameter), `dependencies` (names its expression and its limits use), `favorite` and `published`, `type`, and when set `published_own`, `type_set`, the form fields, `overridden` ([Parameter forms](#typed-parameters-and-parameter-forms-mitcad2691)), `group` (a user parameter's group, only when it is in one; [Parameter groups](#parameter-groups-mitcad2180)); for a user parameter something uses `used_by` (what keeps `delete_parameter` from deleting it, in words: features, bindings, CAM setups and operations, `the rule <name>`, `the configurations`, and the parameters whose expressions use it, a feature's as `d1 of the feature Extrude1`; mitcad#2202); with limits also `limits`, `unclamped`, `unclamped_text`, `unclamped_number_text` (without the unit), `limited`, `limit_message`, `limit_references`, and `intrinsic` for a feature's own limits ([Parameter limits](commands-2.md#parameter-limits)) |

## Values

- Decimal point or comma: `"1,5 mm"` is `"1.5 mm"`. A comma directly
  between two digits is a decimal comma (also `,5` and `5,`); any other
  comma separates function arguments (`max(a, b)`, `max(1, 5)`), and `;`
  always does. `max(1,5)` is therefore `max(1.5)`, and its error says to
  write `max(1; 5)`. No thousands separators: `1,000` is 1 and `1 000` an
  error. Parameters keep their expressions with decimal points, in the
  design file and in the `parameters` query.

- A driven sketch dimension has a read-only **reference parameter**
  (mitcad#231): the next free `d<n>`, commented `Sketch1 length (driven)`,
  kind `reference` in the `parameters` query, owned by the sketch. Its
  value is what the dimension measures, set each time the sketch solves;
  its expression is that value as a number. It can be renamed and used in
  expressions; `set_parameter` with a value, an expression or a unit is
  refused. `sketch.set_dimension` on the dimension makes it driving, and
  the reference becomes its model parameter under the same name;
  `sketch.set_driven` makes a driving dimension's own parameter its
  reference, keeping the name.

### Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `add_feature` | `def`, `name` (optional), `component` (optional: a component's uid or name; the active component when left out), `after` or `index` (optional: where in the timeline, see [Adding a feature in the middle of the timeline](commands-2.md#adding-a-feature-in-the-middle-of-the-timeline)); `fit_faces` and `shared` (a thread, at the marker: its faces fitted to it in the same undo step, [Fitting the face to the thread](#fitting-the-face-to-the-thread-mitcad1632)); `uid` (optional: the feature's uid instead of the next one, refused when a feature has it; counting goes on after the larger of the two, [Scripts from the timeline](#scripts-from-the-timeline-mitcad2245)); `pieces` (optional, with `uid`: what the feature remembers of the pieces of its splits, as the design file's `split_pieces`, mitcad#2268) | `uid`, `name`, `parameters` (created); with `fit_faces` `fitted` and `fit_left`; for a new-component operation placed beside a component that takes no components `placed_in`, `instead_of`, `placement_warning` ([Design policy](commands-2.md#design-policy)) |
| `edit_feature` | `uid`, `def` (same type) | `parameters` (created); `user_parameters` and `notes` when a value that uses its slot's own parameter kept that parameter as a user parameter ([Values](#values), mitcad#1536); when the edit makes a new component placed beside a component that takes no components `placed_in`, `instead_of`, `placement_warning` ([Design policy](commands-2.md#design-policy)) |
| `delete_feature` | `uid`, `dependents` (default false) | `deleted`: uids in timeline order; `notices` for the cut-scope exclusions it dropped ([Assembly scope for Extrude Cut](#assembly-scope-for-extrude-cut)). What a joint that goes as a dependent placed stays where it is (mitcad#1820) |
| `suppress_feature` | `uid`, `suppressed` (default true), or `expression` (a condition the suppression follows; [Bindings](commands-2.md#bindings-values-from-expressions)); `dependents` (default false: with `suppressed: true`, the active features that use it too, [Suppressing with the dependents](#suppressing-with-the-dependents-mitcad2314)) | with `dependents` `suppressed`: the uids whose suppression changed, in timeline order |
| `reorder_feature` | `uid`, `index` (new timeline index) | |
| `rename_feature` | `uid`, `name` | |
| `rename_body` | `uid` (body), `name`; or `formula` instead of `name`: a text formula the name follows ([Names by formulas](#names-by-formulas-mitcad3861)) | with `formula`: `name`, the name it gives |
| `set_marker` | `position`: the number of features before the marker; `temporary` (default false) | |
| `add_parameter` | `name`, `value` (number in mm, or an expression) or `expression`, `unit` (optional), `comment`, `min`, `max`, `step`, `strict` ([Parameter limits](commands-2.md#parameter-limits)), `group` (a path nested with `/`, made when it does not exist; [Parameter groups](#parameter-groups-mitcad2180)), and the form fields of `set_parameter` but `reset` ([Parameter forms](#typed-parameters-and-parameter-forms-mitcad2691)), one undo step | |
| `set_parameter` | `name`, and any of: `value` (number in mm or rad, written in the parameter's unit, or an expression; `true`/`false` for a boolean) or `expression`, `unit`, `comment`, `favorite`, `min`, `max`, `step`, `strict` ([Parameter limits](commands-2.md#parameter-limits)), `group` (a user parameter's; `""` takes it out of its group, [Parameter groups](#parameter-groups-mitcad2180)), `type`, `published`, `label`, `help`, `widget`, `value_labels`, `value_pictures`, `visible_when`, `formula`, `reset` ([Parameter forms](#typed-parameters-and-parameter-forms-mitcad2691)); one undo step | `changed`: parameters whose values changed, the text parameters whose texts changed among them, whether `value` or `expression` was given |
| `rename_parameter` | `name`, `new_name` | |
| `remove_parameter_name` | `name`: a dimension's or a feature's parameter (or a driven dimension's reference) | `name`: its automatic name now (the next free `d<n>`), `rewritten`: the parameters whose expressions were rewritten ([Values](#values), mitcad#1577) |
| `delete_parameter` | `name` (only when no feature and no other parameter uses it) | |
| `add_parameter_group` | `group`: a path nested with `/` (`Cabinet/Doors`); the parent groups it lacks are made too ([Parameter groups](#parameter-groups-mitcad2180)) | `group`: its path |
| `rename_parameter_group` | `group`, `new_group` (the whole new path) | `group`: the new path |
| `delete_parameter_group` | `group`: its parameters move to its parent group, its subgroups up a level | `moved`: the parameters that were in it |
| `set_parameter_group` | `names` (user parameters), `group` (`""`: out of their groups) | `group` |
| `set_parameter_group_properties` | `group`, any of `label`, `help`, `icon`, `collapsed`, `visible_when`, `published`, `order` ([Parameter forms](#typed-parameters-and-parameter-forms-mitcad2691)) | `group` |
| `order_parameter_group` | `group` (`""`: the top), `parameters` and/or `subgroups` in form order | `group` |
| `set_units` | `length`: the document's length unit (`mm`, `cm`, `m`, `in`, `ft`, …); `sketch_length_decimals` (optional): decimal places of sketch lengths by unit, 0 to 12 each ([Sketch length decimal places](#sketch-length-decimal-places-mitcad3401)) | `changed` |
| `group_features` | `features` (uids of a run of features next to each other in the timeline, in any order, none in a group yet), `name` (default the next free `Group<n>`) | `name` |
| `ungroup` | `name` | the features stay |
| `rename_group` | `name`, `new_name` | |
| `recompute` | `all` (default false): every feature evaluated again from the start, without cached or stored results ([Recompute All](#recompute-all-mitcad1982)) | `notices`: one information for each drawing of a design file written before mitcad#1293 whose views were pinned to the bodies shown (*Drawings in the design*), when there are any; with `all`, `changed` |
| `sketch.*` | see [Sketch commands](#sketch-commands) | |

- `add_parameter` and `set_parameter` reject commands containing both
  `value` and `expression`. `set_parameter` also accepts only `unit`,
  `comment`, `favorite` or `group`; a unit-only edit keeps the existing
  expression, so `10 mm` in `cm` is still 10 mm. A unit of another kind
  (a length to an angle or to no unit) keeps the number instead
  (mitcad#3183): an expression that is one number in the old unit
  (`0.2 mm`, as the `parameters` query's `shown_expression` gives `0.2`)
  becomes that number bare, read in the new unit (`0.2` without a unit,
  0.2 deg), in the same undo step, and only when no other parameter's
  value changes with it (else refused: "gap cannot change to Number: rim
  would change from 0.12 cm to 0.3 cm"); any other expression stays and
  is refused when it does not fit the new unit.

- Parameters copied from another document retain that document's default
  units for implicit units inside expressions. The `parameters` query and
  saved parameter record expose them as `expression_units` (`length`,
  `angle`). Editing the expression or applying a configuration keeps these
  defaults; the parameter's own `unit` still takes precedence for its
  dimensions. Changing the destination document's units does not reinterpret
  these copied expressions. Their parameter references remain editable.

## Sketch commands

Results of editing commands: `entities` (new points and curves),
`constraints`, `dimensions` (new ids), `parameters` (created), `texts`,
`removed` (when anything was removed), `made` (the main curves the tool
made, in order) and `status` (as the `sketch` query: `dof`,
`fully_constrained`, `redundant`, `conflicts`). A drawing command's
result also has `inputs` (mitcad#1897): each point input field with the
point at it as written (`{"start": "p3", "through": null, "end": "p4"}`;
`null` where the command makes no point of its own; a spline's `points`
as a list; a centre-mode arc's `end`, a direction, is the end point the
arc made on its side, mitcad#3713), and with expression coordinates `coordinates`, see [Point
coordinates as expressions](commands-2.md#point-coordinates-as-expressions-mitcad1897).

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

### Joints > Commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_joint` | `kind`, `slide_axis`, `a`, `b` (origins; `occurrence` by uids or names from the component), `offset`, `angle`, `flip`, `limits`, `position`, `start` (where the free motions start, as the definition's; `{"tz": 0, "rz": 0}` puts a cylindrical joint's origins together as the Joint command does), `name`, `component` (the active one when left out) | `uid`, `name`, `parameters` (created), `state`, `solved` |
| `add_as_built_joint` | `kind`, `slide_axis`, `a`, `b` (occurrence paths), `origin`, `limits`, `position`, `name`, `component` | the same; `relative` recorded from the placements at the marker |
| `add_rigid_group` | `occurrences` (two or more, by uids, names or paths from the component: each down through the Flexible placements it lies in, mitcad#4009, keeping its own path: members at different levels make a group across levels, mitcad#4012), `name`, `component`; the members' placements at the marker are recorded (`relative`, mitcad#2946) | `uid`, `name` |
| `drive_joint` | `joint` (uid or name; of a shared name the only joint, [Feature names are not unique](#feature-names-are-not-unique-mitcad1107)), `values` (per motion a [value](#values), or null to take the position away) | `uid`, `parameters` (created), `state`, `values`; one undo step `Drive Joint1` |
| `drag_occurrence` | `occurrence` (uid, name or path; a path through a flexible occurrence drags in its parent, [Flexible subassemblies](#flexible-subassemblies-mitcad1793)), `point` (in the parent component's coordinates, moving with the occurrence; its origin when left out), `target` (a point), or instead `ray` (`origin`, `direction`: the pointer's ray, [Joint drags that follow the pointer](#joint-drags-that-follow-the-pointer-mitcad4053)) | as `joint_drag`; one undo step `Drag Pin:1` |

## Assembly constraints

| Command | Fields | Result |
|---|---|---|
| `add_constraint_set` | `rows` (as above; occurrences also by names from the component, `Pin:1`), `name`, `component` (the active one when left out) | `uid`, `name`, `parameters`, `state`, `solved` |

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

### Import and export > FreeCAD import (.FCStd)

The result: `file`, `design` (the document's label), `items` (objects),
`bodies`, `counts` (objects per outcome: `body`, `component`,
`occurrence`, `parametric`, `partial`, `fallback`, `included`,
`skipped`) and `report`:

- `parameters`: per parameter `name`, `source`, `object` and its `cell`,
  `property` or `constraint`, `describe`, FreeCAD's expression
  `freecad`, MitCad's `expression`, `value`, `freecad_value`, `outcome`
  (`parameter`, `value`, `mismatched`, `skipped`) and `note`;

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

### Import and export > .iam import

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

## Parameter groups

- **Queries.** The `parameters` query gives a grouped parameter's `group`
  (none for an ungrouped one); the `parameter_groups` query lists every group with
  its `path`, its own `name`, its `parent` and the `parameters` in it, a
  parent before its subgroups, in the order the groups were made.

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

- **Each component of the design** becomes a component of its own, named
  as in the design (made unique), holding the component's own visible
  bodies as a base feature (`linked_tree`, in its own coordinates), with
  the materials and appearances the design gives them. Each occurrence of
  the design is placed where the design places it at its marker (in the
  linked component, or in another of these components), grounded,
  shown and see-through as there; a flexible one keeps its values.

- **The design's joints, as-built joints and rigid groups** come along as
  features of the components they belong to (a joint of the design's root
  is one of the linked component), named as in the design where the name
  is free. A joint's origins are fixed planes at the frames the design
  gives them (`{"origin", "normal", "x_axis"}` on the same occurrence
  path), its offset, angle, limits and position numbers: nothing of it
  depends on the design's history. Relationships that do not hold in the
  design and suppressed or rolled-back ones are left out.

- **Read only.** Every one of these components is refused as the linked
  component is ("Key is part of Slider, which is linked from
  slider.mitcad; it changes only with that file"): activating it, adding
  or editing its features, `drive_joint` of their joints,
  `set_occurrence_transform`, `set_occurrence_grounded`, deleting an
  occurrence in it, and making an occurrence in it flexible. A drag moves
  a part of it only inside a flexible occurrence of the linked component,
  for that occurrence alone; otherwise it is refused. Shown and
  see-through stay this design's own.

- **Flexible.** The linked component has components in it, so its
  occurrence can be made flexible (`set_occurrence_flexible`): the
  design's joints then move in the parent for it alone (`drive_joint` with
  `occurrence`, drags, Animate), and the parent's joints may join the
  design's parts (`"occurrence": "O1/O3"`).

- **Read again** (`update_link`, `update_links`, opening the design):
  everything is updated in place: the bodies, the occurrences'
  placements and grounding, the joints (whose uids stay, so that a
  flexible occurrence keeps its own values of them, within their new
  limits), and a component renamed in the design is renamed. New
  components, occurrences and joints come in. Those the design no longer
  has go, with the features that depend on them, but a part that a
  feature of this design uses (a joint of the parent on it) stays where
  it was with its saved bodies and the line "Key:1 is no longer in
  slider.mitcad; it stays where it was, as this design uses it". A
  flexible occurrence's own values of a joint gone are dropped with the
  line "Slider:1: its own value of Joint1 is dropped, as slider.mitcad no
  longer has the joint". The lines are `update_link`'s `messages` (load
  warnings for `update_links`).

- **At rest (mitcad#2695).** The design is read with its joints at
  rest: each free motion at its rest value, else at 0 within its limits
  (the lower limit when 0 is below it, the upper when above), the
  joint's drive (`position`) left out and the value written as `start`;
  an as-built joint is held at its rest value or that limit. The
  placements, frames and motion link values read are those of that pose,
  so that a drive or a drag saved in the file moves no link. A flexible
  occurrence's own values still place it. A mechanism of the design
  (relationships joined through the occurrences they join, other than
  grounded ones and those a rigid group joins to one, and through motion
  links) with a joint, as-built joint, constraint set or motion link that
  does not hold at rest but holds as the file has it keeps its joints'
  drives and drags as the file has them (mitcad#2902, GitHub
  mitcad/Mitcad#929): rest values that cannot hold together, such as a
  closed loop that cannot close with every free motion at rest, would
  otherwise leave those relationships out and the parts they place
  loose. The other mechanisms stay at rest. The read then has the line
  "Some joints of slider.mitcad do not hold together at their rest
  values, so they keep the positions the file was saved with; give them
  rest values at which they hold together to bring them in at rest"
  (`update_link`'s `messages`). A display envelope is made of the same
  pose.

- **Order (mitcad#2902).** Read again, the joints, rigid groups,
  constraint sets and motion links made for the design keep the order of
  the design's timeline: one the design added goes just after the one
  before it (before the features this design added after the link), and
  one that stands after the next one here (moved earlier in the design)
  goes just before that one, unless it would pass a feature it uses. A
  rigid group joins its members for the joints after it only, so a group
  the design added before its joints holds its members for them here
  too. (A group with its members' placements recorded also puts them
  back together where the joints before it moved them apart,
  mitcad#2946; the read keeps that record.)

- **Visibility by condition (mitcad#2695).** An occurrence the design
  shows by a condition (`visible_when`) takes the condition's
  visibility each time the design is read; the others keep the
  visibility this design gives them.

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

- **The flat form stays.** A design without components, chosen parts
  ([Linked parts of a design](commands-2.md#linked-parts-of-a-design-mitcad2130)),
  designs without components linked with options, library parts (but
  those whose components are joined, [Joints inside a library
  design](#joints-inside-a-library-design-mitcad2911)) and every link
  saved before
  keep the design's bodies as one base feature, also when they are read
  again; chosen parts made whole again by `set_link_parts` with `null`
  stay flat too.

- **Choose Linked Parts** (mitcad#2252). `set_link_parts` prunes the linked
  tree at the selected occurrence paths or root bodies. It preserves the
  ids of retained parts and relationships. A relationship whose endpoints
  are left out is dropped and named in `messages`. A part used by a
  parent feature stays in place as on update. `parts: null` restores the
  whole tree. A link initially inserted with chosen parts stays flat.
  Retained placements of a source component can have different nested
  selections. Their definitions and relationships are then copied
  separately, and parent joints and constraints follow their new paths.
  A choice that would detach an existing parent relationship on one of
  those placements is refused; the message names the relationship.

- **Show as Envelope** (mitcad#2252). `set_link_envelope` presents one body
  for the selected occurrence, or for each occurrence of the component
  with `all: true`. Its component and the linked tree stay in the document
  to keep parent relationships and flexible joint values. Showing the
  occurrence in full removes the presentation override. The `components`
  query gives the detail size as `envelope` and the body id as
  `envelope_body` on the occurrence.

- **More read-only relationships.** Constraint sets are copied when each
  reference can be represented by a fixed point, axis or plane. Sets that
  require cylinders, spheres or circles are left out because the fixed
  references carry no radii or curve kinds. Motion links with numeric
  coupling sizes whose both joints come along are copied and follow the
  remapped joints (their uids kept on update, read only, removed when
  gone), so that they move with them, also in a flexible occurrence.
  Picked sizes
  and cam profiles depend on source topology and are left out. Machined
  occurrences are shown with their component's plain bodies.

## BUILD: profiles in parallel

**Editing.** `build_edit` of such a part takes `at.offset`, `at.from` (a
new From alone keeps it where it is), `at.across` (`middle`, `slot`),
`rotate` (quarter turns), `length` (a value, or `{"match": "target"}`),
`config` and `parameters`: the part is placed anew on the same side with
what changed (its joint and its derived part edited), in one undo step
(`Edit <name>`; `changed` lists `offset`, `from`, `across`, `rotate`,
`length`, `config`, `parameters`). `flip`, `tilt`, `to`, `lie`,
`at.point` and a bound length are refused; `ends`, `machining`, `cuts`,
`grade` and `limits` go in a `build_edit` of their own (as for any part).
`at.across` and `{"match": "target"}` on a part that is not placed in
parallel are refused.

## Parameters in drawings' texts

- **The reference.** `{param:Name}` in a text stands for the value of the
  parameter `Name` (the `parameters` query's names: user parameters and
  the features' own alike). The prefix may be in any case and spaces
  around the name are left out (`{ PARAM: Length }`); Insert Parameter
  writes `{param:Length}`. It may stand anywhere among other words:
  `L={param:Length} BY {param:Maker}`.

## Paste a sketch as a new sketch

| Command | Fields | Result |
|---|---|---|
| `paste_sketch` | `sketch` (the planar sketch's uid) | `uid`, `name` (the next free `Sketch<n>`), `parameters` (the names made for the copy), `status` (as the `feature` query's), `warnings` (when any), and as every command's answer `error` (null, or the failure, with `failed_features`); undo step `Paste Sketch3` (the copy's name) |

## Library designs of several parts

- **One component per part.** A linked `insert_component` of such a
  design makes a component of each part, or of the one `library.part`
  names (its id). Each component is made by a derived part of the one
  library source the design keeps, with the part's bodies only
  (`derived_part`'s `bodies`), the same row and the same options (the
  insert's `parameters`, none when left out). Each is named after the
  whole and the part (`Carry case Lid`); its designation likewise. A part
  the design does not have is refused with the parts it has; so is a
  `part` of a design without parts.

## Joints inside a library design

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A whole design linked with
its components](#a-whole-design-linked-with-its-components-mitcad2209),
extended to library parts:

- **What stays as it was.** A library design without joints, also one
  with components, comes in flat (its bodies in one base feature). A
  part linked flat stays flat when a later version has joints; insert it
  again to take them. Library parts with options (`parameters`) keep
  their components and joints too, read in the options, and the parts
  of a design of several parts are joined by the design's joints between
  them ([Joints of library parts with options and between
  parts](#joints-of-library-parts-with-options-and-between-parts-mitcad2948)).

## Joints of library parts with options and between parts

- **With options.** A linked `insert_component` with `library` and
  `parameters` of a design whose components are joined (components in
  its root and a joint or as-built joint that is not suppressed) comes in
  as a design file with components linked with options does ([A whole
  design linked with its
  components](#a-whole-design-linked-with-its-components-mitcad2209),
  mitcad#2695): the library's component is kept as a library source of
  the design, configured in the row (`library.config`) and the values,
  and read with its components, joints, as-built joints, rigid groups,
  constraint sets and motion links, read only, at rest. A limit given by
  a parameter (`"limits": {"rz": {"max": "Open"}}`) is the options'
  value. No derived part makes it: its base feature holds the root's own
  bodies (often none). Its component is named and recorded as a library
  part with options is (its designation and row in those options; the
  record's `rev` the version read). Each insert makes a component of its
  own.

## Casework

| Command | Fields | Result |
| --- | --- | --- |
| `add_casework` | `type` (`cabinet`, `box` or `drawer`), `width`, `depth`, `height` (outside; along x, y front to back, z), `thickness` (the panels'; default 18 mm a cabinet's, 10 mm a box's, 12 mm a drawer's), `joint_depth` (the dados', rabbets' and grooves'; default a third of the thickness), `name` (its component's; default `Cabinet`, `Box` or `Drawer`, made free with ` (2)`), `component` (default true: in a component of its own, placed in the active one; false: in the active component), `material` (every panel's, as `set_body_material` takes it: `plywood_birch`, `wood_oak`, `mdf_raw`, ...), and the type's fields below; each size a number in mm or an expression | `type`, `component`, `occurrence` (null without a component of its own), `name`, `group`, `parameters` (field: the parameter's name), `panels` (`[{name, feature, body}]`), `joints` (`[{feature, kind, panel, into}]`), `grooves` (`[{feature, name}]`), `pins` (a cabinet's shelf-pin pattern), `slides` (a drawer's slide planes), `features` (every feature made, in order); undo step `Casework Cabinet` (`Box`, `Drawer`) |

## Radius and diameter switched in place

- What uses the dimension's parameter keeps the value it had, at its own
  scale. When anything else uses the parameter (another parameter's
  expression, another dimension or feature, a binding, the form, CAM, the
  configurations; `DocState::parameter_used_besides_slot`), the dimension
  takes a new parameter of its own with the new value (result
  `parameters`), and the old one becomes `0.5 * d2` (or `2 * d2`) of it, so
  that it follows the dimension: with `d1 = base + 2 mm` (10 mm) and
  `dep = d1 + 5 mm`, the diameter is `d2 = 2 * (base + 2 mm)` (20 mm),
  `d1 = 0.5 * d2` and `dep` stays 15 mm, and after `base` changes to 10 mm
  the diameter is 24 mm and `dep` 17 mm. Switching back finds that
  parameter (the sketch's, not in a slot, its expression exactly `0.5 *
  d2`), gives it the expression again (`d1 = base + 2 mm`) and makes it the
  dimension's; the new one goes when nothing uses it. Otherwise the
  dimension keeps its parameter and name, and a comment such as `Sketch1
  radius` follows the kind.

## Designs without bodies linked for their sketches and construction geometry

`insert_component` linked whole (no `parts`, `parameters` or `config`) of
a design whose features before its marker make no bodies (only
sketches and construction planes, axes and points; a linked design of
that kind inside it too) and that has at least one sketch or construction
feature takes it as a skeleton instead of refusing it as having no bodies
(`document/link_references.rs`):

- The linked component is read only like any linked design, its
  `ExternalLink::feature` a base feature without bodies
  (`linked_tree: true`). After it, each sketch and construction feature of
  the design (the root's and those of every shown occurrence of its
  components, in timeline order) is a feature of the linked component
  with the design's name and light bulb: a sketch on `xy` with its own
  `frame` where the design solved it, its curves and points with the
  design's ids and `fixed`, without constraints, dimensions, projections,
  patterns, offsets, blocks or equations (texts stay); a construction
  plane, axis or point as a `fixed` one. Coordinates are the design's
  root's, or its one component's when the design is inserted as that
  component (mitcad#2429). The design's mount frames come as for any link.

- The link records them in `references`:
  `{"top": bool, "items": [{"occurrences": ["O2"], "source": "F1",
  "feature": "F9", "gone": bool}]}` (`occurrences` the design's path to the
  feature's component, empty for the root's or the one component's own).
  Other features pick them through the rules for geometry of other
  components (`sketch.create` and `sketch.project` with `occurrence`,
  intersections, policies).

- `update_links`, `update_link` and Edit in Place read the file again
  as for other links: each recorded feature takes its new definition,
  name and light bulb in place (same uid); a feature the design gained
  is added after the linked component's last feature; one it lost is
  removed unless a feature outside the linked component refers to it
  (`References::features`), when it keeps its definition and `gone`;
  a sketch so referred to keeps the curves and points the design lost
  (a curve only with its points), `gone` too. Each such feature gives
  the line `<component>: <feature> is not in <path> as this design uses
  it; it keeps its last geometry until the features that use it are
  given other geometry` at every read, also of an unchanged file. A file
  that cannot be read keeps everything (`… it keeps the sketches and
  construction geometry saved with the project`). Bodies the design
  gains come into the base feature.

- Unchanged: a design with bodies (one that shows sketches or
  construction geometry: mitcad#3800, below), chosen parts, options, a copy
  (`link: false`, its history) and a design with nothing to link (`has no
  bodies to show`); `link_check` finds a skeleton link back as any link.

## A cabinet's drawers

Step 3 of mitcad#2604: `add_casework`'s cabinet takes `drawers` (0 by
default, at most 20), drawers stacked in its opening instead of shelves
and doors (section *Casework*):

- **Parametric.** Changing the cabinet's size or the slide room sizes and
  moves every drawer and its joints again. The drawers' own parameters
  are not listed under the result's `parameters` (they follow the
  cabinet's).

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

## Positions of an assembly

- `capture_assembly_position` `{name?, parameters?}` (Capture Position,
  in the Assemble group): a new Position, `Position1`, `Position2`, … when
  no name is given. It keeps the value of every free motion of the joints
  before the marker (mm, radians; `joint_value`), but a motion that a
  motion link couples to one it keeps already, and a motion driven by an
  expression of other parameters: that one follows its parameters
  (parameter-driven kinematics), and the Position keeps those it is told
  to. `parameters` names the parameters it keeps (a number in mm or
  radians, a text as its text); left out, the configuration's options. A
  design with nothing to keep is refused. One undo step.

- `position` names a Position by its name, else by its id. Each command's
  answer is the Position: `id`, `name`, `joints` (`joint`, its `name`,
  `motion`, `value`), `parameters` (`name`, `value` or `text`) and
  `users`. The `assembly_positions` query lists them all as
  `{"positions": […]}`.

- File: `assembly_positions` (`id`, `name`, `joints`: `{"joint",
  "motion", "value"}`, `parameters`: `{"name", "value"}` or `{"name",
  "text"}`), left out without Positions.

## Skeletons with bodies linked whole: names, ids, sketches

- Sketches and construction geometry: `insert_component` linked whole
  (no `parts`, `parameters` or `config`) of a design that has bodies,
  comes in flat (no component placed in its root, or in its one
  component when read as that, mitcad#2429) and shows at least one
  sketch or construction feature (its light bulb on, set or by default:
  construction features, sketches no feature uses) makes the same link
  as a skeleton without bodies (mitcad#3537): its bodies in the base
  feature (`linked_tree: true`), then every sketch and construction
  feature of it, recorded in `references`, so that a fresh insert and a
  link made before the design had bodies and read again give the same
  linked features. Each linked feature takes the light bulb it has in
  the design: set, or off where the design hides it by default (a sketch
  its features use); this holds for skeletons without bodies too. The
  bodies of such links record their sources (`reference_reread`), so
  their face names are followed as other links' are (mitcad#3643).

## Sketch Chamfer at several corners at once

- Each corner is bevelled as with `a` and `b` (the corner stays as a point
  on both lines; a length dimension of a line becomes the distance from its
  other end to the corner; two held ends stay, each a point on its own
  line). The first corner gets the dimensions `a` and `b` give (comments
  `chamfer distance`, `chamfer angle`). Each other corner gets the same
  dimensions with parameters of its own whose expressions name the first
  corner's (`d4`, and for the second size its parameter), ordinary
  expressions that can be edited; with Equal Distance one parameter of the
  corner drives both of its distances, as before. `made`: the chamfer
  lines in the order of the corners; `parameters`: the first corner's,
  then the others'. One command, one undo step (`Chamfer in <sketch>`).

## Offset's Constrain to Source and Geometry Type

- `constrained` (default `true`, Constrain to Source): `false` makes the
  same curves as the linked offset would (every `direction`, `corners`,
  exact and derived chains) and turns them into plain sketch geometry in
  the same step and undo step (`SketchEdit::unlink_new_offsets` in
  `core/sketch/src/offset.rs`): no `offsets` record, none of its
  dimensions or parallels, no helper line across an arc with its points,
  and no `tangent` at round corners (where `sketch.convert_projected`
  adds one). The curves of each chain keep the points they share; a
  result arc or circle about its source's centre, a round corner's arc
  included, gets a centre point of its own. The result's `made` lists
  the curves as before; its `constraints`, `dimensions`, `parameters`
  and `removed` list nothing of the offset, and the distance's parameter
  is gone. The curves do not follow the source; a drag or a dimension
  edits them as any curve. With `keep_construction` (mitcad#3835) the
  curves keep the flags it gave them.

## Replace Component with a STEP, IGES or board file

`replace_component`'s `path` takes, beside a design file, a STEP or IGES
file (`.step`, `.stp`, `.iges`, `.igs`, any case) and a circuit board's
`.kicad_pcb`:

- `parameters` is refused with either ("options are for a design file or
  a library part, not for a STEP, IGES or circuit board file").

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

- **Linked with options** (`parameters`, [Options of inserted
  components](#options-of-inserted-components), mitcad#1923): the derived
  part's bodies take what the source design, in the part's row and
  values, gives them, by the same rules: when it is inserted, when its
  source is read again (`update_library_parts` with another version or
  row, `update_links` and `update_link` for a linked file that changed)
  and when `set_component_parameters` changes its row. To know which
  bodies the source shows, its design is evaluated once more then, unless
  it gives no body a material or an appearance. What it gave each body is
  recorded on the component's link (`given`); a body whose material or
  appearance was set by hand, or by a binding, keeps it. Changed values
  of its options alone do not read the materials again. A copy has the
  design's own parameters and takes no options (`"link": false` with
  `parameters` is refused); it brings its materials as every copy does.

### Component libraries > Standards and suppliers of library rows

A part with options (inserted with `parameters`) is named by its
component's `standard` as before.

### Configurations: options, rows and rules > The table

`configurations` in the design file and in `set_configurations`:

| Field | |
|---|---|
| `options` | names of user parameters, in choice order: the order in which the cascade repairs them and the choosers show them |
| `closed` | default false. An **open** table allows every combination the rules allow; a **closed** table allows only its rows' combinations |
| `parameters` | other parameters the rows set (a closed table only, as tables did before mitcad#798) |
| `default` | a row's name; the first row when left out |
| `rows` | presets: `name` (unique; what `apply_configuration`, `library.config`, BUILD's `build.rows` and `derived_part.config` name), `values` ({parameter: expression}: the options' constants and a closed table's `parameters`), and optional `designation`, `part_number`, `supplier_url` |
| `rules` | see [Rules](#rules) (mitcad#799) |

- **The row of a combination.** The row whose option values the
  parameters have (all its values in a table without options) is the
  combination's row; it gives the designation, the part
  number and the supplier URL. Any other combination of an open table
  takes the library's designation pattern with the option values in
  braces (`ISO 4762 M{Size}x{Length}`: a text option's text, a number
  option's number in its unit without the unit, `16`), as BUILD writes
  `{L}`. A closed table refuses a combination that is no row, and a
  command that chooses its options (`configure`, `set_parameter` of an
  option, the cascade) also sets the row's other `parameters`, except
  those the command sets itself.

- **Problems** (`problems` of the queries; `set_configurations` and
  opening a file refuse the table with the first): an option or parameter
  that does not exist, is not a user parameter, or is listed twice; a
  parameter that is both; an option of an open table among `parameters`
  of rows (an open table's rows set options only); a row without a name,
  two rows with the same name, a value for a parameter not in the table, a
  row option value that is not a constant, a closed table's row without a
  value for an option (`A: no value for Size`), two rows of a closed table
  with the same combination (`B: another row has the same Size and
  Length`), a value its parameter refuses (unit, cycle, syntax, a strict
  limit: `A: d = 1 deg: …`), a default that is no row, and the rules'
  problems ([Rules](#rules)).

- **Old tables.** A table with `selectors` (before mitcad#798) opens as a
  closed table: each selector becomes a text parameter of its name (the
  next free name, `Size2`, when a parameter already has it, with a
  warning), each row's `select` becomes its values of those options (as
  texts: `"Size": "'M5'"`), and the new options take the values of the
  row the parameters have (else of the default row). Row names, the
  default, `parameters` and their values stay. An old table without
  selectors (its rows chosen by name) is closed too: a table with
  `parameters` and no `options` is always read as closed. The file is written in the
  new form from then on; `set_configurations` reads the old form the same
  way (the new parameters and the table are one undo step).

### Configurations: options, rows and rules > Allowed values

- `add_parameter` and `set_parameter` take `values` as a list of
  expression texts or numbers (in the parameter's unit); `null` or `[]`
  removes it in `set_parameter`. The `parameters` query's `limits` has
  `values` (as written, or null), `values_value` (evaluated: mm or rad for
  a number, the texts for a text) and `values_text` (`["300 mm", …]`).
  The design file stores `values` with the parameter; undo, copies and
  renames treat it as the other limits; the parameters CSV has a `values`
  column (the list as a JSON array of expression texts, `["300
  mm","500 mm"]`; empty for none).

### Configurations: options, rows and rules > Rules

- **Renames and deletes.** Renaming a parameter rewrites the rules'
  conditions and action expressions and `option` names; a parameter that
  a rule uses cannot be deleted (`parameter Wall is used by the rule
  Thick walls`), nor an option or a row's parameter (`configurations:
  option Color of the table does not exist`, as before mitcad#799). The
  rules are checked first: an option that a rule uses is refused with the
  rule's name. The
  `parameters` query gives each parameter `option` (true for an option of
  the table) and `rules` (the names of the rules that use it).

## Options of inserted components

A library part, a linked design and a BUILD part have options of their
own (mitcad#801; [docs/configurations.md](../../../docs/configurations.md),
"Inserted components", decisions 8 and 11): `parameters`, values of the
source's options (and other user parameters), each an expression of
**this** design's parameters. The model is
`core/model/src/part_options.rs` (the source's rules, the combination,
the choosers' JSON) and `core/model/src/document/component_options.rs`
(the commands).

- **How it is made.** A component inserted with `parameters` (with
  `library` or with `path`, linked; a copy has the design's own
  parameters and is refused) is made by a `derived_part` feature, the
  feature BUILD's parts have: the design keeps the source's design in
  `library_sources` (a linked file's as a source with an empty `library`
  and its `path`), and the part evaluates it in the row `config` (else the
  default row) with the `parameters` at recompute. A change of a parameter
  the values use recomputes that part only; the design needs no library to
  open. The component is linked (read only, `link.feature` is the derived
  part) and has the source's mount frames as joint origins on the part's
  frames (`F7:mount(name)`), so that they follow its options;
  `insert_component` with `parameters: {}` gives a component that can take
  options later. `derived_part.parameters` is the same field: a value may
  be a number (mm or rad), a text (a text option's, `'Black'`) or any
  expression, in the source's parameter's unit.

| Command | Fields | Result |
|---|---|---|
| `insert_component` | `parameters` ({option: expression or number}) beside `path` or `library`; with `path` also `config` (a row; alone it is `parameters: {}`) | as without, plus `moves` and `refused` |
| `set_component_parameters` | `component`, `parameters` ({option: expression or number, or `true`/`false` for 1/0 as in `insert_component`, mitcad#2691; null removes the component's own value, so the row's holds}), `config` (another row to start from; not for a BUILD part, whose row is `build_edit`'s) | `component`, `name`, `part`, `moves`, `refused` and the component's options as `library_parts` gives them; undo step `Change Options of Shelf board` |
| `update_library_parts` | a part with options: its `rev` and `config` as for other parts (parts with and without options are changed apart) | `changes` |
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s | as without |
| `insert_component` | (mitcad#2691) with options, as above | `reused` true: another occurrence of the component of the same source, version and values (bound values compared by expression; with `name`, only one of that name) |
| `set_component_parameters` | (mitcad#2691) `occurrence` (uid, name or path; `component` may then be left out) | that occurrence moves to the component of the new values (one the design has, else a new one) and a component left without occurrences goes: also `occurrence`, `reused`, `removed`. Without it, variants change too |
| `set_occurrence_parameters` | (mitcad#2691) `occurrence`, `parameters` (only the source's `per_occurrence` user parameters; null: the row's value) | as `set_component_parameters` with `occurrence`; the occurrence moves to the variant of those values |
| `set_component_parameters`, `set_occurrence_parameters` | (mitcad#2691) | a name the model gave follows the values (`Cable box 60 (A)` with Width 80: `Cable box 80 (A)`); a name typed stays. In a design not saved yet a linked file is read from the folder its insert's `base` gave |

| Query | Fields | Result |
|---|---|---|
| `configure` | `component` (an inserted component, a BUILD part or a design linked with its components and options) and optional `parameters` (values to try, by option, as `set_component_parameters` takes them) and `config` (a row to try instead of its own, mitcad#2695; an unknown row is refused with the rows) | the `configure` answer (`options`, `row`, `designation_values`, `moves`, `refused`, `problems`) for that component's source with its values, `designation`, `parameters` (its values as written) and `error` (as `library_parts` gives them); its bound options are `driven` and have `bound` true and `parameter` (the expression). The tried constants may move; nothing changes |
| `configure` | `library` (mitcad#2691: as `insert_component`'s) and `values` (to try) | `library_configure`'s answer, read from the library on this computer; nothing changes |
| `configure` | `component` or `library` | also `warnings` (mitcad#2691), as the design's own |
| `form` | (mitcad#2691) `component` (or `occurrence`) | the source's form in the component's values: a bound field is `driven` with `bound` and `parameter`; `parameters`, `config`, `row`, `designation`, `error`, `variants` |
| `form` | (mitcad#2691) `library`, `values` (as `insert_component`'s `parameters`) | the form before it is inserted, with `moves`, `refused`, `library`, `rev`, `component`; nothing changes |
| `parts_list` | (mitcad#2691) | components with options count in one row by source, values (per-occurrence ones left out) and designation |
| `components` | (mitcad#2691) | a component with options whose source keeps values per occurrence: `per_occurrence` ({parameter: text}); one with variants: `variants` (`name`, the Browser entry's; `components`, the family in the design's order) |
| `library_parts`, `parts_list` | | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's) |

**A design with components (mitcad#2695).** A design with components
inserted linked with `parameters` or `config` keeps its components,
joints and motion links and is read in its options; a design without
components is a derived part as above. See [A whole design linked with
its components](commands.md#a-whole-design-linked-with-its-components-mitcad2209),
"Options".

Tests: `core/model-tests/links/src/component_options_tests.rs` (library
parts bound and constant, the cascade's moves, a bound value that breaks
a rule, two components of one source, the parts list's designation, the
`configure` query, a linked design with options) and
`core/model-tests/build-frames/src/options_tests.rs` (a BUILD part's cut
length through `parameters`).

## Configurations and tables

**Option values from a column.** A parameter's `values` limit
([Allowed values](#allowed-values)) can be a table column instead of a
list: `"values": "Screws.Size"` in `add_parameter`, `set_parameter`, the
`parameters` query and the design file (which also reads the list of that
one entry, `["Screws.Size"]`; a column is a whole list, never mixed with
listed values).

**Combinations in a table.** The rule action `in_table` requires the
values of some options to be a row of a table:

- Renaming an option renames its key; renaming the table or a column
  rewrites the action. `rules` of the `parameters` query names the rule
  for each mapped option.

### BUILD: profile assemblies > derived_part

The first body of a placed part's component (named `Part<n>`). To make
it, the model:

1. evaluates the source's design with the configuration row `config`
   (the source's default when left out) and `parameters` set ({the
   source's user parameter: a [value](commands.md#values)}; a cut-to-length part
   always lists its length parameter);

- **Editing.**
  - The component can be activated and given features like any other
    component: a sketch on `F7:part(...)` and a hole, a cut.
  - Paste New copies the derived part with its own `parameters`. Move to
    Component, of its bodies and of its occurrence (another parent), keeps
    it.
  - Convert to Features (`convert_derived_part`, mitcad#1815) replaces it
    with its source's own features, every reference to it rewritten
    ([Convert to Features](#convert-to-features-mitcad1815)).
  - Results are cached by the source's digest, the row, the parameters'
    values and the ends; they are not kept in the result store (the
    source is evaluated again when the design opens).
  - `parameters` take lengths (a number is millimetres). A length outside
    the `build` block's limits is a warning of the feature (the commands
    refuse it).

### BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_place` | `part` (`{"library", "url", "rev", "component", "config"}`, or `{"source": "S1", "config"}` to reuse a source), `at` (below), `rotate` (an angle: 0, 90, 180 or 270 deg on a part's side or end, any angle on a plane or a face, mitcad#2046; a number is radians), `flip` (true: the other end first), `length` (a value, or `{"bind": {"occurrence", "geometry"}, "mode": "face"/"centre"/"through", "add"}`, or to a picked face `{"mode": "to_face", "face": {"occurrence", "geometry"}, "offset"}`, *Length to a face*; left out: the source's default), `mitre` (`{"angle", "cut": "new"/"existing"/"shared"/"none"}`; left out: none, also on a square corner; `shared` on a corner at another angle at offset 0, mitcad#427; every cut keeps the lengths as long points and a shared one makes the outer corners meet, mitcad#443), `tilt` (on a side, mitcad#444: an angle from -80 to 80 deg, positive towards the target's end B; *Tilt*), `parameters` (other source parameters), `name`, `limits` (a part that slides on another, a carriage on its rail, mitcad#2088: `{"min", "max"}`, lengths from the target's end A to the part's frame, each left out or null for its default; refused for another part; *BUILD: drags and travel limits*) | `component`, `occurrence`, `name`, `features` (everything it added), `joint`, `bound`, `adds`, `warnings`, `place` (`side`, `end`, `frame`, `geometry` or `grounded`); undo step `Place <designation>` |
| `build_edit` | `component`, and any of `at.offset`, `at.from` (on a side or a rail, mitcad#417: `a`, `b` or `middle`, on a side `gap`, mitcad#1401; an offset alone is from the part's reference, a `from` alone keeps the part where it is and recomputes its offset; on a plane or a face, mitcad#2046: `at.offset` is off it along its normal as `build_place` takes it, a bound length's ray moving with it, and a `from` is refused), `rotate` (quarter turns on a side or an end, any angle on a plane or a face), `flip` (true or false: which end meets), `length` (a value detaches, a `bind` binds), `ends` (`{"a": {"angle", "tilt"}, "b": ...}`; null squares an end; the length stays the long point, mitcad#443), `tilt` (a part on a side, mitcad#444: its tilt again, its ends recut; 0 squares it), `config`, `parameters`, `machining` (`[{"end": "a"/"b", "hole": {"diameter", "depth", "thread"}}]`: the part's own end machining, not a connector's; it replaces the whole list, an empty list takes it away), `shared_mitre` (`a` or `b`, on its own: the shared miter with the end this end meets, mitcad#1940, *Ends that meet*), `limits` (a part that slides on another, mitcad#2088: its travel limits again, as `build_place` takes them, each left out or null for its default; an offset outside the limits is refused), `joint` (`{"end", "condition", "through"}`, on its own: the condition of the joint an end of a profile along a sketch line is in, mitcad#2200, *Joint conditions*), `grain` (a panel's: `width`, `height` or null, mitcad#2604, commands.md *Panels in the cut list and wood grain*) | `changed` (`offset`, `from`, `rotate`, `flip`, `detached`, `length`, `bound`, `tilt`, `ends`, `config`, `parameters`, `machining`, `limits`, `grain`; a shared miter: `ends`, `length`, `moved`; a joint's condition: `joint`, `along`, `ends`); undo step `Edit <name>`, a shared miter's `Shared miter of <name> and <name>`, a joint's `Joint of <name> and <name>: <condition>`; a part's automatic name follows its new designation in the same step (mitcad#2030, *BUILD: a part's automatic name*) |
| `build_connect` | `junction` (an id from `build_junctions`), `part` (as `build_place`'s), `fasteners` (default true), `machining` (default true), `name` | `component`, `occurrence`, `adds`, `warnings` (a fastener that cannot be read is left out with a warning); undo step `Connect <designation>` |
| `build_panel` | `at` (`{"occurrence", "geometry", "point"}`: a face or a slot frame of one of the frame's profiles), `part`, `thickness` (for a part whose thickness is a parameter), `parameters`, `name` | `component`, `occurrence`, `bound`, `fits` (false, with `reason`, when a fixed-width sheet is too narrow or too wide), `adds` (the clamps of a surface panel); undo step `Place <designation>` |
| `build_remove` | `component` | `removed`: `components` (it and what it `adds`), `features` (its bound lengths, its holes in other parts, and what depends on them), `detached` (the bound lengths of other parts that end on it or start from it, detached first, so those parts keep their lengths) and `freed` (mitcad#1811: the parts placed on it, not grounded, that stay where they are, freed of it: their joint to it goes, they keep their pose as a part placed without a joint, their bound lengths to it become typed lengths as `detached` says); the joints of what goes, also those of a part joined to it from outside (a shaft through its hole), go, and what they placed stays where it is, a move of it on the timeline taken into account; `notices`: one information per freed part in words ("<part> stays where it was, no longer placed on <removed>.", its occurrence its place) and the cut-scope exclusions it dropped (mitcad#1236); the ends of profiles along sketch lines whose joints met a removed one's line are left square, one information each (mitcad#2234, *Joint conditions*); undo step `Remove <name>`, which brings all back |
| `build_upgrade` | | `upgraded` (the connectors and fasteners placed again) and `count`: the slot connectors and their fasteners that the first placing rule placed, placed by the current one (*Where a connector goes*, mitcad#1115), and the fasteners of the current rule held by a mount frame the wrong way round, set right (mitcad#2001); undo step `Place connectors by the current rule`, none when nothing changes. Then fasteners on a face frame whose source now lists hole frames go into the holes (commands.md, *BUILD: a connector's fasteners in its holes*, mitcad#3653; undo step `Put connectors' fasteners in their holes`). The application and `mitcad-cli` run it when they open a design; a refusal leaves the design as loaded, with a warning (mitcad#1151) |

### BUILD: profile assemblies > Joint conditions

How profiles along sketch lines meet (mitcad#2200; code
`core/model-build/src/conditions.rs`), kept with each joint and changed
afterwards in one undo step for both members:

- **Kept**: each end's condition is its edge frame's `start_meets` or
  `end_meets` (*edge_frame*, below): the other member's sketch line and
  both sections across their lines. The edge frame works the end out
  from the lines at every recompute, so an end follows when the member
  it meets moves with its line, and each member keeps following its own
  line (its edge frame's offset, not a detached length). A member edited
  with `build_edit` (any edit but `joint` and `shared_mitre`: `along`,
  `rotate`, `flip`, and a size swap by `config` or `parameters` among
  them) gets its sections kept anew in the joints it is in, the others'
  included, in the edit's undo step (mitcad#2234): a T's stem at the
  near side of a member swapped to a wider size stops at its new near
  side, and one undo takes both back. Editing the derived part with
  `edit_feature` also refreshes the stored sections in the same undo
  step. If an edit elsewhere leaves a stored section out of date,
  `build_end_meets` describes it in `joint.warning` (mitcad#2259).

### BUILD: timber construction > Members along an edge

`build_place` takes `along`: a member laid along a straight edge, lying
on a face beside it (a batten along a plate's edge, flush with it):

- **Editing** (`build_edit`): `along` (`{"occurrence", "edge", "face",
  "inset", "start", "end", "lift"}`, each left out kept) changes the edge
  frame; `lie` turns the member; `config` changes its row. With any of
  them the joint's turn and the shift that keeps the member flush and on
  the face are worked out again for the lie and the row's section, and
  `parameters` and `ends` may come along; one undo step (`Edit <name>`),
  `changed` lists `along`, `lie`, `config`, `parameters`, `ends`. The
  edge, the face and the offsets are checked as when placing. `length`,
  `rotate`, `flip`, `at`, `tilt`, `machining`, `cuts`, `to` and `grade`
  are refused with them (edit them apart); `along` on a member not placed
  along an edge is refused.

## Motion links

| Command | Fields | Result |
|---|---|---|
| `add_motion_link` | `a`, `b` (`joint` by uid or name, `motion`), `coupling` (occurrences of picked geometry by uids or names), `reverse`, `offset`, `as_built` (default: true but for a cam), `name`, `component` | `uid`, `name`, `parameters`, `state`, `solved`; without `offset` and with `as_built`, the offset that keeps the joints where they are at the marker (b's value less what the relation gives for a's); undo step `Add MotionLink1` |

## Mount frames

| Query | Fields | Result |
|---|---|---|
| `mount_frames` | `occurrence` (a path from the active component; empty: its own) | `component`, `frames`: the mount frames at the marker of the component the path ends in and of those placed in it, each `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `height` (when given; the number its value gives now), `feature`, `occurrence` (its path name), `path`, `frame` (`{origin, x_axis, y_axis, z_axis}` in the design) |
| `mount_preview` | `insert_component`'s fields (`link`, `name`, `transform` taken, not used; `parameters` and `config` configure the part as the insert does, so that its frames, their cells and its shape follow the options) | the part's `name` and `frames` (each `frame` in the part's coordinates, in those options); with `mount` what the placement would do: `frame`, `kind`, `joint`, `target` (`occurrence`, `path`, `geometry`, `frame_override` and `name`: side `b`), `at` (where the frame goes, in the design), `placement` (rows, in the active component), `world` (4x4, in the design), `grid` (a foot's: `feature`, `occurrence`, `path`, `pitch`, `cells`, `cell`, `footprint`, `turns`, `covers`: its cells, `height`: the grid's free height (the number its value gives now) or null, `part_height`: how high the part reaches above its foot, its foot's `height` or measured, or null), or `problems` with the refusal (a part too tall for the grid's `height` too); nothing changes |

## Parameter limits

**The `parameters` query.** A parameter with limits also has:

- `limits`: `min`, `max`, `step` (the expressions as written, or null),
  `strict`, and for each of `min`, `max`, `step`: `<limit>_value`
  (evaluated, mm or rad, or null), `<limit>_text` (in the parameter's unit,
  `"300 mm"`) and `<limit>_number` (the number in the parameter's unit);

- `unclamped` (the expression's result before the limits, mm or rad) and
  `unclamped_text`; `value` and `text` are the limited value;

- `limited`: `min`, `max`, `step` or null;

- `limit_message`: what the limit did, in words (`Width is limited to its
  maximum 300 mm (its expression gives 372 mm)`, `Width is rounded to its
  step of 1 mm: 33 mm (its expression gives 33.3 mm)`), or null;

- `limit_references`: the parameters its limits use.

## Parameters as CSV

| | Fields | Result |
|---|---|---|
| query `parameters_csv` | | `csv`: MitCad's table of all parameters, `parameters`: their number |
| query `parameters_csv_preview` | `csv` | what `import_parameters_csv` would do; nothing changes |
| command `import_parameters_csv` | `csv` | what it did, as the preview; one undo step `Import Parameters`, none when nothing changes |

- **MitCad's table**, header
  `name,kind,unit,expression,value,comment,favorite,min,max,step,strict`:
  one row per parameter in creation order, its kind (`user`, `model`,
  `reference`), its unit as the `parameters` query gives it (`""` for
  unitless, `Text` for a [text parameter](#text-parameters), whose value
  column is its text as it is), its expression, its value as a number in its unit (the
  shortest decimal that gives the value back: `12.5`, `90` for
  `90 deg`; the limited value), its comment, `true` or `false` for a
  favourite, and its [limits](#parameter-limits): `min`, `max` and `step`
  as written (`10`, `count * 20 mm`, `0.5 mm`; empty when not set) and
  `true` or `false` for `strict`.

## Text parameters

- **The `parameters` query** gives a text parameter `"unit": "Text"`,
  `"text"` its text and `"value"` 0. The `evaluate` query takes `"kind":
  "text"` (or a text parameter's name as `parameter`) and answers `text`,
  `references` and `expression`, no `value`.

## Copy and paste of sketch geometry

- **Values.** A driving dimension keeps its value (`value`, mm or
  radians) and, when its parameter uses other parameters (or it uses a
  parameter of the design as it is), its `expression` and the
  `parameters` it uses. A paste takes the expression where every one of
  those parameters exists in the target design, else the value, and lists
  the dimension in the answer's `values` with a warning. A text that
  follows a text parameter (mitcad#664) keeps it the same way, else its
  text.

## Redefine Sketch Plane

- The result: `uid`, `name`, `plane`, `plane_link`, `placement` (the
  parameters by name, null without one), `plane_changed`, `label`,
  `parameters` (those made), `warnings` (the sketch's) and `frame` (the
  sketch's frame now, when it evaluated); `failed_features` names the
  later features the move breaks.

## Tables

The other queries:

- `parameters`: each parameter's `table_dependencies`, the columns it
  looks values up in (`["Screws.Size", "Screws.dk"]`).

## Filling a closed table

**Generated rows with columns.** `generate_configuration_rows` takes
`columns`, other columns of the table ([Configurations and
tables](commands-2.md#configurations-and-tables)):

- Each column sets the parameter of its name in every row, from the first
  row of the table with the row's key (a column of the option's kind and
  dimension, or a unitless one read in the parameter's unit, as for the
  key). A parameter that is an option of the table takes it as the
  option's value; any other becomes a parameter column of the table
  (`parameters`), and the table becomes closed. An empty cell takes the
  row's value of that parameter out.

## 3D sketches: `spatial_sketch` and `sketch3d`

**Ids.** Points, curves and texts share one numbering (`p1`, `c3`, `t5`),
relations and dimensions another (`k2`), as in a planar sketch. A command's
result gives the ids it made: `entities` (new points and curves in the
order they were made), `points`, `curves`, `constraints`, `dimensions`,
`parameters` (created for new driving dimensions), `removed` (when anything
was removed), `made` (the main item: the line, arc, circle, spline, point,
relation or dimension) and `status`; take ids from there or from the
query. A point input is `[x, y, z]` (a new point, fixed by nothing: its
coordinates only start the solve) or `"p3"` (an existing point, which joins
the new curve to it); `[x, y]` is refused, as is a curve's id where a point
is wanted.

### 3D sketches: `spatial_sketch` and `sketch3d` > Fillet of 3D sketches

`sketch3d.fillet` rounds the corner between two lines of a 3D sketch that
share an end with a tangent arc of a radius, the bend of a tube route:

| Command | Fields | Result |
|---|---|---|
| `sketch3d.fillet` | `sketch`; `a`, `b` (two lines that share an end: their corner) and/or `points` (corners: points where exactly two ordinary lines end; construction lines are rounded by naming them); `radius` (value: a number, a parameter's name or an expression) | one undo step `Fillet in 3DSketch1` for all the corners; `made` the arcs, `fillets` [{`corner`, `lines` [first, second], `arc`, `center`, `tangent_points` [on the first line, on the second], `corner_lines` (the two construction lines to the corner), `full_lines` (construction lines that took the lines' segment relations)}], `dimension` (the radius dimension), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |

## Copy and paste of 3D sketch geometry

| Command | Fields | Result |
|---|---|---|
| `sketch3d.paste` | `sketch`; `fragment` (a `sketch_fragment` answer's, of a 3D or a planar sketch); `at` [x, y, z] (where the base point goes: where it was for a 3D sketch's copy, the origin for a planar one); `plane` (`xy`, `yz` or `zx`: a planar copy's plane through `at`, `xy` by default) | one undo step `Paste in 3DSketch2`; `made` (new points, curves and texts in the fragment's order), `kept`, `left_out`, `dropped` (linked references left out), `values`, `warnings` (in words), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |

## Convert to Features

**What it makes**, at the part's place in the timeline:

- The source's features copied as Paste New copies them (new uids,
  the source's names; the sketches keep their curve ids), evaluated with the
  part's row: the section sketch and its extrusion. The part's
  `parameters` stand for the source's parameters of the same names: the
  extrusion's distance is the very parameter the part's length was (a
  parameter a [`bound_length`](commands-2.md#bound_length) drives keeps driving it).
  A copied feature's own parameter whose expression only names one of
  the part's own parameters gives its slot to that parameter; the part's
  other own parameters go to the first new feature that uses them. The
  row's other parameters come along as user parameters, as Paste New
  brings a design's.

## Point coordinates as expressions

- **Result:** as other edits (the new dimensions in `dimensions`, new
  parameters in `parameters`, the origin point among `entities` when it
  was made), and `coordinates`, each coordinate's dimension and the
  parameter it uses: `[{"point": "p5", "axis": "x", "dimension": "k7",
  "expression": "w", "parameter": "w"}]`.

## Point coordinates as expressions in 3D sketches

- **Result:** as other edits (the dimensions in `dimensions`, new
  parameters in `parameters`, the origin point among `entities` when it
  was made), and, when a coordinate was written as an expression,
  `inputs` (the point at each point input; `null` where none, a spline's
  `points` as a list) and `coordinates` (`[{"point": "p2", "axis": "x",
  "dimension": "k3", "expression": "w", "parameter": "w"}]`). A command
  with numbers only answers as before.

## BUILD: a part's automatic name

A placed BUILD part is named after its designation (`Profile 30x30 B8
L=1000`, the library's pattern with the part's values; a second part of
the same designation `… L=1000 (1)`, as a free component name). The name
follows the designation while it is automatic:

- **When:** every command whose step changes what a part's designation is
  made of: a typed length (`build_edit`'s `length`, Derived Component's
  Length, Press Pull's Edit Instead on its free end), a bound length that
  follows its face (the face's part edited), an along-edge member's edge or
  offsets (or the face it lies on moving), a length formula's parameters
  (`set_parameter`), a row or the options (`build_edit`'s `config`,
  `parameters`). The part takes the new designation, made unique among the
  components (when two parts trade designations in one step, each takes
  the plain name the other leaves).

## Linked parts of a design

- **Refused:** `parts` with `"link": false` (a copy takes the whole design),
  with `library`; no part at all (with `config` or `parameters` the parts
  are read in a preset or options:
  [Chosen parts in a preset](commands.md#chosen-parts-of-a-design-linked-in-a-preset-mitcad3958)); an occurrence the design does not have; a body uid that is
  not a body of the design's root.
