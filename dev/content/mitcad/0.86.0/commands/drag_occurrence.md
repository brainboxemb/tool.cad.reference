{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "drag_occurrence",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/drag_occurrence.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/drag_occurrence.json)

Joints \> Commands and queries

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/drag_occurrence.json)

## Native command JSON Schema

Drags an occurrence as far as its joints let it. Result: what moved and the joints' values. Its reference: model\_reference \{"command": "drag\_occurrence"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drag_occurrence" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: a path from the root ("O1/O3", "Hinge:1/Arm:1") or a uid or name |  |
| ` from ` | ` array ` of (` number `) | No | Where the contact sets are checked from: the last joint\_drag answer's reached of the same drag; the point when left out: \[x, y, z\] in mm | minItems: ` 3 `; maxItems: ` 3 ` |
| ` point ` | ` array ` of (` number `) | No | The point dragged, on the occurrence; its origin when left out: \[x, y, z\] in mm | minItems: ` 3 `; maxItems: ` 3 ` |
| ` ray ` | ` object ` | No | The pointer's ray instead of target, in the occurrence's parent's coordinates: the point goes where the joints let it lie nearest the ray |  |
| ` target ` | ` array ` of (` number `) | No | Where the point is dragged to; give target or ray, not both: \[x, y, z\] in mm | minItems: ` 3 `; maxItems: ` 3 ` |


### Structure: ` from `

- ` Array item ` — ` number `

### Structure: ` point `

- ` Array item ` — ` number `

### Structure: ` ray `

- ` direction ` — ` array ` of (` number `) (required in this object): Its direction: \[x, y, z\] in mm; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` origin ` — ` array ` of (` number `) (required in this object): A point of the ray: \[x, y, z\] in mm; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Structure: ` target `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drag_occurrence",
    "occurrence": "Arm:1",
    "point": [
      50,
      0,
      0
    ],
    "target": [
      40,
      30,
      0
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Drags an occurrence as far as its joints let it. Result: what moved and the joints' values. Its reference: model_reference {\"command\": \"drag_occurrence\"}.",
  "examples": [
    {
      "cmd": "drag_occurrence",
      "occurrence": "Arm:1",
      "point": [
        50,
        0,
        0
      ],
      "target": [
        40,
        30,
        0
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drag_occurrence"
    },
    "from": {
      "description": "Where the contact sets are checked from: the last joint_drag answer's reached of the same drag; the point when left out: [x, y, z] in mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "occurrence": {
      "description": "The occurrence: a path from the root (\"O1/O3\", \"Hinge:1/Arm:1\") or a uid or name",
      "type": "string"
    },
    "point": {
      "description": "The point dragged, on the occurrence; its origin when left out: [x, y, z] in mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "ray": {
      "additionalProperties": false,
      "description": "The pointer's ray instead of target, in the occurrence's parent's coordinates: the point goes where the joints let it lie nearest the ray",
      "properties": {
        "direction": {
          "description": "Its direction: [x, y, z] in mm",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "origin": {
          "description": "A point of the ray: [x, y, z] in mm",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "origin",
        "direction"
      ],
      "type": "object"
    },
    "target": {
      "description": "Where the point is dragged to; give target or ray, not both: [x, y, z] in mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "occurrence"
  ],
  "title": "drag_occurrence",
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
| `drag_occurrence` | `occurrence` (uid, name or path; a path through a flexible occurrence drags in its parent, [Flexible subassemblies](#flexible-subassemblies-mitcad1793)), `point` (in the parent component's coordinates, moving with the occurrence; its origin when left out), `target` (a point), or instead `ray` (`origin`, `direction`: the pointer's ray, [Joint drags that follow the pointer](#joint-drags-that-follow-the-pointer-mitcad4053)) | as `joint_drag`; one undo step `Drag Pin:1` |

### Joints > Feature definitions

- `position`: per free motion of the kind, the value it is driven to (a
  [value](#values): `position.rz.position_angle`, `position.tz.position`),
  within its limits (checked like `rest`). `drive_joint` and
  `drag_occurrence` set it.

- `start` (mitcad#1745): per free motion of the kind, a number (mm,
  radians): where the motion is when the joint places its moving side,
  instead of the value nearest to where that side is. The application's
  Joint command writes 0 for every free motion of a new joint, so that the
  moving side goes where its origin meets the other at the offset and
  angle (a cylindrical joint's offset then moves it), and `drag_occurrence`
  writes the values a drag leaves its free motions at. Unused for a driven
  motion (its `position` or `rest`), for a joint that closes a loop
  (the solver iterates those from where the occurrences are) and when a
  later joint's solve places the joint again where it holds (it starts at
  the values it is at there, mitcad#2199); kept within
  the motion's limits. A joint without it (older designs, imports,
  `add_joint` without it) keeps its free motions nearest to where the
  moving side is, so that its offset along a free slide only shifts the
  slide's value.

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

- `drag_occurrence` keeps where `joint_drag` puts the occurrences: their
  own placements become the dragged ones, every driven motion that moved
  is driven to its new value (its `position` becomes the number), and a
  joint whose free motions moved keeps their new values as its `start`
  (mitcad#1745). The joints before the marker then reproduce the dragged
  placements. An occurrence a `move_occurrence` or `capture_position`
  before the marker places keeps its own placement: the drag is kept when
  the joints, with their start values, put it where the drag left it,
  else refused (`capture the position instead`).
  A drag after which a joint, as-built joint, rigid group, constraint set
  or motion link that held would fail, recomputed in timeline order,
  moves nothing (mitcad#1666): `Arm:1 was not moved: where the drag would
  leave it, AsBuiltJoint1 would no longer hold (AsBuiltJoint1:
  over-constrained: …)`. (An as-built joint whose motion origin is on
  another occurrence is one such: the drag cannot know that its axis
  moves with that occurrence.)

| Query | Fields | Result |
|---|---|---|
| `joints` | | `joints`: every joint and as-built joint in timeline order: `uid`, `name`, `type`, `kind`, `slide_axis` (sliders), `component`, `a` and `b` {`occurrence` (path name), `path` (uids)}, `motions`, `limits` (per motion `min`, `max`, `rest` as values), `position` (per driven motion its value), `status` and `error` (the feature's), `state` (`placed`, `satisfied`, or the status: `failed`, `suppressed`, `rolled_back`), `solved` (it holds at the marker), `message` (why not), `moved` (occurrences placed), `values` (per free motion, at the marker; null when the joint does not hold there), `within_limits`, `beyond_limits`, `frames` {`a`, `b`: `origin`, `x_axis`, `y_axis`, `z_axis` in the joint's component, at the marker; an as-built joint's motion frame as each side carries it}; `rigid_groups`: `uid`, `name`, `component`, `occurrences` (each member's occurrence, the last of its path), `paths` (the members' paths from the component, mitcad#4009), `names`, `active`, `status`, `error`; `dof`: per component with joint features, `component`, `total`, `overconstrained`, `redundant` and `conflicting` (joint uids), `units` (`occurrences` moving as one, `names`, `grounded`, `dof`, `mobile`, `joints`, `under` inside a flexible occurrence); `flexible` ([Flexible subassemblies](#flexible-subassemblies-mitcad1793)) |
| `joint_dof` | `occurrence` (uid, name or path) | in its parent component: `occurrence`, `name`, `component`, `grounded`, `group` (the occurrences moving with it), `dof`, `mobile`, `motions` (none when grounded, all six without joints, its joint's with one, null with more), `joints` (`uid`, `name`, `kind`, `other`, `motions`) |
| `joint_drag` | `occurrence`, `point`, `target` or `ray` (as `drag_occurrence`) | `placements` (the occurrences that would move: `occurrence`, `name`, `transform` rows in the parent component), `values` (per joint uid of the parent component, its motions' values), `design` (each moved path from the root and its 4 x 4 `transform` in the design), inside a flexible occurrence also `flexed` and `flexible_values`; changes nothing |
| `joint_frame` | `occurrence` (a path from `component`, uids or names; empty: its own geometry), `geometry`, `frame_override`, `component` (the root when left out) | the frame the origin gives at the marker, placed by the path into `component`'s coordinates: `origin`, `x_axis`, `y_axis`, `z_axis`; `component` (the one the path ends in) and `local` (the frame in its coordinates); refused for geometry of another component than the path's |

- `joint_drag` pulls `point` toward `target` while every joint in effect
  at the marker in the occurrence's parent component holds (driven
  motions follow like free ones, limits hold), moving the other units as
  little as possible: as near as the joints let it. A grounded
  occurrence does not drag (`Crank:1 is grounded`). The joints BUILD
  placed its parts with keep their driven values, and a part BUILD placed
  does not drag (`Arm:1 stays where it was placed: move it with
  Placement`), but a carriage on its rail (*BUILD: drags and travel
  limits*, mitcad#2088). For a UI's drag
  preview: call it per pointer position, then `drag_occurrence` on
  release.

### Joints > Flexible subassemblies

```json
{"cmd": "set_occurrence_flexible", "occurrence": "Hinge:1"}
{"cmd": "drive_joint", "joint": "Joint1", "occurrence": "Hinge:1", "values": {"rz": "90 deg"}}
{"cmd": "drag_occurrence", "occurrence": "Hinge:1/Arm:1", "point": [50, 0, 0], "target": [0, 50, 0]}
```

- **Free parts** (mitcad#2016). In a flexible occurrence, an occurrence
  placed in its component that the component's joints, rigid groups and
  grounding do not place is free in the parent: a unit of its own there
  too (with what a rigid group of the component ties to it), which the
  parent's joints place alone. So a Gantry with a Carriage and two
  joiners and no joints of its own, made flexible, takes one rigid joint
  of the parent from each joiner to a rail carriage: each joiner moves
  onto its rail carriage, the Carriage stays where the Gantry places it,
  and a rigid group of the Carriage and a joiner moves the two together.
  With no joint of the parent on it, a free part stays where the
  component places it (or where a drag left it). Through the model API
  (`drag_occurrence`, `joint_drag`) such a part drags freely, for the
  flexible occurrence alone, as an occurrence with no joints in its parent
  component does (mitcad#2017); the application refuses both drags with a
  status message, as components move only through joints there
  (mitcad#150). The
  parent's `dof` lists the free parts (`names`, `under`, six motions each
  while nothing holds them), so loose parts show and can be tied by a
  rigid group or joints. A joint of the parent that works against an
  inner rigid group fails naming the group among the joints (`… and
  RigidGroup1 work against each other and cannot all hold`), the group's
  parts its places; one against an inner joint names both joints.
  The design file keeps it as the occurrence's `flexible` `free_parts`
  (true). A flexible occurrence saved before (0.63.0 and earlier) has
  none: a joint of the parent on a part its component's joints do not
  place moves the whole occurrence there, as it did, so such designs open
  with the same positions; made rigid and flexible again it has free
  parts. A drag (`drag_occurrence`) keeps where it leaves a free part as
  the flexible occurrence's own `placements` (`path` of uids from it
  through nested flexible occurrences to the part, and its `transform` in
  the component it is placed in, `linear` rows and `translation`), from which the
  joints solve as from an occurrence's own placement; the component's
  design and its other occurrences do not change. They follow the parts
  by uid (a part added, a component renamed, a linked design read again);
  one whose part is gone is left out without an error, and the design file
  no longer has it. A `move_occurrence` of the component that moves a free
  part moves it from there too, for the flexible occurrence as for the
  component's own placement of it (mitcad#2025): a kept placement is where
  the part is before those Moves, so the part follows a Move as it is
  edited and goes back to its kept placement when the Move is suppressed
  or deleted. When the joints of the parent that place a free part
  go with what they are joined to (`delete_occurrence`, `delete_feature`
  with `dependents`, `build_remove`), the part stays where they left it,
  kept the same way (mitcad#2017, `Document::held_free_parts`), as an
  occurrence of the parent keeps its pose then (mitcad#1811, mitcad#1820);
  undo brings the joints back and drops it. A joint deleted by itself lets
  the part go back, as it does for an occurrence of the parent: where a
  drag left it, else where its component places it.

- **Dragging inside it.** `joint_drag` and `drag_occurrence` with a path
  from the root whose last occurrence is inside a flexible occurrence
  and moved by its component's joints (`Hinge:1/Arm:1`) drag in the
  flexible occurrence's parent, the points still in the dragged
  occurrence's parent's coordinates; inside nested ones, in the
  outermost one's parent. The answer has besides `placements`
  `flexed` (`flexible`, `occurrence`, `name`, `transform` rows in the
  flexible occurrence's component; nested, also `within`, the chain of
  flexible occurrences, outermost first) and `flexible_values` (per flexible
  occurrence, per joint uid, the values). Every drag answers `design` too:
  the occurrences the drag shows elsewhere, each `path` of uids from the
  root with its `transform` (4 x 4 in the design), as a preview's
  `placements`. `drag_occurrence` keeps a flexible occurrence's moved
  values as its own: a driven motion's as its position, a free one's as
  where it starts.

### Joints > Placements kept rigid

(mitcad#1664.) An occurrence's own placement is always a rotation and a
translation, also after many drags:

- The joint solver's placements (at each recompute, `joint_drag`) and the
  placements `drag_occurrence` keeps are made rotations and translations
  first: one whose orthonormality products (`Mᵀ·M` against the identity)
  are off by more than rounding (1e-15) is replaced by its nearest
  rotation (the orthogonal factor of its polar decomposition), the
  translation kept. (mitcad#1666: each solve that places an occurrence
  from a frame a little off doubles how far off the result is, so
  placements kept anywhere up to 1e-9 off crept there drag after drag; a
  product of two such, as a body is seen from another occurrence, then
  failed the geometry's rigid test, and its circular edges became
  B-splines that joints could not use.) `drag_occurrence` answers with
  the placements it kept. A placement with no rotation near it (off by
  more than 1e-3, a mirror, a scale, not finite) moves nothing: `the
  joints would place Arm:1 by a transform that is not a rotation and a
  translation; nothing was moved`.

## Assembly constraints

- **Recompute.** At its point of the timeline the rows are solved with
  the joints and constraints in effect before it in the same component
  that share moving units with them, exactly as a joint is ([What
  recompute does](#what-recompute-does)): constraints place their free
  side first by the smallest motion that makes each row hold, join
  nothing, and leave the rest to the iteration; a row whose sides cannot
  move only holds or fails (`row 1 (align): neither side can move (Pin:1
  is grounded, and Plate:1 is grounded) and the constraint does not
  hold`, with the occurrences' places). Contradictions name
  rows: `over-constrained: Joint1 and Constraint2 row 1 (align) cannot
  all hold`, a value at its rest `(at its offset)`. Constraint rows count
  in the degrees of freedom, `redundant` and `conflicting` (by the set's
  uid; an align of faces with an axis insert repeats the axes' direction:
  redundant, it holds) and hold while dragging (`joint_drag`,
  `drag_occurrence`: a value between limits moves with the drag and goes
  back to its rest value at the next recompute).

## Joints: return to the rest value on release

A joint's `limits` take `return_on_release` per free motion (default
false): the motion follows a drag within its limits, and when the drag
lets go (`drag_occurrence`) it goes back to its `rest` value instead of
keeping where the drag left it, like a spring-loaded slide. It needs a
`rest` value (`limits of tz: returning on release needs a rest value`
otherwise); a constraint set's row limits do not take it.

- `drag_occurrence` keeps no `position` for a motion that returns and the
  drag moved off its driven value (by more than 1e-6), and takes away a
  `position` the joint had for it (one left by an earlier drag or
  `drive_joint`), so the motion is at its `rest` value; a flexible
  occurrence's own position for it is taken away the same way. A motion
  the drag did not move keeps its position. The answer's `values` give
  the rest value for it.

## Contact-checked drags that stay responsive

A drag checked against active contact sets
([Contact sets](commands-2.md), mitcad#454) goes on from where its last
preview ended instead of sampling the whole way from the grabbed point
again at every mouse move and at the release:

- `joint_drag` and `drag_occurrence` take an optional `from` (in the
  parent component's coordinates, as `point` and `target`): the point the
  grabbed point was last pulled to without a contact. The motion is
  sampled from `from` to `target` (every 2 mm, at most 16 samples, the
  step before a contact bisected as before), so a mouse move or a release
  that comes soon after a preview checks one or two samples. Left out, it
  is `point` (the whole way, as before). Pairs that already pass through
  each other where the drag starts (the placements at the marker) are
  still left out; the start is now asked only of the pairs that pass
  through each other at a sample, so a clear way costs one overlap check
  per sample and pair whose boxes meet.

```json
{"query": "joint_drag", "occurrence": "Pinion:1", "point": [30, 30, 15], "from": [28.7, 35, 15], "target": [26, 39, 15]}
{"cmd": "drag_occurrence", "occurrence": "Pinion:1", "point": [30, 30, 15], "from": [26, 39, 15], "target": [25, 40, 15]}
```

The application's drag previews are `joint_drag` queries run off the UI
thread (`app/COMMANDS.md`, "Contact-checked drags").

## Drags start where the components are shown

`joint_drag` and `drag_occurrence` start from the placements at the
marker, the pose the design shows. When a joint or constraint row the
drag holds (those in effect in the component the drag is solved in) does
not hold there, for example a slider whose side a later alignment moved
off it, or alignments that contradict each other, the drag solver would
jump to another pose of the joints at the first move, before any
travel. Such a drag is refused before it moves anything, naming the
joints and rows that do not hold:

```json
{"query": "joint_drag", "occurrence": "Cap:1", "point": [1, 0, 7.584], "target": [1, 0, 7.584]}
```

refused with `Cap:1 cannot be dragged: Joint1, Constraint1 row 1
(align) and Constraint3 row 1 (align) do not hold together where the
components are, so the drag would make them jump; edit or suppress one
of them` (one name: `… Joint1 does not hold where the components are …
edit or suppress what conflicts with it`). The check asks the solver for
a drag without travel (the grabbed point pulled to itself) only when a
relation does not hold, and refuses when that drag would move an
occurrence by more than 0.01 mm or 1e-5 in its rotation's entries (the
model's geometric tolerance): rounding of a joint that holds to a few
micrometres does not refuse. `drag_occurrence` refuses with the same
text, with no undo step and nothing moved.

A successful `drag_occurrence` keeps what its preview showed: after the
recompute in timeline order, every occurrence the drag moved (also one
no `move_occurrence` or `capture_position` places) must be where the drag
left it, within the same tolerance, else the drag is refused atomically
(no undo step, every placement and feature as before), naming the joints
and rows on the moved occurrences that do not hold:
`Cap:1 was not moved: recomputed in timeline order, Joint1 would not
hold, and Cap:1 would not stay where the drag leaves it`. Motions that
return on release (`return_on_release`, mitcad#2812) are exempt: they put
what they move at their rest values instead. Joint limits, contact stops,
cancellation and the drag's single undo step are unchanged.

## The release check covers flexible occurrences

The release check of "Drags start where the components are shown"
(mitcad#3345) also covers the occurrences inside flexible occurrences
that the drag moved: after the recompute in timeline order, each must be
where the preview showed it for its chain of flexible occurrences (0.01
mm, 1e-5 in its rotation's entries), as each moved top-level occurrence
must, else `drag_occurrence` is refused atomically (no undo step, every
placement, joint value and flexible occurrence's own values as before).
An occurrence inside a flexible occurrence that only constraint rows
hold, for example, has no joint value that keeps where the drag leaves it: the
recompute puts it back where it is placed, and its release is refused
with `Puck:1 was not moved: recomputed in timeline order, the joints
would not keep Holder:1/Puck:1 where the drag leaves it` (the moved
occurrence named by its path). One that the flexible occurrence's own
joint values (or the place it keeps for a free part) put where the drag
left it is kept, in one undo step.

## Assembly Pose

- **Joints and constraints take precedence:** a pose is only where a
  recompute starts an occurrence. A joint or constraint placed on it moves
  it as always, its free motions staying where the pose put them (the
  solver's start); its limits hold. A drag of a joined occurrence
  (`drag_occurrence`) keeps where it leaves it as its own placement and
  takes its pose away.

## Drags of an occurrence whose sketch lies on another component

`drag_occurrence` (see *Joints*, mitcad#1745) no longer writes the own
placement of an occurrence when a feature before its first joint reads
that placement through linked geometry: a sketch on a face of another
component (its `plane_link`), a linked projection, or another link whose
source or target path goes through the occurrence (past the part both
paths share). That placement places the linked geometry in the
occurrence's component (`T = placement(target)⁻¹ · placement(source)`,
mitcad#100), so writing it moved the sketch, and the body made from it,
the other way in the component; the joint then placed the occurrence
elsewhere than the drag left it and the release was refused, the
occurrence snapping back. Such an occurrence now keeps its own placement,
as one a `move_occurrence` places does: the joint keeps the drag's free
motions as its `start` values and places it where the drag left it, and
the release check refuses the drag, naming the joints that would not hold,
when the recompute in timeline order puts it elsewhere. This applies when
that first joint is a Joint (an as-built joint or a constraint set takes
where the occurrence is from its own placement, which the drag still
writes). The linked sketch stays where it is in its component, the saved
design keeps the joint's start values, and undo and redo bring the poses
back.

## Constraint rows a later Move moves off

A move along a direction the row leaves free, a move of an occurrence
both sides are in (the sub-assembly that holds both), a move that puts
the side back, and a copy of an occurrence (`copy_occurrence`, which is
not on the row) leave the set healthy. Undo, suppressing the feature,
moving it before the set (the set then places the occurrences after it)
and reopening the design follow, as each recompute checks again. A drag
(`drag_occurrence`) is not such a feature and is unchanged: it keeps the
joints and constraint sets or is refused. Joints have their own warning
for an occurrence a later Move or captured position places again
(`… is placed again by a move later in the timeline …`); rows brought
into a flexible occurrence's solve are not checked here.

## Joint drags that follow the pointer

`joint_drag` and `drag_occurrence` take the pointer's ray instead of a
`target` point: `ray` {`origin`, `direction`}, in the dragged occurrence's
parent component's coordinates (as `point`), `direction` any length but not
zero. One of `target` and `ray` is given (`give target or ray, not both`;
a ray without a direction or with a number that is not finite is refused:
`the ray must be finite and have a direction`).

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

## Mount frames

The part goes into the active component as without `mount`, placed where
its frame meets the target face to face, and a joint of the frame's
`joint` is made in the active component: `a` the new occurrence's frame,
`b` the target, `flip` true, `angle` and `offset` the values given, its
free motions driven at 0 (`position`) there. So the part moves with what
it stands on (a planar joint does not slide when its face moves) and a
drag still moves it as the joint lets it (`drag_occurrence` drives the
new values). One undo step, `Insert <name>`.

## BUILD: drags and travel limits

- `joint_drag` and `drag_occurrence` solve those joints with each driven
  motion held at its value (its limits pinned there for the drag), so a
  drag of anything else moves no part of the frame, and a drag past a
  carriage's limit does not push its rail along its slot.
