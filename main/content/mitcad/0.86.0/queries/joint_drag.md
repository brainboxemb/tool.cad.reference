{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "joint_drag",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/joint_drag.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/joint_drag.json)

Joints \> Commands and queries

## Native reference text

Joints > Commands and queries

| Query | Fields | Result |
|---|---|---|
| `joint_drag` | `occurrence`, `point`, `target` or `ray` (as `drag_occurrence`) | `placements` (the occurrences that would move: `occurrence`, `name`, `transform` rows in the parent component), `values` (per joint uid of the parent component, its motions' values), `design` (each moved path from the root and its 4 x 4 `transform` in the design), inside a flexible occurrence also `flexed` and `flexible_values`; changes nothing |

### Joints > Commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_joint` | `kind`, `slide_axis`, `a`, `b` (origins; `occurrence` by uids or names from the component), `offset`, `angle`, `flip`, `limits`, `position`, `start` (where the free motions start, as the definition's; `{"tz": 0, "rz": 0}` puts a cylindrical joint's origins together as the Joint command does), `name`, `component` (the active one when left out) | `uid`, `name`, `parameters` (created), `state`, `solved` |
| `add_as_built_joint` | `kind`, `slide_axis`, `a`, `b` (occurrence paths), `origin`, `limits`, `position`, `name`, `component` | the same; `relative` recorded from the placements at the marker |
| `add_rigid_group` | `occurrences` (two or more, by uids, names or paths from the component: each down through the Flexible placements it lies in, mitcad#4009, keeping its own path: members at different levels make a group across levels, mitcad#4012), `name`, `component`; the members' placements at the marker are recorded (`relative`, mitcad#2946) | `uid`, `name` |
| `drive_joint` | `joint` (uid or name; of a shared name the only joint, [Feature names are not unique](#feature-names-are-not-unique-mitcad1107)), `values` (per motion a [value](#values), or null to take the position away) | `uid`, `parameters` (created), `state`, `values`; one undo step `Drive Joint1` |
| `drag_occurrence` | `occurrence` (uid, name or path; a path through a flexible occurrence drags in its parent, [Flexible subassemblies](#flexible-subassemblies-mitcad1793)), `point` (in the parent component's coordinates, moving with the occurrence; its origin when left out), `target` (a point), or instead `ray` (`origin`, `direction`: the pointer's ray, [Joint drags that follow the pointer](#joint-drags-that-follow-the-pointer-mitcad4053)) | as `joint_drag`; one undo step `Drag Pin:1` |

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

### Joints > Flexible subassemblies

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

- `joint_drag` (the preview while the pointer moves) is unchanged: the
  motion follows the drag within its limits. The `joints` query's
  `limits` give `"return_on_release": true` for such a motion.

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

## Joint drags that follow the pointer

`joint_drag` and `drag_occurrence` take the pointer's ray instead of a
`target` point: `ray` {`origin`, `direction`}, in the dragged occurrence's
parent component's coordinates (as `point`), `direction` any length but not
zero. One of `target` and `ray` is given (`give target or ray, not both`;
a ray without a direction or with a number that is not finite is refused:
`the ray must be finite and have a direction`).

```json
{"query": "joint_drag", "occurrence": "Component2:1", "point": [100, 75, 40],
 "ray": {"origin": [400, -200, 380], "direction": [-0.577, 0.577, -0.577]}}
```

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

## BUILD: drags and travel limits

- `joint_drag` and `drag_occurrence` solve those joints with each driven
  motion held at its value (its limits pinned there for the drag), so a
  drag of anything else moves no part of the frame, and a drag past a
  carriage's limit does not push its rail along its slot.
