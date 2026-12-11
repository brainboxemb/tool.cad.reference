{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "drive_joint",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/drive_joint.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/drive_joint.json)

Joints \> Commands and queries

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/drive_joint.json)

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

Joints > Commands and queries

| Command | Fields | Result |
|---|---|---|
| `drive_joint` | `joint` (uid or name; of a shared name the only joint, [Feature names are not unique](#feature-names-are-not-unique-mitcad1107)), `values` (per motion a [value](#values), or null to take the position away) | `uid`, `parameters` (created), `state`, `values`; one undo step `Drive Joint1` |

Joints > Flexible subassemblies

| Command | Fields | Result |
|---|---|---|
| `drive_joint` | also `occurrence`: a flexible occurrence of the joint's component, or one the joint moves inside through flexible occurrences nested in it (mitcad#1805) | the joint driven for that occurrence alone: `uid`, `occurrence`, `values` (its values there); with contact sets, `contact` and `warnings` where it stopped (mitcad#1805); one undo step `Drive Joint1 in Hinge:1` |

#### Feature definitions > extrude > Assembly scope for Extrude Cut

**Parts that move through joints** (mitcad#1667). An automatic scope leaves
alone a component that moves against the context through joints, so that a
link's holes and recesses never cut the link it turns on and no body changes
with the mechanism's pose (a joint drag, `drive_joint`, an animation). Its row
is unchecked and not `eligible` in the automatic scope, with the reason
`Moves against this component through joints, so it is left out; check it
to cut it as well.` and `"joint_motion": true` (left out when false;
mitcad#1789), which tells it from the rows unavailable for other reasons
(linked, placed more than once): the Affected components list lets the user
check it, and an explicit scope that includes it cuts it as any other
target (the list's step from one scope to the other: `app/COMMANDS.md`,
"Extrude, Affected components"). An explicit scope marks no row. What moves is read from the joints,
as-built joints and rigid groups of the whole design that are not suppressed,
wherever they are in the timeline (adding, suppressing or editing one
evaluates the cut again): the joint solver's units, an occurrence placed in
a joint's component with those its rigid joints and rigid groups join to it,
move when a joint with free motions connects them and no member is grounded
or joined rigidly to its component's own geometry. Below the occurrences the
context's path and a target's path share, the target moves against the
context when their first occurrences are different units of which one moves,
or an occurrence further down either path moves. The context's own component
is always cut (mitcad#769). Assembly constraint sets do not count. Occurrences
no joint names do not move: an automatic cut still reaches them, and a
designer moving one by hand changes what it cuts, as before.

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

### Joints > Feature definitions

- `position`: per free motion of the kind, the value it is driven to (a
  [value](#values): `position.rz.position_angle`, `position.tz.position`),
  within its limits (checked like `rest`). `drive_joint` and
  `drag_occurrence` set it.

### Joints > Commands and queries

```json
{"cmd": "drive_joint", "joint": "Joint1", "values": {"rz": "crank_angle", "tz": null}}
{"cmd": "drag_occurrence", "occurrence": "Rocker:1", "point": [130, 0, 0], "target": [140, -10, 0]}
```

- `drive_joint` edits the joint's `position`: a parameter (`crank_angle`)
  makes the mechanism follow the parameter. With contact sets,
  `drive_joint`, `drag_occurrence` and `joint_drag` stop where bodies of
  a set touch ([Motion studies and contact
  sets](commands-2.md#motion-studies-and-contact-sets)).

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

- Refused where only a recompute shows the motion, and the application
  then previews each frame (`drive_joint` with `from`, [Motion studies and
  contact sets](commands-2.md#motion-studies-and-contact-sets)): while a contact set
  applies (`contact sets apply: only a recompute checks where the bodies
  touch`), and when a joint of another component holds an occurrence
  inside one that moves. Also refused: a joint that is not in effect at
  the marker, a motion it does not have, values that are not finite, and
  values at which the joints do not hold (`the joints do not hold with rz
  at 95.000 deg`).

### Joints > Flexible subassemblies

```json
{"cmd": "set_occurrence_flexible", "occurrence": "Hinge:1"}
{"cmd": "drive_joint", "joint": "Joint1", "occurrence": "Hinge:1", "values": {"rz": "90 deg"}}
{"cmd": "drag_occurrence", "occurrence": "Hinge:1/Arm:1", "point": [50, 0, 0], "target": [0, 50, 0]}
```

- **Its own values.** A flexible occurrence keeps its own values of its
  component's joints (the design file's occurrence `flexible`:
  `position` and `start`, per joint uid and motion, mm and radians): a
  motion driven for it (`drive_joint` with `occurrence`, held within the
  motion's limits) and where its free motions start (kept by a drag).
  Without them a joint's motion is as the component has it (its
  position, rest value or start). Made rigid again, the occurrence drops
  them. Refused for an occurrence whose component has neither components
  in it nor joints of its own (`Plain:1 cannot be flexible: Plain has no
  components in it to move`), and `drive_joint` with an occurrence that
  is not flexible
  (`Hinge:1 is not flexible: make it Flexible to drive Joint1 in it
  alone`) or a joint of another component (one that does not move
  inside it).

- **Contact sets stop it** (mitcad#1805). With contact sets,
  `drive_joint` with `occurrence` moves the joint from where it is for
  the occurrence toward the values and stops where bodies of a set
  touch, as the joint's own drive and a drag do: the occurrence's own
  positions are then where it stopped, and the answer has `contact` and
  `warnings`.

- **Nested flexible occurrences** (mitcad#1805). The joints, constraint
  sets and motion links a flexible occurrence brings into its parent's
  solve are brought on in the same way into the parent of each flexible
  occurrence of that parent, through the chain of flexible occurrences
  (`Frame:1/Hinge:1/Arm:1` moves the Arm inside Hinge:1 inside Frame:1
  for Frame:1 alone, when both are flexible), held where they are. A
  flexible occurrence keeps its own values of these nested joints as of
  its component's, by joint uid (`drive_joint` with it, a drag), so two
  flexible placements of one component inside it share them. A rigid
  occurrence on the way ends the chain: what is inside it is where its
  component places it.

## A whole design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or
`config` too, see Options below) keeps the design's structure, read only, so that its occurrence can be made
Flexible ([Flexible subassemblies](#flexible-subassemblies-mitcad1793))
and moves as a flexible copy does:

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

## BUILD: carriages that move together

- **Moves.** An edit that changes the offset of one carriage of such a
  set (`build_edit`'s `at`, a drag, `drive_joint`, a parameter) moves the
  others with it: their offsets become where the joints put them with
  that carriage at its new offset, solved from where the occurrences
  are. An offset that would take another carriage beyond its travel
  limits is refused: `the offset puts Carriage 15:2 beyond its travel:
  it moves with Carriage 15:1`. A drag of either carriage moves both and
  stops both where the first of them reaches a limit. An edit that
  changes the offsets of two carriages of one set is taken as it is.

## Gear Drive

A gear drive (mitcad#2608; `core/model-api/src/gear_drives.rs`) is a
planetary set, a gear train, a rack and pinion or a bevel pair made as
one placed assembly in one undo step from one definition, of the
model's own content: a component of its own (the frame the shafts sit
in, placed in the active component by `transform`), and in it each
moving member a component of its own whose body a [`gear`](commands-2.md#gears)
feature makes (the carrier's a `cylinder`), each on a joint of the
drive's component, and motion links between the joints that keep the
teeth in mesh. Driving one joint (`drive_joint`, Animate Joint, a
motion study) turns the whole drive. The application's Build › Gear
Drive makes and edits them ([app/COMMANDS.md](../../../app/COMMANDS-2.md#gear-drive-mitcad2608)).

## Joints: return to the rest value on release

- `drag_occurrence` keeps no `position` for a motion that returns and the
  drag moved off its driven value (by more than 1e-6), and takes away a
  `position` the joint had for it (one left by an earlier drag or
  `drive_joint`), so the motion is at its `rest` value; a flexible
  occurrence's own position for it is taken away the same way. A motion
  the drag did not move keeps its position. The answer's `values` give
  the rest value for it.

- `drive_joint` and Animate Joint are unchanged: a position given to such
  a motion holds it there until a drag moves it.

## Gear Drive: the crown drive and driven values kept by an edit

**Driven values kept by an edit.** `edit_gear_drive` keeps where the
drive was driven to (`drive_joint`, its joints' positions). After the
drive is built again (the joints edited and added at their rest, a link
added by the edit without an offset, as the members are made in mesh),
each joint of a role the edit keeps is driven again to its values, for
the motions it still has: a number as the value it had, an expression
naming parameters as that expression (driven by `sun_angle` it still
follows `sun_angle`); the joints linked to it follow by the new ratios.
When none of the driven values fits a kept joint (the driven member is
held still now, such as the sun of a planetary set changed from the ring
fixed to the sun fixed, or gone, such as the last shaft of a train made
shorter), the drive's output stays where it was: its joint (the
carrier's, the ring's with the carrier fixed, the last shaft's, the
rack's, the second bevel gear's, the wheel's, the crown gear's) is
driven to the value the output had, and the input's joint is driven to
where that puts it, the old value scaled by the new ratio. The driven
joints are set before the contact set is made again, so they are not
stopped at a contact. Still one undo step, `Edit Gear Drive`. A joint
the edit holds still (a planetary set's sun when the sun becomes the
fixed member) loses the links of the drive that moved it and that the
new definition no longer makes (the sun's link to the carrier) just
before it is changed, instead of at the end with the other features the
edit leaves out: a joint is not made rigid while a link still turns it.

## Joints inside a library design

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A whole design linked with
its components](#a-whole-design-linked-with-its-components-mitcad2209),
extended to library parts:

- **Read only, flexible.** Nothing of it is edited here (`drive_joint`
  of its joints without `occurrence` is refused: `Hinge box is linked
  from boxes/hinge-box.mitcad; it changes only with that file`). Its
  occurrence made Flexible (`set_occurrence_flexible`) drives the joints
  for it alone: `drive_joint` with `occurrence`, drags, Animate Joint.

- **Limits hold in a flexible occurrence.** `drive_joint` with
  `occurrence` refuses a value past the joint's limits, as `drive_joint`
  of the joint itself does (`the position of rz is outside its limits`),
  for every flexible occurrence, not only of library parts. Before, the
  value was kept and the joint held at its limit.

## Joints of library parts with options and between parts

- **Read only, flexible, within the limits.** As without options: its
  joints are driven in its occurrence made Flexible (`drive_joint` with
  `occurrence`), and a value past the limits the options give is refused
  (`the position of rz is outside its limits`).

- **Parts joined.** A library design with `parts` inserted linked (with
  options or without) makes a component per part, as before; a joint of
  the design that holds, each of whose origins lies on the bodies of one
  part (the visible bodies placed in the occurrence its origin is on, or
  the root's body it is on) and the two on two different parts that are
  both inserted, becomes a joint of the component they are inserted into,
  between the two parts' occurrences, in the same undo step. It keeps the
  design's name (made unique), kind, offset, angle, flip, limits and
  position as numbers. Its origins are frames of the parts' derived
  parts at the joint's origins (`F7:mount(joint.F12.a)`, a part's derived
  part gives one for each origin of each joint of its design, mitcad#2948),
  so they follow the parts' options, rows and versions. It is a joint of
  this design: `drive_joint` drives it within its limits; with neither
  part grounded, the part of its origin `a` moves. A part inserted alone
  (`library.part`) is joined to nothing.

## Rigid Groups hold in Flexible occurrences

A rigid group that records its members' placements
([Rigid Groups hold where they were made](#rigid-groups-hold-where-they-were-made-mitcad2946))
held them only in its component's own solve. A Flexible occurrence of
that component ([Flexible subassemblies](#flexible-subassemblies-mitcad1793))
moves the component's joints for itself alone (its own values of them,
`drive_joint` with `occurrence`), so a joint before the group moved its
member there and left the group's other members behind. Now the group holds them in each Flexible occurrence of
its component too:

- **Held there.** At the group's point of the timeline, in each Flexible
  occurrence of its component (and on through the Flexible occurrences
  nested above it, mitcad#1805) where its members are not where the
  record puts them, each member after the first is held to the first as
  in the component's own solve, solved in the occurrence's parent with
  the joints brought in for that occurrence and the occurrence held where
  it is: what is free moves onto what the occurrence's own values hold
  (a member no joint of the component places follows the one a driven
  joint moved). Only that occurrence's parts move; the component's design
  and its other occurrences stay as they are. Where the members are
  together, nothing moves. From the group on, the members move as one
  there, as in the component.

- **Cannot hold there.** When the members cannot be put back in an
  occurrence, the group warns, naming the occurrence, as a joint does:
  `In Hinge:1, which is flexible, this does not hold: …`.

## Saving an assembly as a single body

- **What goes in.** Every visible solid body of the occurrence and of the
  components inside it (`Document::instances`: its light bulb, its
  occurrences' and its component's Bodies folder shown), placed as it is
  now: the evaluated placements at the timeline marker, which hold the
  joints' pose (a step of a motion study kept by `play_study`, a
  `drive_joint`) and flexible occurrences as they flex. A component placed
  more than once gives one solid for each placement. `solids` counts the
  bodies taken, a body placed twice twice.

## Positions of an assembly

```json
{"cmd": "drive_joint", "joint": "Slide", "values": {"tz": 40}}
{"cmd": "capture_assembly_position", "name": "Low"}
{"cmd": "drive_joint", "joint": "Slide", "values": {"tz": 120}}
{"cmd": "capture_assembly_position", "name": "High"}
{"cmd": "sketch.project", "sketch": "F9", "source": "F4:side(c1)", "body": "F4.b0",
 "occurrence": "O2", "position": "Low"}
{"cmd": "sketch.project", "sketch": "F9", "source": "F4:side(c1)", "body": "F4.b0",
 "occurrence": "O2", "position": "High"}
```

## Positions with flexible occurrences

- When the Position is evaluated (a projection in it) or shown
  (`show_assembly_position`), each such value becomes the occurrence's own
  value of the motion, as `drive_joint` with `occurrence` keeps it (held
  within the joint's limits; a free start a drag kept gives way), after
  the design's own joints are driven. The component's design and its
  other occurrences do not change.

## Motion studies and contact sets

- **Motions that stop at contact:** `drive_joint`, `drag_occurrence` and
  the `joint_drag` query, `play_study`, and the previews below. A motion
  is sampled from where it starts (Drive Joint and a study's straight
  path: every 5° of a turn and 1 mm of a slide, at most 64 samples; a
  drag: every 2 mm of the grabbed point, at most 16; a study's playback:
  every step), each sample the document's state with the joints driven
  there and recomputed (the joints solved as Drive Joint solves them, so
  constraints and other joints follow), and at the first sample with a
  contact the step before it is bisected 14 times: the motion stops at the
  last state without one. Values are held within the joints' limits.
  Without contact sets nothing is sampled.

- A stopped motion's answer has `contact`: `set`, `bodies` (each `body`,
  `name`, `occurrence` (path name), `path`), `fraction` (how far it went,
  0 to 1; not for drags) and `message` (`stopped at contact: Body2
  (Pin:1) and Body3 (Wall:1) in Contact1`). `drive_joint` also gives the
  message in `warnings` (a panel shows it) and keeps the value where it
  stopped as the joint's position (a number, not the expression given).

## Motion links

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
