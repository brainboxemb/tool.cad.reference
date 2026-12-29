{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "joint_drag",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/joint_drag.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/joint_drag.json)

Joints \> Joint drags

## Native reference text

Joints > Joint drags

| Query | Fields | Result |
|---|---|---|
| `joint_drag` | `occurrence` (uid, name or path from the root; a path through a flexible occurrence, `Hinge:1/Arm:1`, drags in its parent, for the flexible occurrence alone, [Flexible subassemblies](#flexible-subassemblies)), `point` (the grabbed point, in the parent component's coordinates, moving with the occurrence; its origin when left out), `from` (where the contact sets are checked from: the last answer's `reached` of the same drag; `point` when left out), and one of `target` (a point) and `ray` (`origin`, `direction`: the pointer's ray, [Drags that follow the pointer](#drags-that-follow-the-pointer)) | `placements` (the occurrences that would move: `occurrence`, `name`, `transform` rows in the parent component), `values` (per joint uid of the parent component, its motions' values), `design` (each moved path from the root and its 4 x 4 `transform` in the design), `reached` (where the grabbed point was pulled to), `contact` (where a contact set stopped it, as `drive_joint`'s without `fraction`); inside a flexible occurrence also `flexed` (per occurrence moved there: `flexible` (the flexible occurrence), `occurrence`, `name`, `transform`; `within`, the chain of flexible occurrences, outermost first, when nested) and `flexible_values` (per flexible occurrence, per joint uid, its motions' values); changes nothing |

### Joints > Joint commands and queries

- **Contact sets.** With contact sets, `drive_joint` (with or without
  `occurrence`), `drag_occurrence` and `joint_drag` move from where the
  joint is toward the values and stop where bodies of a set touch: the
  positions are then where it stopped (numbers) ([Motion studies and
  contact sets](#motion-studies-and-contact-sets)).

### Joints > Joint drags

| Command | Fields | Result |
|---|---|---|
| `drag_occurrence` | as `joint_drag` | as `joint_drag`; one undo step `Drag Pin:1`, none when nothing changes |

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

```json
{"query": "joint_drag", "occurrence": "Component2:1", "point": [100, 75, 40],
 "ray": {"origin": [400, -200, 380], "direction": [-0.577, 0.577, -0.577]}}
```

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

- `joint_drag` (the preview while the pointer moves): the motion follows
  the drag within its limits. The `joints` query's `limits` give
  `"return_on_release": true` for such a motion.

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

### Assembly constraints > How constraint sets recompute

- **Degrees of freedom and drags.** Constraint rows count in the degrees
  of freedom, `redundant` and `conflicting` (by the set's uid; an align
  of faces with an axis insert repeats the axes' direction: redundant, it
  holds) and hold while dragging (`joint_drag`, `drag_occurrence`: a value
  between limits moves with the drag and goes back to its rest value at
  the next recompute). A drag after which a constraint set that held
  would fail, recomputed in timeline order, moves nothing
  ([Commands and queries](#joint-commands-and-queries)).

### Flexible subassemblies > Free parts of a flexible occurrence

- **Drags.** Through the model API (`drag_occurrence`, `joint_drag`) such
  a part drags freely, for the flexible occurrence alone, as an
  occurrence with no joints in its parent component does; the
  application refuses both drags with a status message, as components
  move only through joints there.

### Flexible subassemblies > Driving, dragging and animating inside a flexible occurrence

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

### BUILD: profile assemblies > Drags and travel limits

- `joint_drag` and `drag_occurrence` solve those joints with each driven
  motion held at its value (its limits pinned there for the drag), so a
  drag of anything else moves no part of the frame, and a drag past a
  carriage's limit does not push its rail along its slot.
