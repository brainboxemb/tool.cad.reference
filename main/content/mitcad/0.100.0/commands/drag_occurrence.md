{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drag_occurrence",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drag_occurrence.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drag_occurrence.json)

Joints \> Joint drags

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drag_occurrence.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Joints > Joint drags

| Command | Fields | Result |
|---|---|---|
| `drag_occurrence` | as `joint_drag` | as `joint_drag`; one undo step `Drag Pin:1`, none when nothing changes |

#### Joints > Joint features > Joint feature: joint

- **`position`.** Per free motion of the kind, the value it is driven to
  (a [value](core.md#values): `position.rz.position_angle`,
  `position.tz.position`), within its limits (checked like `rest`: `the
  position of rz is outside its limits`). `drive_joint` and
  `drag_occurrence` set it.

- **`start`.** Per free motion of the kind, a number (mm, radians): where
  the motion is when the joint places its moving side, instead of the
  value nearest to where that side is. The application's Joint command
  writes 0 for every free motion of a new joint, so that the moving side
  goes where its origin meets the other at the offset and angle (a
  cylindrical joint's offset then moves it), and `drag_occurrence` writes
  the values a drag leaves its free motions at. Unused for a driven
  motion (its `position` or `rest`), for a joint that closes a loop (the
  solver iterates those from where the occurrences are) and when a later
  joint's solve places the joint again where it holds (it starts at the
  values it is at there); kept within the motion's limits. A joint
  without it (designs saved without it, imports, `add_joint` without it) keeps its
  free motions nearest to where the moving side is, so that its offset
  along a free slide only shifts the slide's value.

### Joints > Joint commands and queries

- **Contact sets.** With contact sets, `drive_joint` (with or without
  `occurrence`), `drag_occurrence` and `joint_drag` move from where the
  joint is toward the values and stop where bodies of a set touch: the
  positions are then where it stopped (numbers) ([Motion studies and
  contact sets](#motion-studies-and-contact-sets)).

### Joints > Joint drags

```json
{"cmd": "drag_occurrence", "occurrence": "Rocker:1", "point": [130, 0, 0], "target": [140, -10, 0]}
{"cmd": "drag_occurrence", "occurrence": "Hinge:1/Arm:1", "point": [50, 0, 0], "target": [0, 50, 0]}
```

- **`joint_drag`** pulls `point` toward `target` while every joint in
  effect at the marker in the occurrence's parent component holds (driven
  motions follow like free ones, limits hold), moving the other units as
  little as possible: as near as the joints let it. For a UI's drag
  preview: call it per pointer position, then `drag_occurrence` on
  release. The application's drag previews are `joint_drag` queries run
  off the UI thread (`app/COMMANDS.md`, "Contact-checked drags").

#### Joints > Joint drags > What a drag keeps

`drag_occurrence` keeps where `joint_drag` puts the occurrences:

- Their own placements become the dragged ones, each made a rotation and
  a translation (a placement with no rotation near it moves nothing);
  every driven motion that moved is driven to its new value (its
  `position` becomes the number), and a joint whose free motions moved
  keeps their new values as its `start`. The joints before the marker
  then reproduce the dragged placements. A drag of a joined occurrence
  takes its Assembly Pose away ([Assembly Pose](#assembly-pose)).

- **Placed by a feature.** An occurrence a `move_occurrence` or
  `capture_position` before the marker places keeps its own placement:
  the drag is kept when the joints, with their start values, put it where
  the drag left it, else refused (`Pin:1 is placed by Move1 in the
  timeline; capture the position instead`).

- **Placement read by linked geometry.** An occurrence whose own
  placement a feature before its first joint reads through linked
  geometry keeps its own placement too: a sketch on a face of another
  component (its `plane_link`), a linked projection, or another link
  whose source or target path goes through the occurrence (past the part
  both paths share). That placement places the linked geometry in the
  occurrence's component (`T = placement(target)⁻¹ ·
  placement(source)`), so writing it would move the sketch, and the body
  made from it, the other way in the component. The joint keeps the
  drag's free motions as its `start` values and places the occurrence
  where the drag left it, and the release check refuses the drag, naming
  the joints that would not hold, when the recompute in timeline order
  puts it elsewhere. This applies when that first joint is a Joint (an
  as-built joint or a constraint set takes where the occurrence is from
  its own placement, which the drag writes). The linked sketch stays
  where it is in its component, the saved design keeps the joint's start
  values, and undo and redo bring the poses back. Code:
  `core/model/src/document/joints.rs` (`drag_occurrence_from`,
  `own_placement_linked`). Tests:
  `core/model-tests/joints/src/linked_sketch_drag_3596_tests.rs` (a block
  sketched on the grounded block's top face, with and without a Move of
  the grounded block between the sketch and the joint: drags along x, y
  and out of the plane kept at release, on recompute and reopened; the
  grounded block does not drag; a block sketched on its own plane drags)
  and `cli.planar_drag_linked_sketch_reported`
  (`tools/cli/planar-drag-linked-sketch-reported-test.cmake`, the reported
  design under `MITCAD_MITCAD_REPORTED`, skipped without it).

- **Relations that would fail.** A drag after which a joint, as-built
  joint, rigid group, constraint set or motion link that held would fail,
  recomputed in timeline order, moves nothing: `Arm:1 was not moved:
  where the drag would leave it, AsBuiltJoint1 would no longer hold
  (AsBuiltJoint1: over-constrained: …)`. (An as-built joint whose motion
  origin is on another occurrence is one such: the drag cannot know that
  its axis moves with that occurrence.)

- **The release keeps what the preview showed.** After the recompute in
  timeline order, every occurrence the drag moved (also one no
  `move_occurrence` or `capture_position` places, and one inside a
  flexible occurrence) must be where the drag left it, within the model's
  geometric tolerance (0.01 mm, 1e-5 in its rotation's entries), else the
  drag is refused atomically (no undo step, every placement and feature
  as it was), naming the joints and rows on the moved occurrences that do
  not hold: `Cap:1 was not moved: recomputed in timeline order, Joint1
  would not hold, and Cap:1 would not stay where the drag leaves it`
  (several: `… Joint1 and Joint2 would not hold together, and …`; none
  found: `… the joints would not keep Cap:1 where the drag leaves it`).
  Motions that return on release are exempt: they put what they move at
  their rest values instead. Joint limits and contact stops hold, a
  cancel changes nothing, and a kept drag is a single undo step.

#### Joints > Joint drags > Drags start where the components are shown

`joint_drag` and `drag_occurrence` start from the placements at the
marker, the pose the design shows. When a joint or constraint row the
drag holds (those in effect in the component the drag is solved in) does
not hold there, for example a slider whose side a later alignment moved
off it, or alignments that contradict each other, the drag solver would
jump to another pose of the joints at the first move, before any travel.
Such a drag is refused before it moves anything, naming the joints and
rows that do not hold:

```json
{"query": "joint_drag", "occurrence": "Cap:1", "point": [1, 0, 7.584], "target": [1, 0, 7.584]}
```

refused with `Cap:1 cannot be dragged: Joint1, Constraint1 row 1 (align)
and Constraint3 row 1 (align) do not hold together where the components
are, so the drag would make them jump; edit or suppress one of them` (one
name: `… Joint1 does not hold where the components are, so the drag would
make them jump; edit or suppress what conflicts with it`). The check asks
the solver for a drag without travel (the grabbed point pulled to itself)
only when a relation does not hold, and refuses when that drag would move
an occurrence by more than 0.01 mm or 1e-5 in its rotation's entries (the
model's geometric tolerance): rounding of a joint that holds to a few
micrometres does not refuse. `drag_occurrence` refuses with the same text,
with no undo step and nothing moved. The app's drag preview shows the
refusal in the status bar, as other refused drags (app/COMMANDS.md,
"Drags start where the components are shown").

#### Joints > Joint drags > Drags that follow the pointer

`joint_drag` and `drag_occurrence` take the pointer's ray instead of a
`target` point: `ray` {`origin`, `direction`}, in the dragged
occurrence's parent component's coordinates (as `point`), `direction` any
length but not zero. One of `target` and `ray` is given; a ray without a
direction or with a number that is not finite is refused (`the ray must
be finite and have a direction`).

#### Joints > Joint drags > Contact-checked drags

A drag checked against active contact sets ([Motion studies and contact
sets](#motion-studies-and-contact-sets)) stops where bodies of a set
touch, and goes on from where its last preview ended rather than sampling
the whole way from the grabbed point at every mouse move and at the
release:

```json
{"query": "joint_drag", "occurrence": "Pinion:1", "point": [30, 30, 15], "from": [28.7, 35, 15], "target": [26, 39, 15]}
{"cmd": "drag_occurrence", "occurrence": "Pinion:1", "point": [30, 30, 15], "from": [26, 39, 15], "target": [25, 40, 15]}
```

Tests: `core.model.joints` (`contact_drag_3048_tests.rs`: a gear pair in
a contact set whose boxes meet while the solids stay clear, dragged
through as one undo step with one overlap check per sample from `from`;
a drag from `from` into a wall stopping at it with `reached` there; a
cancel during the release's check leaving the placements and the undo
history as they were), `tools/ui-contact-drag-test.sh`.

#### Joints > Joint drags > Return to the rest value on release

A motion whose limit has `return_on_release` ([Joint feature:
joint](#joint-feature-joint)) follows a drag within its limits, and when
the drag lets go (`drag_occurrence`) it goes back to its `rest` value
instead of keeping where the drag left it, like a spring-loaded slide.

- `drag_occurrence` keeps no `position` for a motion that returns and the
  drag moved off its driven value (by more than 1e-6), and takes away a
  `position` the joint had for it (one left by an earlier drag or
  `drive_joint`), so the motion is at its `rest` value; a flexible
  occurrence's own position for it is taken away the same way. A motion
  the drag did not move keeps its position. The answer's `values` give
  the rest value for it.

### Assembly constraints > How constraint sets recompute

- **Degrees of freedom and drags.** Constraint rows count in the degrees
  of freedom, `redundant` and `conflicting` (by the set's uid; an align
  of faces with an axis insert repeats the axes' direction: redundant, it
  holds) and hold while dragging (`joint_drag`, `drag_occurrence`: a value
  between limits moves with the drag and goes back to its rest value at
  the next recompute). A drag after which a constraint set that held
  would fail, recomputed in timeline order, moves nothing
  ([Commands and queries](#joint-commands-and-queries)).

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

- **Not checked here.** A drag (`drag_occurrence`) is not such a
  feature: it keeps the joints and constraint sets or is refused. Joints
  have their own warning for an occurrence a later Move or captured
  position places again (`… is placed again by a move later in the
  timeline …`, [What recompute does](#what-recompute-does)); rows
  brought into a flexible occurrence's solve are not checked here.

### Flexible subassemblies > Making an occurrence flexible

Driving and dragging inside it: `drive_joint` and `drag_occurrence` with
`occurrence` ([Joint commands and queries](#joint-commands-and-queries),
[Joint drags](#drags-start-where-the-components-are-shown)).

### Flexible subassemblies > Free parts of a flexible occurrence

- **Drags.** Through the model API (`drag_occurrence`, `joint_drag`) such
  a part drags freely, for the flexible occurrence alone, as an
  occurrence with no joints in its parent component does; the
  application refuses both drags with a status message, as components
  move only through joints there.

- **Kept placements.** A drag (`drag_occurrence`) keeps where it leaves a
  free part as the flexible occurrence's own `placements` (`path` of uids
  from it through nested flexible occurrences to the part, and its
  `transform` in the component it is placed in, `linear` rows and
  `translation`), from which the joints solve as from an occurrence's own
  placement; the component's design and its other occurrences do not
  change. They follow the parts by uid (a part added, a component
  renamed, a linked design read again); one whose part is gone is left
  out without an error and is not written to the design file.

### Flexible subassemblies > Motion inside a flexible occurrence

The rows of `drive_joint`, `drag_occurrence`, `joint_drag` and
`joint_poses` are under [Commands and queries](#joint-commands-and-queries)
and [Animate Joint's frames](#animate-joints-frames); inside a
flexible occurrence they work as follows.

- **Dragging inside it.** `joint_drag` and `drag_occurrence` with a path
  from the root whose last occurrence is inside a flexible occurrence and
  moved by its component's joints (`Hinge:1/Arm:1`) drag in the flexible
  occurrence's parent, the points still in the dragged occurrence's
  parent's coordinates; inside nested ones, in the outermost one's
  parent. The answer has besides `placements` `flexed` (`flexible`,
  `occurrence`, `name`, `transform` rows in the flexible occurrence's
  component; nested, also `within`, the chain of flexible occurrences,
  outermost first) and `flexible_values` (per flexible occurrence, per
  joint uid, the values). Every drag answers `design` too: the
  occurrences the drag shows elsewhere, each `path` of uids from the root
  with its `transform` (4 x 4 in the design), as a preview's
  `placements`. `drag_occurrence` keeps a flexible occurrence's moved
  values as its own: a driven motion's as its position, a free one's as
  where it starts.

### Flexible subassemblies > The drag release check in flexible ones

The release check of `drag_occurrence` ([Drags start where the
components are shown](#drags-start-where-the-components-are-shown))
covers the occurrences inside flexible occurrences that the drag moved:
after the recompute in timeline order, each must be where the preview
showed it for its chain of flexible occurrences (0.01 mm, 1e-5 in its
rotation's entries), as each moved top-level occurrence must, else
`drag_occurrence` is refused atomically (no undo step, every placement,
joint value and flexible occurrence's own values unchanged).

### Flexible subassemblies > Placements kept rigid

An occurrence's own placement is always a rotation and a translation,
also after many drags:

- The joint solver's placements (at each recompute, `joint_drag`) and the
  placements `drag_occurrence` keeps are made rotations and translations
  first: one whose orthonormality products (`Mᵀ·M` against the identity)
  are off by more than rounding (1e-15) is replaced by its nearest
  rotation (the orthogonal factor of its polar decomposition), the
  translation kept. A solve that places an occurrence from a frame a
  little off doubles how far off the result is, so without this
  placements would drift drag after drag. `drag_occurrence` answers with
  the placements it kept. A placement with no rotation near it (off by
  more than 1e-3, a mirror, a scale, not finite) moves nothing: `the
  joints would place Arm:1 by a transform that is not a rotation and a
  translation; nothing was moved`.

### Assembly poses and positions > Assembly Pose

- **Not the design:** a pose is no undo step and no timeline feature, no
  file keeps it, and the design stays saved (`modified` false). `undo` and
  `redo` keep the poses as they are, but for what their own step did to
  them: a component whose deletion is undone comes back where it was posed,
  and an undone `drag_occurrence` gives back the pose it took. The poses
  drags gave have a history of their own
  ([The history of drag poses](#the-history-of-drag-poses)). The occurrence's own placement
  (`transform`, what the file keeps) stays. Each command recomputes the
  design from the start with the poses and gives it a new revision; a
  cancelled recompute puts the poses back.

- **Joints and constraints take precedence:** a pose is only where a
  recompute starts an occurrence. A joint or constraint placed on it moves
  it as always, its free motions staying where the pose put them (the
  solver's start); its limits hold. A drag of a joined occurrence
  (`drag_occurrence`) keeps where it leaves it as its own placement and
  takes its pose away.

### Motion studies and contact sets > Motion studies, contact sets and contact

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

## Movement levels of components

**What is refused** (a model check, not a policy violation, so
`new_violations` does not list it):

- with `joints` or `play`: a new Move/Copy (`MoveOccurrence`) or Capture
  Position of a component that was placed before the step, an edit of an
  existing one (its definition or the values of its parameters),
  `set_occurrence_transform` of such a component (one at a time in
  `set_occurrence_transforms`), and a `drag_occurrence` that would write
  the placement of a component that no joint, assembly constraint or
  rigid group holds;

## The history of drag poses

- `drag_occurrence` released where it started (under 0.1 µm) makes no undo
  step.

## Mount frames

The part goes into the active component as without `mount`, placed where
its frame meets the target face to face, and a joint of the frame's
`joint` is made in the active component: `a` the new occurrence's frame,
`b` the target, `flip` true, `angle` and `offset` the values given, its
free motions driven at 0 (`position`) there. So the part moves with what
it stands on (a planar joint does not slide when its face moves) and a
drag still moves it as the joint lets it (`drag_occurrence` drives the
new values). One undo step, `Insert <name>`.

### BUILD: profile assemblies > Drags and travel limits

- `joint_drag` and `drag_occurrence` solve those joints with each driven
  motion held at its value (its limits pinned there for the drag), so a
  drag of anything else moves no part of the frame, and a drag past a
  carriage's limit does not push its rail along its slot.
