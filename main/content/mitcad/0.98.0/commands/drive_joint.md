{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "drive_joint",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/drive_joint.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/drive_joint.json)

Joints \> Joint commands and queries

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/drive_joint.json)

## Native command JSON Schema

Drives a joint's free motions. Result: uid, parameters, state, values; contact and warnings when a contact set stopped it. Its reference: model\_reference \{"command": "drive\_joint"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drive_joint" ` | Yes |  |  |
| ` joint ` | ` string ` | Yes | A joint by its uid or name |  |
| ` values ` | ` object ` | Yes | The values, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression ("30 deg"); null takes a motion's value away |  |
| ` occurrence ` | ` string ` | No | A flexible occurrence: the joint of its component driven for it alone |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drive_joint",
    "joint": "Revolute1",
    "values": {
      "rz": "30 deg"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Drives a joint's free motions. Result: uid, parameters, state, values; contact and warnings when a contact set stopped it. Its reference: model_reference {\"command\": \"drive_joint\"}.",
  "examples": [
    {
      "cmd": "drive_joint",
      "joint": "Revolute1",
      "values": {
        "rz": "30 deg"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "drive_joint"
    },
    "joint": {
      "description": "A joint by its uid or name",
      "type": "string"
    },
    "occurrence": {
      "description": "A flexible occurrence: the joint of its component driven for it alone",
      "type": "string"
    },
    "values": {
      "description": "The values, keyed by motion (tx, ty, tz: mm; rx, ry, rz: radians), each a number or an expression (\"30 deg\"); null takes a motion's value away",
      "propertyNames": {
        "enum": [
          "tx",
          "ty",
          "tz",
          "rx",
          "ry",
          "rz"
        ]
      },
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "joint",
    "values"
  ],
  "title": "drive_joint",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Joints > Joint commands and queries

| Command | Fields | Result |
|---|---|---|
| `drive_joint` | `joint` (uid or name; of a shared name the only joint, [Feature names are not unique](core.md#feature-names-are-not-unique)), `values` (per motion a [value](core.md#values), or null to take the position away), `occurrence` (optional: a flexible occurrence of the joint's component, or one the joint moves inside through flexible occurrences nested in it; [Flexible subassemblies](#flexible-subassemblies)) | `uid`, `parameters` (created), `state`, `values`; with `occurrence`: `uid`, `occurrence`, `parameters` (empty), `values` (its values there), no `state`; where a contact set stopped it also `contact` (the two bodies, `message` `stopped at contact: …`, `fraction`: how far it went, 0 to 1) and `warnings` (that message); one undo step `Drive Joint1` (`Drive Joint1 in Hinge:1`) |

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

## Save targets with a shared source

The design presets and the explicit source saves (File > New Design,
`new_design_document_from_preset`, `finish_edit_in_place`'s `discard`
and `keep_pending`, the holder's Save writing the holder only) on a
source shared by two assemblies, as the tests below check them:

- **Holder operations.** An Assembly preset places a linked slide twice,
  moves one placement to another row (`set_component_parameters` with
  `occurrence`) and drives the other's slider (`drive_joint` with
  `occurrence`). Saving it leaves the slide's file byte for byte as it was;
  reopened, both placements, the root's policy and a second assembly that
  links the slide read back as they were made.

### Feature definitions > Assembly scope for Extrude Cut

**Components that move through joints.** An automatic scope leaves alone a
component that moves against the context through joints, so that a link's
holes and recesses never cut the link it turns on and no body changes with
the mechanism's pose (a joint drag, `drive_joint`, an animation). Its row
is unchecked and not `eligible` in the automatic scope, with the reason
`Moves against this component through joints, so it is left out; check it
to cut it as well.` and `"joint_motion": true` (left out when false), which
tells it from the rows unavailable for other reasons: the Affected
components list lets the user check it, and an explicit scope that
includes it cuts it as any other target (the list's step from one scope to
the other: `app/COMMANDS.md`, "Extrude, Affected components"). An explicit
scope marks no row. What moves is read from the joints, as-built joints
and rigid groups of the whole design that are not suppressed, wherever
they are in the timeline (adding, suppressing or editing one evaluates the
cut again): the joint solver's units, an occurrence placed in a joint's
component with those its rigid joints and rigid groups join to it, move
when a joint with free motions connects them and no member is grounded or
joined rigidly to its component's own geometry. Below the occurrences the
context's path and a target's path share, the target moves against the
context when their first occurrences are different units of which one
moves, or an occurrence further down either path moves. The context's own
component is always cut. Assembly constraint sets do not count.
Occurrences no joint names do not move: an automatic cut reaches them, and
a designer moving one by hand changes what it cuts.

## Gear Drive

A gear drive (`core/model-api/src/gear_drives.rs`) is a planetary set, a
gear train, a rack and pinion, a bevel pair, a worm drive or a crown
drive made as one placed assembly in one undo step from one definition,
of the model's own content: a component of its own (the frame the shafts
sit in, placed in the active component by `transform`), and in it each
moving member a component of its own whose body a [`gear`](#gear)
feature makes (the carrier's a `cylinder`), each on a joint of the
drive's component, and motion links between the joints that keep the
teeth in mesh; with `housing`, a closed casing round them. Driving one
joint (`drive_joint`, Animate Joint, a motion study) turns the whole
drive. The application's Build › Gear Drive makes and edits them
([app/COMMANDS.md](../../../../app/COMMANDS-2.md#gear-drive-mitcad2608)).

### Gear Drive > Edit in place

**Driven values kept.** `edit_gear_drive` keeps where the drive was
driven to (`drive_joint`, its joints' positions). After the drive is
built again (the joints edited and added at their rest, a link added by
the edit without an offset, as the members are made in mesh), each joint
of a role the edit keeps is driven again to its values, for the motions
it still has: a number as the value it had, an expression naming
parameters as that expression (driven by `sun_angle` it still follows
`sun_angle`); the joints linked to it follow by the new ratios. When none
of the driven values fits a kept joint (the driven member is held still
now, such as the sun of a planetary set changed from the ring fixed to
the sun fixed, or gone, such as the last shaft of a train made shorter),
the drive's output stays where it was: its joint (the carrier's, the
ring's with the carrier fixed, the last shaft's, the rack's, the second
bevel gear's, the wheel's, the crown gear's) is driven to the value the
output had, and the input's joint is driven to where that puts it, the
old value scaled by the new ratio. The driven joints are set before the
contact set is made again, so they are not stopped at a contact. A joint
the edit holds still (a planetary set's sun when the sun becomes the
fixed member) loses the links of the drive that moved it and that the
new definition no longer makes (the sun's link to the carrier) just
before it is changed, instead of at the end with the other features the
edit leaves out: a joint is not made rigid while a link still turns it.

#### Joints > Joint features > Joint feature: joint

- **`position`.** Per free motion of the kind, the value it is driven to
  (a [value](core.md#values): `position.rz.position_angle`,
  `position.tz.position`), within its limits (checked like `rest`: `the
  position of rz is outside its limits`). `drive_joint` and
  `drag_occurrence` set it.

### Joints > Joint commands and queries

```json
{"cmd": "drive_joint", "joint": "Joint1", "values": {"rz": "crank_angle", "tz": null}}
{"cmd": "drive_joint", "joint": "Joint1", "occurrence": "Hinge:1", "values": {"rz": "90 deg"}}
{"cmd": "add_joint", "kind": "rigid",
 "a": {"occurrence": "Rail:1", "geometry": {"body": "F4.b0", "edge": "E{…|…}"}},
 "b": {"occurrence": "Base:1", "geometry": {"body": "F2.b0", "edge": "E{…|…}"}},
 "x_offset": 6, "y_offset": "4 mm", "offset": -30}
```

- **`drive_joint`** edits the joint's `position`: a parameter
  (`crank_angle`) makes the mechanism follow the parameter (one worked
  out from a driven dimension of an earlier sketch too, in the undo step
  that changes what the dimension measures). A value
  outside the motion's limits is refused (`the position of rz is outside
  its limits`), and so is a motion that follows a cam (`tz follows the
  cam of MotionLink1: drive Cam1 instead`). The motions that motion links
  couple to a driven one let their own positions go and follow it. A
  joint of a linked design is refused, as the linked design changes only
  with its file (`Hinge box is linked from boxes/hinge-box.mitcad; it
  changes only with that file`); its occurrence made Flexible drives it
  with `occurrence`.

- **`drive_joint` with `occurrence`** drives the joint for that flexible
  occurrence alone: the values are the occurrence's own (the design
  file's occurrence `flexible` `position`), the joint's own definition and
  the other occurrences stay. A value past the joint's limits is refused
  as the joint's own drive refuses it (`the position of rz is outside its
  limits`), for every flexible occurrence. Refused for an occurrence that
  is not flexible (`Hinge:1 is not flexible: make it Flexible to drive
  Joint1 in it alone`), a joint of another component that does not move
  inside it (`Joint1 is not a joint of Bracket, which Hinge:1 places`) and
  a motion the joint does not have (`the joint has no free motion tx`).

- **Contact sets.** With contact sets, `drive_joint` (with or without
  `occurrence`), `drag_occurrence` and `joint_drag` move from where the
  joint is toward the values and stop where bodies of a set touch: the
  positions are then where it stopped (numbers) ([Motion studies and
  contact sets](#motion-studies-and-contact-sets)).

### Joints > Joint drags

| Query | Fields | Result |
|---|---|---|
| `joint_drag` | `occurrence` (uid, name or path from the root; a path through a flexible occurrence, `Hinge:1/Arm:1`, drags in its parent, for the flexible occurrence alone, [Flexible subassemblies](#flexible-subassemblies)), `point` (the grabbed point, in the parent component's coordinates, moving with the occurrence; its origin when left out), `from` (where the contact sets are checked from: the last answer's `reached` of the same drag; `point` when left out), and one of `target` (a point) and `ray` (`origin`, `direction`: the pointer's ray, [Drags that follow the pointer](#drags-that-follow-the-pointer)) | `placements` (the occurrences that would move: `occurrence`, `name`, `transform` rows in the parent component), `values` (per joint uid of the parent component, its motions' values), `design` (each moved path from the root and its 4 x 4 `transform` in the design), `reached` (where the grabbed point was pulled to), `contact` (where a contact set stopped it, as `drive_joint`'s without `fraction`); inside a flexible occurrence also `flexed` (per occurrence moved there: `flexible` (the flexible occurrence), `occurrence`, `name`, `transform`; `within`, the chain of flexible occurrences, outermost first, when nested) and `flexible_values` (per flexible occurrence, per joint uid, its motions' values); changes nothing |

#### Joints > Joint drags > Return to the rest value on release

- `drag_occurrence` keeps no `position` for a motion that returns and the
  drag moved off its driven value (by more than 1e-6), and takes away a
  `position` the joint had for it (one left by an earlier drag or
  `drive_joint`), so the motion is at its `rest` value; a flexible
  occurrence's own position for it is taken away the same way. A motion
  the drag did not move keeps its position. The answer's `values` give
  the rest value for it.

- `drive_joint` and Animate Joint treat such a motion as any other: a
  position given to it holds it there until a drag moves it.

### Joints > Animate Joint's frames

- Each frame is the joint solver's alone, as `joint_drag` solves a drag:
  the joints in effect at the marker in the joint's component, with
  `motion` driven to the value (held within its limits) and the motions
  that motion links couple to it following (their own positions let go,
  as `drive_joint` lets them go), solved from the frame before (the
  first from the placements at the marker). Nothing is recomputed: the
  shapes, and the joints of other components, stay as they are, so a
  frame costs a solve, not a recompute and new meshes. Animate Joint asks
  for all its frames at once and moves the bodies it shows.

- With `occurrence`, the joint moves inside that flexible occurrence, for
  it alone, as `drive_joint` with that occurrence drives it: solved in
  the occurrence's parent with the occurrence held. Refused for an
  occurrence that is not flexible (`Hinge:1 is not flexible: make it
  Flexible to animate Joint1 in it alone`) and a joint that does not move
  inside it (`Joint1 does not move inside Hinge:1`).

- Refused where only a recompute shows the motion, and the application
  then previews each frame (`drive_joint` with `from`, [Motion studies
  and contact sets](#motion-studies-and-contact-sets)): while a contact
  set applies (`contact sets apply: only a recompute checks where the
  bodies touch`), and when a joint of another component holds an
  occurrence inside one that moves (`joints of other components hold
  occurrences that move: only a recompute solves them`). Also refused: a
  joint that is not in effect at the marker (`the joint is not in effect
  at the marker`), a motion it does not have, values that are not finite,
  and values at which the joints do not hold (`the joints do not hold
  with rz at 95.000 deg`).

### Joints > Joints in library designs

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A whole design linked with
its components](linked-designs.md#a-whole-design-linked-with-its-components),
for library parts:

- **Read only, flexible.** Nothing of it is edited here: `drive_joint` of
  its joints without `occurrence` is refused (`Hinge box is linked from
  boxes/hinge-box.mitcad; it changes only with that file`). Its
  occurrence made Flexible (`set_occurrence_flexible`) drives the joints
  for it alone: `drive_joint` with `occurrence`, drags, Animate Joint;
  a value past the joint's limits is refused (`the position of rz is
  outside its limits`).

#### Joints > Joints in library designs > Joints of library designs with options

- **Read only, flexible, within the limits.** Its joints are driven in
  its occurrence made Flexible (`drive_joint` with `occurrence`), and a
  value past the limits the options give is refused (`the position of rz
  is outside its limits`).

#### Joints > Joints in library designs > Joints between the parts of a library design

A library design with `parts` ([Library designs of several
parts](linked-designs.md#library-designs-of-several-parts))
inserted linked (with options or without) makes a component per part. A
joint of the design that holds, each of whose origins lies on the bodies
of one part (the visible bodies placed in the occurrence its origin is
on, or the root's body it is on) and the two on two different parts that
are both inserted, becomes a joint of the component they are inserted
into, between the two parts' occurrences, in the same undo step:

- It is a joint of this design: `drive_joint` drives it within its
  limits; with neither part grounded, the part of its origin `a` moves.
  A part inserted alone (`library.part`) is joined to nothing.

### Rigid groups > Rigid groups inside flexible placements

- **A group of the component held in its Flexible occurrences.** A
  Flexible occurrence of a group's component ([Flexible
  subassemblies](#flexible-subassemblies)) moves the component's joints
  for itself alone (its own values of them, `drive_joint` with
  `occurrence`). At the group's point of the timeline, in each Flexible
  occurrence of its component (and on through the Flexible occurrences
  nested above it) where its members are not where the record puts them,
  each member after the first is held to the first as in the component's
  own solve, solved in the occurrence's parent with the joints brought in
  for that occurrence and the occurrence held where it is: what is free
  moves onto what the occurrence's own values hold (a member no joint of
  the component places follows the one a driven joint moved). Only that
  occurrence's parts move; the component's design and its other
  occurrences stay as they are. Where the members are together, nothing
  moves. From the group on, the members move as one there, as in the
  component. When the members cannot be put back in an occurrence, the
  group warns, naming the occurrence, as a joint does: `In Hinge:1, which
  is flexible, this does not hold: …` (`hold_group_flexed`).

### Flexible subassemblies > Making an occurrence flexible

Driving and dragging inside it: `drive_joint` and `drag_occurrence` with
`occurrence` ([Joint commands and queries](#joint-commands-and-queries),
[Joint drags](#drags-start-where-the-components-are-shown)).

- **Its own values.** A flexible occurrence keeps its own values of its
  component's joints (the design file's occurrence `flexible`:
  `position` and `start`, per joint uid and motion, mm and radians): a
  motion driven for it (`drive_joint` with `occurrence`; a value past the
  motion's limits is refused) and where its free motions start (kept by a drag).
  Without them a joint's motion is as the component has it (its
  position, rest value or start). Made rigid again, the occurrence drops
  them and the placements it keeps for its free parts.

### Flexible subassemblies > Joints of a flexible occurrence in its parent's solve

- **Nested flexible occurrences.** The joints, constraint sets and
  motion links a flexible occurrence brings into its parent's solve are
  brought on in the same way into the parent of each flexible occurrence
  of that parent, through the chain of flexible occurrences
  (`Frame:1/Hinge:1/Arm:1` moves the Arm inside Hinge:1 inside Frame:1 for
  Frame:1 alone, when both are flexible), held where they are. A flexible
  occurrence keeps its own values of these nested joints as of its
  component's, by joint uid (`drive_joint` with it, a drag), so two
  flexible placements of one component inside it share them. A rigid
  occurrence on the way ends the chain: what is inside it is where its
  component places it.

### Flexible subassemblies > Driving, dragging and animating inside a flexible occurrence

The rows of `drive_joint`, `drag_occurrence`, `joint_drag` and
`joint_poses` are under [Commands and queries](#joint-commands-and-queries)
and [Animate Joint's frames](#animate-joints-frames); inside a
flexible occurrence they work as follows.

- **Driving.** `drive_joint` with `occurrence` (a flexible occurrence of
  the joint's component, or one the joint moves inside through flexible
  occurrences nested in it) drives the joint for that occurrence alone:
  the answer has `uid`, `occurrence` and `values` (its values there); one
  undo step `Drive Joint1 in Hinge:1`. Refused with an occurrence that is
  not flexible (`Hinge:1 is not flexible: make it Flexible to drive
  Joint1 in it alone`) or a joint of another component (one that does not
  move inside it).

- **Contact sets stop it.** With contact sets, `drive_joint` with
  `occurrence` moves the joint from where it is for the occurrence toward
  the values and stops where bodies of a set touch, as the joint's own
  drive and a drag do: the occurrence's own positions are then where it
  stopped, and the answer has `contact` and `warnings`.

### Assembly poses and positions > Positions of an assembly

```json
{"cmd": "drive_joint", "joint": "Slide", "values": {"tz": 40}}
{"cmd": "capture_assembly_position", "name": "Low"}
{"cmd": "drive_joint", "joint": "Slide", "values": {"tz": 120}}
{"cmd": "capture_assembly_position", "name": "High"}
{"cmd": "sketch.project", "sketch": "F9", "source": "F4:side(c1)", "body": "F4.b0",
 "occurrence": "O2", "position": "Low"}
{"cmd": "sketch.project", "sketch": "F9", "source": "F4:side(c1)", "body": "F4.b0",
 "occurrence": "O2", "position": "High"}
{"cmd": "set_projection_position", "sketch": "F9", "projection": 0, "position": "High"}
```

#### Assembly poses and positions > Positions of an assembly > Positions with flexible occurrences

- **Applied:** when the Position is evaluated (a projection in it) or
  shown (`show_assembly_position`), each such value becomes the
  occurrence's own value of the motion, as `drive_joint` with
  `occurrence` keeps it (held within the joint's limits; a free start a
  drag kept gives way), after the design's own joints are driven. The
  component's design and its other occurrences do not change.

### Motion studies and contact sets > Motion studies, contact sets and contact

- **Motion study:** a name, `steps` (1 to 100 000) and keys: per joint
  (or as-built joint) and one of its free motions (a cylindrical joint's
  `tz` and `rz` each), `points` `[step, value]` sorted by step, values in
  millimetres or radians. A motion's value at a step is linear between
  the points around it, the first point's before the first, the last's
  after the last. Steps outside `0..steps` are allowed. A key may name a
  flexible occurrence (`occurrence`): the joint, one that moves inside
  it as `drive_joint` with `occurrence` takes it, is keyed for that
  occurrence alone. A joint motion is keyed once per occurrence; a key
  without points, with a point that is not finite or with points out of
  step order is refused.

- **Motions that stop at contact:** `drive_joint`, `drag_occurrence` and
  the `joint_drag` query, `play_study`, and the
  [previews](#motion-previews). A motion is sampled from where it starts
  (Drive Joint and a study's straight path: every 5° of a turn and 1 mm
  of a slide, at most 64 samples; a drag: every 2 mm of the grabbed
  point, at most 16; a study's playback: every step), each sample the
  document's state with the joints driven there and recomputed (the
  joints solved as Drive Joint solves them, so constraints and other
  joints follow), and at the first sample with a contact the step before
  it is bisected 14 times: the motion stops at the last state without
  one. Values are held within the joints' limits. Without contact sets
  nothing is sampled.

- **A stopped motion's answer** has `contact`: `set`, `bodies` (each
  `body`, `name`, `occurrence` (path name), `path`), `fraction` (how far
  it went, 0 to 1; not for drags) and `message` (`stopped at contact:
  Pin (Pin:1) and Wall (Wall:1) in Contact1`). `drive_joint` also
  gives the message in `warnings` (a panel shows it) and keeps the value
  where it stopped as the joint's position (a number, not the expression
  given).

### Motion studies and contact sets > Motion previews

Previews (`preview`, changing nothing but the preview; the report has the
preview's `placements` and `values`, `fraction`, `contact`):

- `{"cmd": "drive_joint", "joint", "values": {"tx": 12}, "from": {"tx":
  8}}`: the joint driven to the values from `from` (Animate Joint's
  frames while a contact set applies; without one they come from the
  `joint_poses` query, [Animate Joint's frames](#animate-joints-frames)),
  else from where it is. A `drive_joint` preview with `occurrence` (a
  joint driven for a flexible occurrence alone) is previewed as any
  command.

- The same with `"as_command": true` and no `from`: the drive as the
  `drive_joint` command keeps it (Drive Joint's panel), from where the
  joint is, refused where the command is and with the command's
  `warnings` only. The report has the joint's `values`, its `frames`
  (as the `joints` query) and the `contact` that stopped it.

### Motion links > Motion link feature: motion_link

- **Solving:** at its point of the timeline the link works out its
  relation and solves its two joints together with every joint, constraint
  and link sharing moving occurrences with them (`mitcad_solver::RigidCoupling`:
  one row `b − relation(a)`). A follower whose driver is driven (a
  position or a rest value, or followed from a driven motion) lets go of
  its own position; a driven follower whose driver is free drives the
  driver. `drive_joint` (and a study's keys) take away the positions of the
  motions linked to the ones they drive (through links), so the last
  driven motion drives; a cam's follower is not driven (refused: drive the
  cam). Drags move linked joints together; the degrees of freedom count
  the link (two gears on revolute joints: one). A contact of a contact
  set stops the whole linked motion (the linked joints move in each
  sample of Drive Joint, a drag, Animate Joint or a study). A free driving
  turn is known from the placements only within a turn: the solve takes
  the turn its follower says (a gear past half a turn keeps its mate).

## Movement levels of components

**What is refused** (a model check, not a policy violation, so
`new_violations` does not list it):

- with `play` also every drag and `drive_joint`, along joints too.

Code: `core/model/src/policy.rs` (`Movement`, `movement_violations`),
`core/model/src/project_policy.rs` (`movement_beyond`, `within`),
`core/model/src/document/movement.rs`, the checks in `check_policy`,
`set_occurrence_transform`, `drive_joint` and `drag_occurrence_toward`;
`core/model-api/src/movement_levels.rs`. Tests:
`movement_levels_5279_tests` (`core/model-tests/joints`, the mock
kernel).

## Asking before moving components off assembly constraints

**Which changes.** Every change that is computed and kept goes through
the same check after the movement level and the design policies
([Movement levels of components](#movement-levels-of-components)), which
refuse first: a new or edited Move of occurrences, a parameter edit a
Move's value follows, Capture Position, `set_occurrence_transform`,
moves of nested occurrences (a row of the root on parts of a
subassembly) and the members a rigid group takes along. A row is asked
about when it holds before the change at the marker, does not hold after
it, a later placement moved it off (its `moved_off_by`), and its set's
definition is the same in both. Never asked: a move along a direction the
row leaves free or of both sides together (the row still holds), a row
that did not hold before (moved off already, failed) or one the change
puts back, a set the change adds or edits, a placement kept before that
the change only brings back (the marker rolled forward past it, the
feature no longer suppressed), a copy, a pose, a preview, `drive_joint`
(motion along a joint), undo, redo and reopening.

## Joints and motion studies checked for collisions

Whether bodies run into each other, or come closer than wanted, while a
joint goes over its range or a motion study over its steps is asked with the
`interference` query's `motion`
([Interference over a
motion](construction-measure.md#interference-over-a-motion)), which also tells a clear motion's least clearance.
`motion_pose` gives where one position of the motion puts the occurrences;
`play_study` and `drive_joint` keep it. The motion is the playback's (motion
links, constraints and flexible occurrences follow), but it goes on through
the contacts of contact sets. `assembly_path` ([Assembly
paths](#assembly-paths)) stays for a body on its way into place.

## A whole design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or `config`
too, [Options](#options-of-a-linked-tree)) keeps the design's structure,
read only, so that its occurrence can be made Flexible
([Flexible subassemblies](assemblies.md#flexible-subassemblies))
and moves as a flexible copy does:

- **Read only.** Every one of these components is refused as the linked
  component is ("Key is part of Slider, which is linked from
  slider.mitcad; it changes only with that file"): activating it, adding
  or editing its features, `drive_joint` of their joints,
  `set_occurrence_transform`, `set_occurrence_grounded`, deleting an
  occurrence in it, and making an occurrence in it flexible. A drag moves
  a part of it only inside a flexible occurrence of the linked component,
  for that occurrence alone; otherwise it is refused. Shown and
  see-through stay this design's own. A sub-assembly of it is edited in
  place through its design ([Edit in Place](#edit-in-place)).

- **Flexible.** The linked component has components in it, so its
  occurrence can be made flexible (`set_occurrence_flexible`): the
  design's joints then move in the parent for it alone (`drive_joint` with
  `occurrence`, drags, Animate, motion study keys with `occurrence`:
  [Motion study keys for a flexible
  occurrence](#motion-study-keys-for-a-flexible-occurrence)), and the
  parent's joints may join the design's parts (`"occurrence": "O1/O3"`).
  A new occurrence starts Flexible when its mechanism can move
  ([below](#a-new-linked-subassembly-starts-flexible)).

## Motion study keys for a flexible occurrence

A key of a motion study may name `occurrence`: a flexible occurrence
whose component's joints (or those of a flexible occurrence nested in it)
the key's joint is one of, as `drive_joint` with `occurrence` takes it.

### Import and export > Saving an assembly as a single body

- **What goes in.** Every visible solid body of the occurrence and of the
  components inside it (`Document::instances`: its light bulb, its
  occurrences' and its component's Bodies folder shown), but a
  [reference wing](solid-features.md#wing-structure-ribs-and-spars-made-to-a-wing)
  where anything else is shown, placed as it is shown: the evaluated placements at the timeline marker, which hold the
  joints' pose (a step of a motion study kept by `play_study`, a
  `drive_joint`) and flexible occurrences as they flex. A component
  placed more than once gives one solid for each placement. `solids`
  counts the bodies taken, a body placed twice twice.

### BUILD: profile assemblies > Carriages that move together

- **Moves.** An edit that changes the offset of one carriage of such a
  set (`build_edit`'s `at`, a drag, `drive_joint`, a parameter) moves the
  others with it: their offsets become where the joints put them with
  that carriage at its new offset, solved from where the occurrences
  are. An offset that would take another carriage beyond its travel
  limits is refused: `the offset puts Carriage 15:2 beyond its travel:
  it moves with Carriage 15:1`. A drag of either carriage moves both and
  stops both where the first of them reaches a limit. An edit that
  changes the offsets of two carriages of one set is taken as it is.
