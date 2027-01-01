{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "joint_holder",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/joint_holder.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/joint_holder.json)

Joints \> The component that holds the picks

## Native reference text

Joints > The component that holds the picks

| Query | Fields | Result |
|---|---|---|
| `joint_holder` | `occurrences` (two or more: each pick's occurrence path from the root, uids or names; `""` for the root's own geometry), `component` (the one compared with it; the active one when left out) | `component` (the holder's uid) and `name`, `path` (the occurrence path from the root that places it, uids; `""` for the root), `active` and `active_name` (the component compared), `relation`, `picks` (per pick, in order: `path` from the holder, `top` the holder's top-level occurrence it lies in, null for the holder's own geometry, `occurrence` its name, `name` its component's name, the holder's for its own geometry), with `inside` also `whole` (a component name) and `whole_occurrence`; `error` when no joint joins the picks even there; `editable`, `linked`, `linked_name` and `flexible` ([The holder in a linked design](#the-holder-in-a-linked-design)) |

### Joints > The component that holds the picks

A joint, an as-built joint, a rigid group or a constraint set moves,
joins or holds only the units of its own component. Made in a
sub-assembly, it cannot place that sub-assembly in its parent; made in
the parent (`add_feature`'s or `add_joint`'s `component`), the same joint
moves the sub-assembly's occurrence whole, its own joints and rigid
groups kept ([What a joint moves in a
sub-assembly](#what-a-joint-moves-in-a-sub-assembly)). The `joint_holder`
query finds the lowest component that holds every pick, so that the
application can offer it (app/COMMANDS.md and app/COMMANDS-2.md, "The
component that holds the picks"):

| Query | Fields | Result |
|---|---|---|
| `joint_holder` | `occurrences` (two or more: each pick's occurrence path from the root, uids or names; `""` for the root's own geometry), `component` (the one compared with it; the active one when left out) | `component` (the holder's uid) and `name`, `path` (the occurrence path from the root that places it, uids; `""` for the root), `active` and `active_name` (the component compared), `relation`, `picks` (per pick, in order: `path` from the holder, `top` the holder's top-level occurrence it lies in, null for the holder's own geometry, `occurrence` its name, `name` its component's name, the holder's for its own geometry), with `inside` also `whole` (a component name) and `whole_occurrence`; `error` when no joint joins the picks even there; `editable`, `linked`, `linked_name` and `flexible` ([The holder in a linked design](#the-holder-in-a-linked-design)) |

- `relation`: `same` (the compared component is the holder), `inside`
  (it is placed under the pick of `whole_occurrence`: a joint made in it
  moves only its own parts, one made in the holder moves `whole` as a
  whole), `above` (it holds the holder: every pick lies in one of its
  top-level occurrences, which a joint made in it moves only whole) or
  `apart`.

- `error`, in words: every pick on one occurrence (`both picks are on
  Pin:1: a joint joins two different components`). A rigid group that
  joins both sides in the holder is not found here: the joint's recompute
  says so (`both sides move as one (a rigid group joins …)`).

- Refused: fewer than two picks, a path that does not lead from the root
  (`no occurrence Frame:1/X`).

```json
{"query": "joint_holder", "occurrences": ["Roller:1/Shaft:1", "Frame:1"]}
{"component": "C0", "name": "Root", "path": "", "active": "C1", "active_name": "Roller",
 "relation": "inside", "whole": "Roller", "whole_occurrence": "O1",
 "picks": [{"path": "O1/O2", "top": "O1", "occurrence": "Roller:1", "name": "Roller"},
           {"path": "O5", "top": "O5", "occurrence": "Frame:1", "name": "Frame"}]}
```

Model test: `joint_holder_tests.rs` (`joint_holder` in
`core/model/src/joints.rs`).

#### Joints > The component that holds the picks > The holder in a linked design

The `joint_holder` query also says what the holder allows, so that a
joint or constraint of the root between two parts of a design linked
whole and rigid is not offered in the linked design, which would refuse
it as read only (`mitcad_model::Document::joint_holder_reach`,
`core/model/src/document/joint_holder_reach.rs`):

| Field | Meaning |
|---|---|
| `editable` | Whether a feature can be made in the holder from this design: false for a linked design, a component inside one and the assembly around a design edited in place. |
| `linked`, `linked_name` | The linked design the holder is or is part of (uid, name); left out for a component of this design. |
| `flexible` | With `relation` `above` (the compared component holds the holder further up) and no `error`: `occurrences` and `names` (the placements from the compared component down to the holder, outermost first), `make` and `make_names` (those not Flexible yet), `free` (true when none is to be made and nothing holds the picks: a feature of the compared component moves them as they are) and `held` (why, with them all Flexible, it still could not, in words with component names only). |

```json
{"query": "joint_holder", "occurrences": ["O1/O3", "O1/O4/O6"]}
→ {"component": "C1", "name": "Switch", "path": "O1", "relation": "above", …,
   "editable": false, "linked": "C1", "linked_name": "Switch",
   "flexible": {"occurrences": ["O1"], "names": ["Switch:1"], "make": ["O1"],
                "make_names": ["Switch:1"], "free": false}}
```

Two messages point to Flexible: a joint or constraint row with both sides
in one rigid placement ([Joints that cannot
hold](#joints-that-cannot-hold)), and Pose Component and Pose by Move on a
part of a linked design, refused (`check_posable`: `Cap is part of Switch,
which is linked from …; it changes only with that file`), which add a
sentence when the linked design is placed once in a component this design
changes: `To move its parts in this design, select Flexible on Switch:1's
row in the Browser and place them with joints and constraints`, or,
Flexible already, `Switch:1 is Flexible: drag its free parts, or place
them with joints and constraints of this design`. The app's linked notice
shows it after its own words, beside Edit in Place
(`LinkedRefusal::more`). A Rigid Group of the root reaches the free parts
of a Flexible placement too ([Rigid groups on the parts of Flexible
placements](#rigid-groups-inside-flexible-placements)),
and its question offers Flexible as a joint's does.

### Rigid groups > Rigid group command

- **The holder question** treats Rigid Group as Joint ([The component
  that holds the picks](#the-component-that-holds-the-picks);
  app/COMMANDS-2.md, "The component that holds the picks"): with the
  picks inside a rigid placement of a linked design it offers Flexible,
  and with the placement Flexible already nothing is asked. The rigid
  groups and rigid joints of the holder are counted by each side's whole
  path down through the Flexible placements it lies in, not by its first
  occurrence (`joint_holder` query's `flexible.held`,
  [The holder of a joint's picks in a linked
  design](#the-holder-in-a-linked-design)):
  a group across levels of a linked design that holds a part of the
  design's Flexible Cap:1 to its Base holds that part, not Cap:1 whole;
  picks on another part of Cap:1 and on Base are not held together
  (Flexible on the design's placement frees them), and picks on the held
  part and on Base are, named by the parts (`a rigid group or a rigid
  joint of Holder holds Top:1 and Base:1 together`).
