{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "joints",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/joints.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/joints.json)

Joints \> Commands and queries

## Native reference text

Joints > Commands and queries

| Query | Fields | Result |
|---|---|---|
| `joints` | | `joints`: every joint and as-built joint in timeline order: `uid`, `name`, `type`, `kind`, `slide_axis` (sliders), `component`, `a` and `b` {`occurrence` (path name), `path` (uids)}, `motions`, `limits` (per motion `min`, `max`, `rest` as values), `position` (per driven motion its value), `status` and `error` (the feature's), `state` (`placed`, `satisfied`, or the status: `failed`, `suppressed`, `rolled_back`), `solved` (it holds at the marker), `message` (why not), `moved` (occurrences placed), `values` (per free motion, at the marker; null when the joint does not hold there), `within_limits`, `beyond_limits`, `frames` {`a`, `b`: `origin`, `x_axis`, `y_axis`, `z_axis` in the joint's component, at the marker; an as-built joint's motion frame as each side carries it}; `rigid_groups`: `uid`, `name`, `component`, `occurrences` (each member's occurrence, the last of its path), `paths` (the members' paths from the component, mitcad#4009), `names`, `active`, `status`, `error`; `dof`: per component with joint features, `component`, `total`, `overconstrained`, `redundant` and `conflicting` (joint uids), `units` (`occurrences` moving as one, `names`, `grounded`, `dof`, `mobile`, `joints`, `under` inside a flexible occurrence); `flexible` ([Flexible subassemblies](#flexible-subassemblies-mitcad1793)) |

Assembly constraints

| Query | Fields | Result |
|---|---|---|
| `joints` | | also `constraints`: every constraint set in timeline order: `uid`, `name`, `type`, `component`, `rows` (`row` from 1, `type`, `a` and `b` {`occurrence`, `path`}, `holds` at the marker, `value` of a row with limits, `moved_off_by`: the uid of the later feature that moved a row that held off it, [Constraint rows a later Move moves off](#constraint-rows-a-later-move-moves-off-mitcad3727)), `status`, `error`, `state` (`placed`, `satisfied`, or the status), `moved`, `solved` (every row holds) |

Motion links

| Query | Fields | Result |
|---|---|---|
| `joints` | | also `links`: per link `uid`, `name`, `component`, `coupling`, `a` and `b` (`joint`, `name`, `motion`), `reverse`, `status`, `error`, `state` (`placed`, `satisfied`, `failed`, `suppressed`), `solved` (b follows a at the marker), `ratio` (a linear coupling's b per a), `offset`, `values` (`a`, `b` at the marker), `moved` |

### Joints > Flexible subassemblies

- **Units inside it.** In the parent's solve, an occurrence placed in a
  flexible occurrence's component (with those the component's rigid
  groups join to it) is a unit of its own when a joint of the component
  in effect has a side on it, and it is not grounded there; the rest
  stays with the flexible occurrence. So a joint of the parent whose path
  goes through the flexible occurrence to such an occurrence
  (`Hinge:1/Arm:1`) moves that occurrence inside it, not the whole
  subassembly, while the component's joints hold; parent joints, constraint
  sets and motion links reach into it alike. The parent's degrees of
  freedom (`joints` query, `dof`) list these units with `under`, the
  flexible occurrence (nested, also `within`: the chain of uids, outermost
  first); the flexible occurrence's own unit does not count its
  component's joints as its own.

- The `joints` query also has `flexible`: per flexible occurrence its
  `occurrence`, `name`, `component`, `parent` and `values` (per joint
  uid of its component, at the marker), and `dof` lists the parents of
  flexible occurrences.

### Joints > What each side is on

The `joints` query says what each side of a joint is built on
(mitcad#523), so that the application can highlight it (app/COMMANDS.md,
"Joints", *Joint highlight*) without reading the definitions:

- A `joint`'s `a` and `b`, and each constraint row's `a`, `b` (and `a2`,
  `b2` when given), have besides `occurrence` and `path`: `geometry`, the
  reference as the definition stores it (`{"body", "face"}`, `"F9"`,
  `"xy"`, `{"point": [x, y, z]}`, `{"mount": "F7:mount(end_a)"}`, …);
  `on`, what it is: `face`, `edge`, `vertex`, `body`, `sketch_curve`,
  `sketch_point`, `origin` (an origin plane, axis or the origin),
  `construction` (a construction plane, axis or point), `joint_origin`,
  `fixed` (a fixed plane, axis or point: in no geometry) or `mount` (a
  derived part's mount frame, BUILD); `frame_override` when the side has
  one, as the definition has it; and `component`, the component the path
  ends in (the feature's own for an empty path; left out when the path
  leads nowhere).

- An `as_built_joint`'s `a` and `b` have `on` `occurrence` and their
  `component`; its motion origin, when it has one, is `origin`, a side as
  above.

```json
{"name": "Joint1", "kind": "revolute", "component": "C0",
 "a": {"occurrence": "Pin:1", "path": ["O2"], "component": "C2", "on": "face",
       "geometry": {"body": "F4.b0", "face": "F4:start(r{…})"}},
 "b": {"occurrence": "Plate:1", "path": ["O1"], "component": "C1", "on": "face",
       "geometry": {"body": "F2.b0", "face": "F2:end(r{…})"},
       "frame_override": {"origin": [5, 5, 10]}},
 "frames": {"a": {"origin": [20, 20, 10], …}, "b": {…}}}
```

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

## URDF

**Result:** `path`, `format` (`urdf`), `folder`, `package`, `urdf` (the
file), `links`, `joints` (names, in the file's order), `meshes` (file
names), `bodies` (uids written), `skipped`, `left_out` (`joint`, `name`)
and `warnings` (in words).

## Gear Drive

| Command | Fields | Result |
|---|---|---|
| `add_gear_drive` | `drive` (above), `name` (the drive's component; after its type without it, `Planetary Drive`, `Gear Train`, `Rack and Pinion`, `Bevel Pair`, `Worm Drive`, `Crown Drive`), `transform` (its placement in the active component, as `create_component`'s) | `component`, `occurrence`, `name`, `feature` (the first gear), `members` (`name`, `component`, `occurrence`, `feature`), `joints` and `links` (`name`, `uid`), `input` (the joint to drive: the sun's with the ring fixed or the carrier fixed, the ring's with the sun fixed, the first shaft's, the pinion's, the first bevel gear's, the worm's, a crown drive's pinion's), `contact_set`, `made`, `values` (as `gear_drive_values`); one undo step `Add Gear Drive` |
| `edit_gear_drive` | `component` (the drive's component or one of its members, uid or name), `drive` | as `add_gear_drive`; one undo step `Edit Gear Drive` |

## Joints: return to the rest value on release

- `joint_drag` (the preview while the pointer moves) is unchanged: the
  motion follows the drag within its limits. The `joints` query's
  `limits` give `"return_on_release": true` for such a motion.

## Joints inside a library design

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A whole design linked with
its components](#a-whole-design-linked-with-its-components-mitcad2209),
extended to library parts:

- **Script-built designs.** A library's generator makes such a design
  with commands alone, in a script (`run_script`, `mitcad-cli run`):
  `create_component` for each part (with its `transform`), the part's
  features while it is active, `activate_component` of `C0`,
  `ground_occurrence`, and `add_joint` with its `kind`, origins on the
  parts (`{"occurrence": "Lid:1", "geometry": {"point": [0, 0, 0]}}`) and
  `limits`; an `expect` of the `joints` query checks that it holds.

## Casework

| Command | Fields | Result |
| --- | --- | --- |
| `add_casework` | `type` (`cabinet`, `box` or `drawer`), `width`, `depth`, `height` (outside; along x, y front to back, z), `thickness` (the panels'; default 18 mm a cabinet's, 10 mm a box's, 12 mm a drawer's), `joint_depth` (the dados', rabbets' and grooves'; default a third of the thickness), `name` (its component's; default `Cabinet`, `Box` or `Drawer`, made free with ` (2)`), `component` (default true: in a component of its own, placed in the active one; false: in the active component), `material` (every panel's, as `set_body_material` takes it: `plywood_birch`, `wood_oak`, `mdf_raw`, ...), and the type's fields below; each size a number in mm or an expression | `type`, `component`, `occurrence` (null without a component of its own), `name`, `group`, `parameters` (field: the parameter's name), `panels` (`[{name, feature, body}]`), `joints` (`[{feature, kind, panel, into}]`), `grooves` (`[{feature, name}]`), `pins` (a cabinet's shelf-pin pattern), `slides` (a drawer's slide planes), `features` (every feature made, in order); undo step `Casework Cabinet` (`Box`, `Drawer`) |

## A joint origin on a point aimed along a direction

A joint's origin on a point (a vertex, a sketch point, a construction
point, the origin point or a fixed point) resolves to the point with its
component's axes ([Kinds and frames](#kinds-and-frames)). Its `direction`
turns that frame (GitHub mitcad/Mitcad#1044: aiming a corner along one of
its edges without a joint origin feature in the part):

- `add_joint` and `add_as_built_joint` take `direction` in an origin; the
  `joint_frame` query takes `direction` beside `geometry`, so that a
  panel shows the turned frame before the joint exists; the `joints`
  query lists each side's `direction`.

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

- `position` names a Position by its name, else by its id. Each command's
  answer is the Position: `id`, `name`, `joints` (`joint`, its `name`,
  `motion`, `value`), `parameters` (`name`, `value` or `text`) and
  `users`. The `assembly_positions` query lists them all as
  `{"positions": […]}`.

- File: `assembly_positions` (`id`, `name`, `joints`: `{"joint",
  "motion", "value"}`, `parameters`: `{"name", "value"}` or `{"name",
  "text"}`), left out without Positions.

## Constraint rows a later Move moves off

A constraint set places the occurrences where it is in the timeline. A
feature after it that places them again, a `move_occurrence` or a
`capture_position` (with the occurrences rigid groups take along), is not
followed by it: the feature keeps its effect and nothing is moved back.
The recompute checks, after each such feature, the rows in effect that it
moves a side of (an occurrence on a row's path past the part its two
paths share, at any depth: a Move inside a sub-assembly moves the
occurrence there, for every placement of that sub-assembly). A row that
held where its set is and no longer holds where the feature leaves the
occurrences is recorded with that feature, the first after which it did
not hold; a later feature after which it holds again takes the record
away. At the marker, each recorded row that does not hold:

- is marked in the `joints` query's `constraints`: its row's `holds` is
  false, as before, and `moved_off_by` is the feature's uid;

## Positions with flexible occurrences

- `capture_assembly_position` (and `recapture_assembly_position`) take,
  beside the joints' own values, per flexible occurrence each free motion
  of the joints that move inside it (its component's, and those of
  flexible occurrences nested in it) at its value there, as the `joints`
  query's `flexible` lists them; but a motion that a motion link couples
  to a joint outside the occurrence (the design's own joint, or one of
  another flexible occurrence kept already), a motion coupled inside the
  occurrence to one kept already, and a motion driven by an expression of
  other parameters that the occurrence keeps no value of its own for:
  those follow.

- Such a value is a `joints` entry with `occurrence` (the flexible
  occurrence's uid) and, in the answers and the `assembly_positions`
  query, `occurrence_name` (`Hinge:1`). In the file: `{"joint", "motion",
  "value", "occurrence"}`; files without it read as before.

## An as-built slider along a picked line

- `add_as_built_joint` takes `slide_direction` (occurrence by uids or
  names) and `slide_reverse`; the `joints` query gives an as-built
  joint's `slide_direction` (as `origin` is given: `occurrence`, `path`,
  `geometry`, `on`, `component`) and `slide_reverse`; its `frames` are the
  turned ones.

## Rigid groups on the parts of Flexible placements

Paths follow the design as joints' do: Make Unique of a placement the
chain goes through (`follow_copy`), remapped occurrences, linked trees;
Move to Component carries the group with the placement its members go
through. The `joints` query's `rigid_groups` give `occurrences` (each
member's last occurrence), `paths` (the members' paths) and `names`;
`active` is true while the group is in effect
(`Document::rigid_group_in_effect`).

## Rigid groups across levels

**Recompute** (`joints::apply`, `hold_levels`): each level joins its
members as one unit as before (those placed in the component in
`JointsState::groups`, the parts of each Flexible placement in
`flex_groups` under its chain). The first member of each later level is
then held to the group's first member where the group recorded it
(`relative`, mitcad#2946; without it, where it is at the group's point of
the timeline): a rigid relation without motions, kept in
`JointsState::active` under the group's uid as a rigid joint's. So the
solver joins the levels' units: a joint of the root that moves the
bracket moves Base inside Switch:1 with it, for that placement alone, and
one that moves Base moves the bracket; the DOF report lists the group on
both units (`joints`); a drag of either takes the other along; the
`joints` query's `rigid_groups` give the members' `paths` and `active`.
The relations are brought into the solves of the parents of the
component's own Flexible placements as a joint is (`flex_into_parents`).
Members the features before the group moved apart go back where it
recorded them first (`hold_group`), as for any group. A level whose chain
has a rigid placement makes the group join nothing, with the warning of
mitcad#4009. A drag keeps nothing for these relations (they have no
motions and are no joint feature). Other placements of the linked design
and its file do not change.

### BUILD: profile assemblies > Along sketch lines

- `build_preview` with `lines` answers the first member's preview with
  `lines`: `{"count", "frames", "lengths", "joints"}` (each member's end A
  frame and length, the corners square; `joints` each joint as `corners`
  treats it: `at`, `kind` (`L`, `T` or `three`), `condition`, `members`
  and `through`, the member that runs through, each an index in the
  lines' order, or null); its shape (`analysis_shape`) is every member's.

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

## BUILD: drags and travel limits

- The `joints` query's degrees-of-freedom units and `joint_dof` carry the
  refusal as `held` (the application's drag hint shows it before a drag
  starts).
