{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "joints",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/joints.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/joints.json)

Joints \> Joint commands and queries

## Native reference text

Joints > Joint commands and queries

| Query | Fields | Result |
|---|---|---|
| `joints` | `dof` (default true; false leaves the degrees of freedom out, for a caller that only wants the joints and their motions) | `joints`: every joint and as-built joint in timeline order: `uid`, `name`, `type`, `kind`, `slide_axis` (sliders), `component`, `a` and `b` (`occurrence` (path name), `path` (uids) and what the side is on: [What each side of a joint is on](#what-each-side-of-a-joint-is-on)), an as-built joint's `origin`, `slide_direction` (as `origin` is given) and `slide_reverse`, `motions`, `limits` (per motion `min`, `max`, `rest` as values, `"return_on_release": true` for such a motion), `position` (per driven motion its value), `status` and `error` (the feature's), `level` and `notices`, `state` (`placed`, `satisfied`, or the status: `failed`, `suppressed`, `rolled_back`), `solved` (it holds at the marker), `message` (when it does not: `the joint does not hold at the marker: a later feature moved a side`), `moved` (occurrences placed), `values` (per free motion, at the marker; null when the joint does not hold there), `within_limits`, `beyond_limits` (the motions past their limits), `frames` {`a`, `b`: `origin`, `x_axis`, `y_axis`, `z_axis` in the joint's component, at the marker; an as-built joint's motion frame as each side carries it, turned along its `slide_direction`}, `offset_from` (per offset measured from faces, `a` and `b` as the sides are listed) and `offsets` (`x_offset`, `y_offset`, `offset`: the plain offsets along the joint's axes the joint is placed with, what its offsets and their references give; [Offsets measured from faces](#offsets-measured-from-faces)), `threads` (of two threaded ends; [Gap: joints of threaded ends](#gap-joints-of-threaded-ends)); `rigid_groups`: `uid`, `name`, `component`, `occurrences` (each member's occurrence, the last of its path), `paths` (the members' paths from the component), `names`, `active`, `status`, `error`, `level`, `notices` ([Rigid groups](#rigid-groups)); `constraints`: every constraint set in timeline order: `uid`, `name`, `type`, `component`, `rows` (`row` from 1, `type`, `a` and `b` (and `a2`, `b2` when given) as a joint's sides, `holds` at the marker, `value` of a row with limits, `moved_off_by`: the uid of the later feature that moved a row that held off it, [Constraint rows a later Move moves off](#constraint-rows-moved-off-later)), `status`, `error`, `state` (`placed`, `satisfied`, or the status), `moved`, `solved` (every row holds) ([Assembly constraints](#assembly-constraints)); `links`: per motion link `uid`, `name`, `type`, `component`, `coupling`, `a` and `b` (`joint`, `name`, `motion`; `occurrence` and `occurrence_name` for a joint inside a flexible occurrence), `reverse`, `status`, `error`, `state` (`placed`, `satisfied`, `failed`, `suppressed`), `solved` (b follows a at the marker), `ratio` (a linear coupling's b per a), `offset`, `values` (`a`, `b` at the marker), `moved` ([Motion links](#motion-links)); `dof` (left out with `"dof": false`): per component with joint features (and each parent of a flexible occurrence), `component`, `total`, `overconstrained`, `redundant` and `conflicting` (joint uids), `units` (`occurrences` moving as one, `names`, `grounded`, `dof`, `mobile`, `joints`, `held` (why a part BUILD placed does not drag, in words), `under` (the flexible occurrence it lies in) and `within` (nested: the chain of flexible occurrences' uids, outermost first)); `flexible`: per flexible occurrence `occurrence`, `name`, `component`, `parent`, `values` (its own values of its component's joints at the marker, per joint uid) ([Flexible subassemblies](#flexible-subassemblies)) |

## Notices

- **Features.** The `timeline` and `feature` queries, and the `joints`
  query's joints, links, constraint sets and rigid groups, give a
  feature's `level` (null when it has nothing to say) and its `notices`
  (when any), from one function (`feature_level`, `feature_notices`):
  failed an error (its error), built with warnings a warning (one notice
  per warning; one for the references of a kind a change in one sketch
  renamed), built with infos information (one notice per info), an
  import note information, then its remarks information
  (listed in its `remarks` too, and not counted in its
  `level`, so a feature with remarks alone has a null level). An import
  note or infos alone do not make the status `warning`: the feature is
  `ok` with the `info` level. `error` carries only a failure, never the
  warnings or the import note.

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

## Separating a joint

Where the ends of two or more curves are one point (a `coincident`
between two curve ends merged them, a curve was drawn from another's end,
`sketch.extend`, `sketch.trim` or `sketch.break` joined them), the curves
share that point, and nothing but undo would part them.
`sketch.separate_point` parts them again:

- **The joints.** The `sketch` query lists `joints`: each point where the
  ends of two or more curves meet that `sketch.separate_point` separates,
  `{point, curves}` with the curves in the sketch's order (not the points
  of projected geometry, offsets, patterns or blocks, and not the axes'
  origin alone). Sketch mode draws the Coincident symbol at each; its
  selection item is `joint:<point>`, and Delete (the key or the context
  menu) sends `sketch.separate_point`. Separate ends that a `coincident`
  holds show that constraint's own symbol, whose Delete removes it.

Code: `core/sketch/src/separate.rs` (`SketchEdit::separate_point`,
`joints`), `core/sketch/src/modify/breaks.rs`
(`SketchEdit::break_or_separate`), `app/sketch/SketchOverlay.cpp`
(`glyphEntries`), `app/sketch/SketchController.cpp` (`deleteSelection`).
Tests: `core/sketch/src/separate_point_5551_tests.rs` (a merged joint of
two lines separated and one line dragged away alone; Split at Point at
the merged joint by its place and by its point; three curves at one
point; only the curves named; a joint with a dimension and a tangent, the
tangent staying or going with the freed line; separate ends held by a
`coincident`, by `separate_point` and by Split at Point; a free end
refused; the axes keep the origin), `tools/cli/tests/sketch_separate_point.json`
(`cli.sketch_separate_point`: the joint listed, separated, undone, split
at, refused at a free end) and the UI test
`tools/ui-sketch-separate-joint-test.sh` (two lines
joined with Coincident, the joint's symbol deleted and one line
dragged away alone, the same with Split at Point).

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

#### Wing edges, skins, joints > More findings

`wing_structure_info` then also has `edges`, `skins`, `joints` and `controls`,
each entry with its `members`: `key`, `name`, `body`, `uid`, `mirrored`,
`material`, `stock`, and `outline`, `axis` or `hinge_line`. A rib has `stock`,
and `lightening` (`id`, `width`, `height`, `outline`) when it has such
openings; a finding has `parts`, the ids of the edge stock, skins, openings,
joints and control surfaces it is about, when there are some. `stock` is what a
part is made from: `form` (`sheet`, `bar`, `rod`, `tube`, `rectangular_tube`,
`block`, `shell`, `hardware`), its sizes, `length`, `end_angles` (radians, from
square), `grain` and `flat`. A refusal names what it is about in `parts`.

## Gear Drive

| Command | Fields | Result |
|---|---|---|
| `add_gear_drive` | `drive` (above), `name` (the drive's component; after its type without it, `Planetary Drive`, `Gear Train`, `Rack and Pinion`, `Bevel Pair`, `Worm Drive`, `Crown Drive`), `transform` (its placement in the active component, as `create_component`'s) | `component`, `occurrence`, `name`, `feature` (the first gear), `members` (`name`, `component`, `occurrence`, `feature`), `joints` and `links` (`name`, `uid`), `input` (the joint to drive: the sun's with the ring fixed or the carrier fixed, the ring's with the sun fixed, the first shaft's, the pinion's, the first bevel gear's, the worm's, a crown drive's pinion's), `contact_set`, `made`, `values` (as `gear_drive_values`), `housing` with a housing ([Housing](#housing)); one undo step `Add Gear Drive` |
| `edit_gear_drive` | `component` (the drive's component or one of its members, uid or name), `drive` | as `add_gear_drive`; one undo step `Edit Gear Drive` ([Edit in place](#edit-in-place)) |

#### Joints > Joint origins > Origins on a point aimed along a direction

A joint's origin on a point (a vertex, a sketch point, a construction
point, the origin point or a fixed point) resolves to the point with its
component's axes. Its `direction` turns that frame, so that a corner is
aimed along one of its edges without a joint origin feature in the part:

- `add_joint` and `add_as_built_joint` take `direction` in an origin; the
  `joint_frame` query takes `direction` beside `geometry`, so that a panel
  shows the turned frame before the joint exists; the `joints` query lists
  each side's `direction`.

#### Joints > Joint commands and queries > What each side of a joint is on

The `joints` query says what each side of a joint is built on, so that
the application can highlight it (app/COMMANDS.md, "Joints", *Joint
highlight*) without reading the definitions:

- A `joint`'s `a` and `b`, and each constraint row's `a`, `b` (and `a2`,
  `b2` when given), have besides `occurrence` and `path`: `geometry`, the
  reference as the definition stores it (`{"body", "face"}`, `"F9"`,
  `"xy"`, `{"point": [x, y, z]}`, `{"mount": "F7:mount(end_a)"}`, …);
  `on`, what it is: `face`, `edge`, `vertex`, `body`, `sketch_curve`,
  `sketch_point`, `origin` (an origin plane, axis or the origin),
  `construction` (a construction plane, axis or point), `joint_origin`,
  `fixed` (a fixed plane, axis or point: in no geometry) or `mount` (a
  derived part's mount frame, BUILD); `direction` and `frame_override`
  when the side has them, as the definition has them; and `component`,
  the component the path ends in (the feature's own for an empty path;
  left out when the path leads nowhere).

- An `as_built_joint`'s `a` and `b` have `on` `occurrence` and their
  `component`; its motion origin, when it has one, is `origin`, and its
  slider's line `slide_direction`, each a side as above.

```json
{"name": "Joint1", "kind": "revolute", "component": "C0",
 "a": {"occurrence": "Pin:1", "path": ["O2"], "component": "C2", "on": "face",
       "geometry": {"body": "F4.b0", "face": "F4:start(r{…})"}},
 "b": {"occurrence": "Plate:1", "path": ["O1"], "component": "C1", "on": "face",
       "geometry": {"body": "F2.b0", "face": "F2:end(r{…})"},
       "frame_override": {"origin": [5, 5, 10]}},
 "frames": {"a": {"origin": [20, 20, 10], …}, "b": {…}}}
```

#### Joints > Joint drags > Return to the rest value on release

- `joint_drag` (the preview while the pointer moves): the motion follows
  the drag within its limits. The `joints` query's `limits` give
  `"return_on_release": true` for such a motion.

### Joints > Joints drawn in the view

- `set_folder_visible` takes `joints`: the component's Joints folder,
  `Show Joints`, `Hide Joints`. Unlike the other folders it is hidden
  until its eye shows it, so a design file without the folder's state
  draws no joint.

### Joints > Joints in library designs

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A design linked with its
components](linked-designs.md#a-design-linked-with-its-components),
for library parts:

- **Script-built designs.** A library's generator makes such a design
  with commands alone, in a script (`run_script`, `mitcad-cli run`):
  `create_component` for each part (with its `transform`), the part's
  features while it is active, `activate_component` of `C0`,
  `ground_occurrence`, and `add_joint` with its `kind`, origins on the
  parts (`{"occurrence": "Lid:1", "geometry": {"point": [0, 0, 0]}}`) and
  `limits`; an `expect` of the `joints` query checks that it holds.

### Assembly constraints > How constraint sets recompute

- **When a row holds.** A constraint row holds, also at the marker and
  for later solves, within 1e-6 of the size of the largest converged
  solve that placed it (where its rows were before that solve; the
  diagonal of the box of their frames), as well as within 1e-6 of its
  own frames' scale (`check_within`; `ActiveJoint::agreed`,
  `JointsState::solved_size`). The joint solver takes redundant rows that
  agree within 1e-6 of its size as holding ([Redundant rows that nearly
  agree](../../../solver/README.md)) and leaves them as far apart as they
  agree, so rows a solve leaves within its tolerance hold right after it
  and later solves do not take them as rows to bring back on. The
  `joints` query's `constraints` rows and their `holds` follow this
  check.

### Assembly constraints > Constraint rows moved off later

A constraint set places the occurrences where it is in the timeline. A
feature after it that places them again, a `move_occurrence` or a
`capture_position` (with the occurrences rigid groups take along), is not
followed by it: the feature keeps its effect and nothing is moved back.
The recompute checks, after each such feature, the rows in effect that it
moves a side of (an occurrence on a row's path past the part its two
paths share, at any depth: a Move inside a sub-assembly moves the
occurrence there, for every placement of that sub-assembly). A row that
held where its set is and does not hold where the feature leaves the
occurrences is recorded with that feature, the first after which it did
not hold; a later feature after which it holds again takes the record
away. At the marker, each recorded row that does not hold:

- is marked in the `joints` query's `constraints`: its row's `holds` is
  false and `moved_off_by` is the feature's uid;

### Assembly constraints > Constraint set commands and queries

- The `joints` query ([Commands and queries](#joint-commands-and-queries)) has
  `constraints`: every constraint set in timeline order: `uid`, `name`,
  `type`, `component`, `rows` (`row` from 1, `type`, `a` and `b`
  {`occurrence`, `path`} (and `a2`, `b2` when the row has them), `holds`
  at the marker, `value` of a row with limits, `moved_off_by`: the uid of
  the later feature that moved a row that held off it, [Constraint rows
  moved off later](#constraint-rows-moved-off-later)),
  `status`, `error`, `state` (`placed`, `satisfied`, or the status),
  `moved`, `solved` (every row holds).

### Rigid groups > Rigid group command

- The `joints` query ([Commands and queries](#joint-commands-and-queries)) has
  `rigid_groups`: `uid`, `name`, `component`, `occurrences` (each
  member's occurrence, the last of its path), `paths` (the members'
  paths from the component), `names`, `active` (true while the group is
  in effect, `Document::rigid_group_in_effect`), `status`, `error`.

### Rigid groups > Rigid groups across levels

- **Recompute** (`joints::apply`, `hold_levels`). Each level joins its
  members as one unit (those placed in the component in
  `JointsState::groups`, the parts of each Flexible placement in
  `flex_groups` under its chain). The first member of each later level is
  then held to the group's first member where the group recorded it
  (`relative`; without it, where it is at the group's point of the
  timeline): a rigid relation without motions, kept in
  `JointsState::active` under the group's uid as a rigid joint's. So the
  solver joins the levels' units: a joint of the root that moves the
  bracket moves Base inside Switch:1 with it, for that placement alone,
  and one that moves Base moves the bracket; the degrees of freedom list
  the group on both units (`joints`); a drag of either takes the other
  along; the `joints` query's `rigid_groups` give the members' `paths`
  and `active`. The relations are brought into the solves of the parents
  of the component's own Flexible placements as a joint is
  (`flex_into_parents`). Members the features before the group moved
  apart go back where it recorded them first (`hold_group`), as for any
  group. A level whose chain has a rigid placement makes the group join
  nothing, with the warning above. A drag keeps nothing for these
  relations (they have no motions and are no joint feature). Other
  placements of the linked design and its file do not change.

### Flexible subassemblies > A flexible occurrence's joints in the solve

- **Units inside it.** In the parent's solve, an occurrence placed in a
  flexible occurrence's component (with those the component's rigid
  groups join to it) is a unit of its own when a joint of the component
  in effect has a side on it, and it is not grounded there; the rest
  stays with the flexible occurrence. So a joint of the parent whose path
  goes through the flexible occurrence to such an occurrence
  (`Hinge:1/Arm:1`) moves that occurrence inside it, not the whole
  subassembly, while the component's joints hold; parent joints,
  constraint sets and motion links reach into it alike. The parent's
  degrees of freedom (`joints` query, `dof`) list these units with
  `under`, the flexible occurrence (nested, also `within`: the chain of
  uids, outermost first); the flexible occurrence's own unit does not
  count its component's joints as its own. Only top-level units that are
  not flexible occurrences are left out of a solve as hanging on the rest
  ([What recompute does](#what-recompute-does)).

### Flexible subassemblies > Places inside a flexible occurrence

- The `joints` query ([Commands and queries](#joint-commands-and-queries)) has
  `flexible`: per flexible occurrence its `occurrence`, `name`,
  `component`, `parent` and `values` (per joint uid of its component, at
  the marker), and `dof` lists the parents of flexible occurrences.

### Assembly poses and positions > Positions of an assembly

- **The Position in an answer:** `id`, `name`, `joints` (each `joint`
  (uid), its `name`, `motion`, `value`; `occurrence` and
  `occurrence_name` for a [flexible occurrence's own value](#positions-with-flexible-occurrences)),
  `parameters` (`name`, `value` or `text`) and `users` (the sketches that
  use it).

- **File:** `assembly_positions` (`id`, `name`, `joints`: `{"joint",
  "motion", "value"}`, `parameters`: `{"name", "value"}` or `{"name",
  "text"}`), left out without Positions.

#### Assembly poses and positions > Positions of an assembly > Positions with flexible occurrences

- **Captured:** `capture_assembly_position` and
  `recapture_assembly_position` take, beside the joints' own values, per
  flexible occurrence each free motion of the joints that move inside it
  (its component's, and those of flexible occurrences nested in it) at
  its value there, as the `joints` query's `flexible` lists them; but a
  motion that a motion link couples to a joint outside the occurrence
  (the design's own joint, or one of another flexible occurrence kept
  already), a motion coupled inside the occurrence to one kept already,
  and a motion driven by an expression of other parameters that the
  occurrence keeps no value of its own for: those follow.

- **Kept as:** a `joints` entry with `occurrence` (the flexible
  occurrence's uid) and, in the answers and the `assembly_positions`
  query, `occurrence_name` (`Hinge:1`). In the file: `{"joint", "motion",
  "value", "occurrence"}`; an entry without `occurrence` is a joint's
  own value.

### Motion studies and contact sets > Motion previews

Previews (`preview`, changing nothing but the preview; the report has the
preview's `placements` and `values`, `fraction`, `contact`):

- The same with `"as_command": true` and no `from`: the drive as the
  `drive_joint` command keeps it (Drive Joint's panel), from where the
  joint is, refused where the command is and with the command's
  `warnings` only. The report has the joint's `values`, its `frames`
  (as the `joints` query) and the `contact` that stopped it.

### Motion links > Motion link commands and queries

- **The links in the `joints` query:** the [`joints`](#joints) query
  also gives `links`: per link `uid`, `name`, `component`, `coupling`,
  `a` and `b` (`joint`, `name`, `motion`), `reverse`, `status`, `error`,
  `state` (`placed`, `satisfied`, `failed`, `suppressed`), `solved` (b
  follows a at the marker), `ratio` (a linear coupling's b per a),
  `offset`, `values` (`a`, `b` at the marker), `moved`.

## Movement levels of components

How kept changes may move components is limited from two sides: the
design policy's **`movement`** of the component that holds the moved
occurrence ([Design policy](core.md#design-policy)), and the window's
level that the application gives the document. Both take three values,
strictest last:

| Policy `movement` | Window level | What is kept |
|---|---|---|
| `free` (the default) | `full` | every move |
| `joints` | `joints` | moves along joints, assembly constraints and rigid groups |
| `play` | `play` | no move of a component at all |

**The policy's setting.** `movement` is a string beside the nine
booleans (`set_policy`, `create_component`'s `policy`, own presets, a
project's design policy): `{"movement": "joints"}`; `full` is read as
`free`, anything else is refused ("`movement` must be free, joints or
play"). A policy's JSON leaves it out while `free`; the `policy` query
always reports it (`"policy": {"movement": "free", …}`). The built-in
presets do not set it: `preset_name` ignores it (a Hybrid root with
`joints` is still `hybrid`), and `set_policy` with a built-in `preset`
keeps the component's movement; an own preset brings its own. A
project's design policy holds it as the other settings: `within` and
`beyond` order it (`free` allows more than `joints`, `joints` more than
`play`), and an enforced project policy refuses a looser movement for
the root in words ("components in the root moved freely").

**What is refused** (a model check, not a policy violation, so
`new_violations` does not list it):

- with `joints` or `play`: a new Move/Copy (`MoveOccurrence`) or Capture
  Position of a component that was placed before the step, an edit of an
  existing one (its definition or the values of its parameters),
  `set_occurrence_transform` of such a component (one at a time in
  `set_occurrence_transforms`), and a `drag_occurrence` that would write
  the placement of a component that no joint, assembly constraint or
  rigid group holds;

A component placed by the step just before (an insertion or a paste
followed by its placement) is still being placed: its Move or placement
is kept. The poses (`pose_occurrence`, `set_assembly_pose`,
`reset_assembly_pose`, `pose_by_move`, `pose_occurrences`, `undo_pose`,
`redo_pose`) change no design and are never
refused by the movement; the application refuses posing at the `joints`
level itself. Let It Hang writes no placement and is not limited.

The component that holds the moved occurrence decides: a subassembly's
own `joints` limits its components, the root's those placed in the root.
The message says which limit refused, in words: "The design's policy
lets its components move only along their joints, assembly constraints
and rigid groups. Its Movement setting in Design Policy… allows more.",
"The policy of the component that holds it …", or the window's level
("The Mode is Joints: … Choose Full under Mode to move this component
freely."). A drag adds "The drag would move a component that no joint
holds." first. Suspended policies (`policy_suspended`) refuse nothing.

**The window's level.** The application gives it with an Internal
command, which an external client cannot send; the query reads it:

| Command | Fields | Result |
|---|---|---|
| `set_movement_level` | `level`: `play`, `joints` or `full` (`free` an alias); another value is refused ("unknown movement level `fast` (play, joints or full)") | the query's answer; no undo step, not saved |

| Query | Fields | Result |
|---|---|---|
| `movement_level` | none | `level` (the window's: `play`, `joints` or `full`; `full` in a new document), `movement` (the root's policy setting), `highest` (the highest level that setting allows) |

## Gap: joints of threaded ends

The `joints` query gives such a joint `threads`, and `joint_gap` answers the
same for two origins before a joint is made:

## Gap: a threaded end in an ordinary body

`threads` of the `joints` query, `joint_gap`, `mount_preview` and
`insert_component` are as for two threaded ends. A body's side can have
these notes besides those of the table above:

| `note` | When |
|---|---|
| `diameter` | the hole or the round end has no thread, and its diameter no longer takes this one |
| `floor` | the end reaches the bottom of a hole that is not open at its far end |
| `out` | the gap is as large as the length of the end, so that it no longer goes in |

```json
{"kind": "rigid", "a": {"occurrence": "Nipple:1", "geometry": "F6"},
 "b": {"geometry": {"body": "F1.b0", "face": "F2:side0"},
       "frame_override": {"origin": [0, 0, 20], "z_axis": [0, 0, 1], "thread_end": true}},
 "flip": true, "gap": 2}
```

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

### Import and export > URDF

**Result:** `path`, `format` (`urdf`), `folder`, `package`, `urdf` (the
file), `links`, `joints` (names, in the file's order), `meshes` (file
names), `bodies` (uids written), `skipped`, `left_out` (`joint`, `name`)
and `warnings` (in words).

### Import and export > .f3d import with the timeline

The result: `file`, `design`, `items` (timeline items), `counts` (items
per outcome: `parametric`, `partial`, `fallback`, `skipped`), the
`verdict` of all its designs ([Import reports](#import-reports)) and
`report`, per design (`report.designs[]`):

- `joints` (`joints` that came in as joints, their `fixed_sides` and
  `inserted_sides` (on components of other documents), joints
  `kept_as_built`, `as_built` joints, joint `origins`, `grounded`
  occurrences, captured `positions`, `skipped` items, `ungrounded`:
  unground items);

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

#### Import and export > .sldprt and .sldasm import > .sldasm mates as joints

- **Report** (`report.mates`): `read`, `in_joints`, `joints`,
  `not_mapped`, `sides_on_faces` and `sides` (of the joints made), `made`
  (`name`, `kind`, `mates`, `feature`, `on_faces`, `offset` mm when not
  zero, `turn_held`), `items` (per mate: `name`, `kind`, `outcome`
  `joint` or `not mapped`, `joint`, `note`: why not, in words),
  `sub_assemblies` (the same per sub-assembly with mates, with
  `assembly`). The text report's line `mates: N read, M in K joints
  (kinds), L not mapped; frames on faces: F of S sides` and a line per
  mate not mapped.

### BUILD: profile assemblies > Along sketch lines

- `build_preview` with `lines` answers the first member's preview with
  `lines`: `{"count", "frames", "lengths", "ends", "joints",
  "align_points"}` (each
  member's end A frame, length and end cuts (`{"a", "b"}`, each
  `{"angle", "tilt"}` or null, as `build_parts`' `ends`) as its joints
  make them once placed (the placing's own calculations, a
  miter's long points, a butt's member running through, a T's stem at the
  near side); `joints` each joint as
  `corners` treats it: `at`, `kind` (`L`, `T` or `three`), `condition`,
  `members` and `through`, the member that runs through, each an index in
  the lines' order, or null; `align_points` the points of the first
  member's section that `align` can put on its line, each `{"align",
  "at"}`: `at` is where that point is now, in the design, a little in from
  the member's end A, so placing with that `align` moves the section until
  the point is on the line); its shape (`analysis_shape`) is every
  member's, so cut.

### BUILD: profile assemblies > Drags and travel limits

- The `joints` query's degrees-of-freedom units and `joint_dof` carry the
  refusal as `held` (the application's drag hint shows it before a drag
  starts).

## Casework

| Command | Fields | Result |
| --- | --- | --- |
| `add_casework` | `type` (`cabinet`, `box` or `drawer`), `width`, `depth`, `height` (outside; along x, y front to back, z), `thickness` (the panels'; default 18 mm a cabinet's, 10 mm a box's, 12 mm a drawer's), `joint_depth` (the dados', rabbets' and grooves'; default a third of the thickness), `name` (its component's; default `Cabinet`, `Box` or `Drawer`, made free with ` (2)`), `component` (default true: in a component of its own, placed in the active one; false: in the active component), `material` (every panel's, as `set_body_material` takes it: `plywood_birch`, `wood_oak`, `mdf_raw`, ...), and the type's fields below; each size a number in mm or an expression | `type`, `component`, `occurrence` (null without a component of its own), `name`, `group`, `parameters` (field: the parameter's name), `panels` (`[{name, feature, body}]`), `joints` (`[{feature, kind, panel, into}]`), `grooves` (`[{feature, name}]`), `pins` (a cabinet's shelf-pin pattern), `slides` (a drawer's slide planes), `features` (every feature made, in order); undo step `Casework Cabinet` (`Box`, `Drawer`) |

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

## Joining profiles placed earlier

- **`build_preview`** makes the same plan. Its `lines` adds `existing`, each
  earlier member joined: `component`, `occurrence` (its path from the root),
  `name`, `was` and `length` (now and once joined, mm), `changed` (whether
  its length or cuts change; a member a T ends on does not), `frame` (its
  end A once joined) and `ends` (`{"a", "b"}`, as the new members');
  `notes` and `notices`; and `left_out`. In `joints`, `members` and `through`
  count the new members first, then `existing`. Its shape has the changed ones
  after the new members, as they will be. `count`, `frames`, `lengths` and `ends`
  stay the new members' alone.

## Deleting Build operations

- `joints`: of each mount that made no hole and brought no hardware, its joint
  (`{"uid", "mounted", "component", "name", "occurrences"}`): `mounted` is the
  mounted component, the others the component the joint is in. Such a mount has
  no faces to show it by, so the application draws its joint's axes.

### Visibility and display > View › Show of the whole design

| Command | Fields | Result |
|---|---|---|
| `set_view_show` | the kinds `origins`, `planes`, `axes`, `points`, `curves`, `planar_sketches`, `sketches_3d`, `surface_bodies`, `mesh_bodies`, `joints`, `annotations` and the groups `construction` (planes, axes, points and curves) and `sketches` (planar and 3D) (each optional: true shows that kind, false hides it, left out keeps it; at least one); `occurrence` (optional: an occurrence by its path from the root `O1/O4`, by a path of names, or by its uid or name while it is placed in one place only: the kinds in that occurrence and everything below it; the whole design when left out or empty) | undo step `Hide All Construction` / `Show All Sketches`, with an occurrence `Hide Planes in Arm:1` (several joined by `, `) |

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

| Command | Fields | Result |
|---|---|---|
| `set_folder_visible` | `component` (an id such as `C1` or a component's name; left out: the root, `C0`), `folder` (`bodies`, `sketches`, `construction`, `origins`, `joints`, or the root's `annotations`), `visible` | undo step `Hide Sketches` / `Show Bodies` / `Hide Construction` / `Hide Annotations` / `Show Origins of Plate` / `Hide Origins of Plate` (the root's without a name) / `Show Joints` / `Hide Joints`; a component that is not there is refused, and `annotations` of another component than the root (`only the root has an Annotations folder`) |

- `joints`: the component's Joints folder. Unlike the other folders it is
  hidden until its eye shows it, so a design without it draws no joint;
  a joint is drawn while its own eye (`set_joint_shown`) is on or its
  component's Joints folder is shown. Kept in the file as
  `display.folders.<component>.joints_shown` (true while shown)
  ([Joints drawn in the view by their eyes](assemblies.md#joints-drawn-in-the-view)).

- The `document` query's `display` has `"folders": {"C0": {"bodies":
  bool, "sketches": bool, "construction": bool, "annotations": bool,
  "origins": bool, "joints": true}}` (true: shown; `annotations` only in
  the root's; `joints` only while that Joints folder is shown) for each
  component whose folders are not all as by default (left out while
  every component's are).

## Simulation: BUILD joints, shells and members

BUILD joints, sheet metal shells and member diagrams (after
[beams, shells and mixed models](#simulation-beams-shells-and-mixed-models);
`core/model/src/simulation/structural.rs`,
`core/model/src/document/simulation_joints.rs`, the solver's `structure`
and `structural_results` modules). What changes from that section:

- **Results:** `simulation_results`' `members` add `start`, `end` (the
  member's line) and `axes` (its section's principal axes 1 and 2);
  `beams_and_shells` adds `contacts` (the bonded contacts tied) and
  `joints` (`joint`, `member`, `other`, `connection`: each joint applied).
  The results file's version 8 stores each member's line, axes and the
  range of its body's surface points (a file of an older version is not
  read: the study is solved again).

- **`simulation_studies`** adds `idealised_bodies` to a study with
  idealisations: each idealisation with the body's `name`, `sheet_metal`
  (its shell takes the sheet metal model) and `joints` (`joint`, `other`
  (the other body's name), `connection`), for the Browser's rows.

| Extends | Fields | Answer |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | a shell idealisation's `thickness` may be left out on a sheet metal body | as before |
| `simulation_field` | `quantity` also `axial_force`, `shear_force_1`, `shear_force_2`, `torque`, `bending_moment_1`, `bending_moment_2`; `size` | also `diagrams` |
| `simulation_results`, `solve_simulation_study` | as before | `members` also `start`, `end`, `axes`; `beams_and_shells` also `contacts`, `joints` |
| `simulation_studies` | as before | also `idealised_bodies` |
| `simulation_glyphs` | as before | also `member` glyphs |
