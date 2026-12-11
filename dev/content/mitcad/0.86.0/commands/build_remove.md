{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "build_remove",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/build_remove.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/build_remove.json)

BUILD: profile assemblies \> Commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/build_remove.json)

## Native command JSON Schema

Removes a placed part and what it adds. Result: removed (components, features, detached, freed), notices. model\_reference \{"section": "BUILD: profile assemblies"\} (its Commands and Placement). Its reference: model\_reference \{"command": "build\_remove"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_remove" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The part's component (uid or name) |  |
| ` set ` | ` boolean ` | No | The whole spacing set it is in | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_remove",
    "component": "C2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes a placed part and what it adds. Result: removed (components, features, detached, freed), notices. model_reference {\"section\": \"BUILD: profile assemblies\"} (its Commands and Placement). Its reference: model_reference {\"command\": \"build_remove\"}.",
  "examples": [
    {
      "cmd": "build_remove",
      "component": "C2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "build_remove"
    },
    "component": {
      "description": "The part's component (uid or name)",
      "type": "string"
    },
    "set": {
      "default": false,
      "description": "The whole spacing set it is in",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "component"
  ],
  "title": "build_remove",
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

BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_remove` | `component` | `removed`: `components` (it and what it `adds`), `features` (its bound lengths, its holes in other parts, and what depends on them), `detached` (the bound lengths of other parts that end on it or start from it, detached first, so those parts keep their lengths) and `freed` (mitcad#1811: the parts placed on it, not grounded, that stay where they are, freed of it: their joint to it goes, they keep their pose as a part placed without a joint, their bound lengths to it become typed lengths as `detached` says); the joints of what goes, also those of a part joined to it from outside (a shaft through its hole), go, and what they placed stays where it is, a move of it on the timeline taken into account; `notices`: one information per freed part in words ("<part> stays where it was, no longer placed on <removed>.", its occurrence its place) and the cut-scope exclusions it dropped (mitcad#1236); the ends of profiles along sketch lines whose joints met a removed one's line are left square, one information each (mitcad#2234, *Joint conditions*); undo step `Remove <name>`, which brings all back |

#### Feature definitions > extrude > Assembly scope for Extrude Cut

Exclusions are no references (mitcad#1236). An occurrence in `excluded` or a
body in `excluded_bodies` names what the cut leaves alone, so it makes the cut
a dependent of no feature that builds that occurrence's bodies or that body:
the `dependents` query does not list the cut for them, `delete_feature`
deletes them without refusing, `delete_feature` with `"dependents": true`
does not take the cut along, and they may be suppressed or moved after the
cut. An exclusion of an occurrence that is not placed yet at the cut, or of a
body that is not there at the cut, leaves nothing alone there and does not
fail it. When a delete (`delete_feature`, `delete_occurrence`, `build_remove`) takes the
excluded occurrence or body out of the design, or the feature that made the
body, the exclusion is dropped from the scope: the cut keeps working, and the
command's result has an `info` notice about the cut (`target`: its uid) for
each exclusion dropped. Undo restores it. The real references keep their
dependencies: an explicit scope's `included` components, `participants`,
`object_links`, the profile's sketch and its projections, and planes on
another component's geometry. The cut scope is the only stored list of what
something leaves out: `combine` (its tools and `tool_links`), `split_body`
(its tools and `tool_links`), the moves (the bodies and occurrences they
move), the patterns (their objects) and Section Analysis (its plane's and
axis' occurrences) name only what they use, so what they name stays a
reference; the `interference` query's `bodies` are a query's input, not
stored in the design.

### Commands > Timeline and parameters

- `delete_feature` refuses while other features refer to the feature
  (`Extrude1 is used by Fillet1; …`); with `"dependents": true` they go
  too (the `dependents` query lists them). A cut whose `cut_scope` only
  excludes the feature's component or body does not refer to it
  (mitcad#1236): the delete goes ahead, the cut stays, and an exclusion of
  a body the feature made is dropped with an `info` notice.
  A joint that goes as a dependent (one on a face, an edge, a frame or a
  joint origin of what goes) leaves what it placed where it is
  (mitcad#1820), as `build_remove` and `delete_occurrence` do
  (mitcad#1811): its sides keep their pose, a move of them on the
  timeline taken into account (`Document::held_placements`); only the
  joints to what goes are removed, and undo brings back the features,
  the joints and the occurrences' own placements. A free part of a
  flexible occurrence such a joint placed stays as that occurrence's own
  placement of it (mitcad#2017, [Flexible
  subassemblies](#flexible-subassemblies-mitcad1793)). A joint deleted by
  itself (its own `uid`) still lets what it placed go back where it was
  placed.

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

## Panel joints

- **Once, where the parts are.** The cuts and the growth are made where
  the parts are when the command runs, as a sheet on a face is sized
  ([Sheets on a face](commands-2.md#sheets-on-a-face)): moving either part
  later does not follow. `build_remove` of either part takes the cuts
  `with` it out of the other one; the panel keeps its size.

### BUILD: profile assemblies > Commands

**Middle of Gap (mitcad#1401).** The profiles standing on a side's slot
(BUILD profiles whose slider joint is on that slot frame of that target)
split it into free stretches, each from the far face of the profile
towards end A (or end A) to the near face of the one towards end B (or
end B). A part on the side can be centred in one and stay centred there:

- When one of the two goes (`build_remove`, a delete, its joint deleted),
  the part keeps its place and is bound to the end of the side nearer its
  frame: from end A its slide as a number, from end B the target's length
  less its distance from there (`d12 - 242.5`); its record's `from` is
  then `a` or `b` and its `gap` goes. Nothing is refused and the gone
  profile's slide parameter goes with it.

### BUILD: profile assemblies > Queries

**Panels.** A panel in slots is placed from a picked inner face (or slot
frame) of a frame's profile: the slot there, the profile across the
frame whose slot faces it in the same plane, and those beside to the left
and right along the picked profile. Its height is the room across plus
twice the slot's depth less the clearance, its width the room between
the profiles beside likewise; bound lengths keep both so (from the
picked slot to the one across, from the left slot to the right). A size
that is no parameter of the panel (a sheet sold in widths) keeps its
value: it fits when it reaches into both slots and is no wider than
their depth less the clearance. A face with no profile across is refused
(`not inside a frame`). A surface panel (`mount: "surface"`) lies on the
picked outer face, its back on it. Where its width and height are
parameters it covers the frame around the face: across from the outer
side of the picked profile to that of the profile whose slot faces the
picked one's inner side, along between the outer sides of the profiles
beside (without them, the picked profile's length, with a warning);
bound lengths in `through` mode keep both so. Without a profile across it
keeps its size (a warning). Its clamps slide in the picked slot at the
panel's two ends, kept on the profile and inset by their own reach along
the slot (one in the middle when there is no room for two); they are its
`adds`, and `build_remove` takes them with it.

### BUILD: profile assemblies > Classes

- `build_edit`, `build_remove` and the queries are class `model`.

### BUILD: profile assemblies > Joint conditions

How profiles along sketch lines meet (mitcad#2200; code
`core/model-build/src/conditions.rs`), kept with each joint and changed
afterwards in one undo step for both members:

- **A member removed** (`build_remove`, mitcad#2234): the ends of the
  members left whose joints met its line, where no member is left along
  that line, become square (their joint and their cut go: as drawn), in
  the removal's undo step, with one information each in `notices`
  (`<name>'s end B is left square: <removed>, which it met, is removed.`).
  A joint that cannot be left square is said as a warning and kept; the
  member goes all the same. Following an ordinary deletion
  (`delete_feature`, `delete_occurrence`), the stored joint still puts its
  end at the line. `build_end_meets` reports the joint as stale in `why`
  when no member remains on that line. Undo restores the member and the
  joint's regular report (mitcad#2259).

### BUILD: profile assemblies > End caps

**Removing.** A member's record lists its caps among what it `adds`: they
go with it (`build_remove`). A cap removed alone gives an inward cap's
member its length back.

### BUILD: timber construction > Members along an edge

`build_place` takes `along`: a member laid along a straight edge, lying
on a face beside it (a batten along a plate's edge, flush with it):

- It is placed **associatively**: an `edge_frame` feature (below) keeps
  the edge, the face and the offsets, before the member's derived part;
  the member's `bound_length` runs from the frame `start` along z to the
  plane of the frame `end` (its length is the edge's less `start` and
  `end`), and its `rigid` joint (flipped) is between its `end_a` frame and
  `start`, shifted by half its section so that it lies flush. So a change
  of the body the edge is on (its length, width or thickness) moves and
  resizes the member on recompute, the offsets kept. The edge frame is in
  the component record's `adds`, so `build_remove` takes it with the
  member.

### BUILD: timber construction > Spacing sets

`spacing` is `{"mode", "distance", "count", "from", "to", "along",
"length", "fit"}`:

- **Editing the set**: `build_edit` with `spacing` (any of its fields; `{}`
  lays the set out again from the members' places now, after the host or
  the span changed) and optionally `config` acts on the whole set, through
  any of its members: the members are laid out anew in one undo step. The
  first `min(old, new)` members keep their components (their joints,
  bound lengths and lengths are made anew; connectors and junctions on
  them stay), new ones are added after them, extra ones removed as by
  `build_remove`. `changed` has `spacing` (and `config`); the answer adds
  `set` and `count`.

- `build_remove` with `"set": true` removes every member of the set;
  without it one member goes and the set keeps the others (laying it out
  again counts what is left as its members).

### BUILD: timber construction > Wood fasteners

`build_connect` at a junction of two members with a wood fastener as
`part` drives screws or nails through one member into the other:

- **What is made.** One component per fastener (role `fastener`, its
  source the wood fastener's), each with a `rigid` joint, flipped, between
  its `axis` frame and the member it is driven from, at its entry point
  (that member's `end_a` frame with a `frame_override`: the entry point,
  z out of the member towards the head). The first is the answer's
  `component`; its record's `adds` lists the others, and `build_remove` of
  it takes them all. Every one's record has `junction`. No holes are cut.

### BUILD: timber construction > Joinery

The cuts are kept in the members' derived parts, in `cuts` (beside
`ends`):

- The cuts are made inside the derived part after the end cuts; the cut
  list reads them from the definition. `build_remove` of a member takes the
  cuts `with` it out of the others.

## BUILD: timber frames

**A frame is a component of its own** (mitcad#522). `build_frame` makes
a component named after the frame (`Wall 1`, `Floor 1`, `Roof 1`; `Wall 1
(1)` when a component has that name) in the BUILD host, placed at the
host's origin, and makes the frame's members, their fasteners and the
fasteners' joints inside it: the host gets one component per frame, not
its members, and a frame's Joints are only its own. Joints between frames
(a fastener connected by hand at a junction of two frames' members) stay
in the host, the common parent. Everything that works on a frame takes
its component as well as any member: `build_edit` with `frame` (laid out
again inside the same component, renamed with the frame), `build_preview`
with `frame` and `component`, `build_remove` with `set` (the members,
their fasteners and the component when nothing else is left in it; the
answer's `components` lists the parts as before, not the component),
`joins` and a roof's `walls`. The definition's points (`start`, `end`,
`outline`, `direction`) are in the component's coordinates, the host's
until the component is moved: a frame moved as one (its occurrence
moved) is laid out again where it is, and the frames around it read it
there; a frame edit's points are in the component's coordinates too.
`build_parts` gives each member `frame_component`; the lead's record keeps
it with the definition (`framing.component`). **Frames saved before**
keep their members flat in their host and load and edit unchanged: laid
out again (MODIFY Timber Frame, or as a frame another one depends on)
they stay in the host, their fasteners there too; nothing is re-parented,
so paths other parts' joints and bound lengths name stay valid. Only a
new frame is made as a component. **The cut list** goes by frame: a
frame's members are grouped only with members of the same frame, each row
names its frame (`frame`, null for parts in no frame), the rows of parts
in no frame first, then each frame's by name; the stock is worked out
over all of them as before. Tests: `core/model-tests/build-frames/src/frame_component_tests.rs`.

**Editing a frame.** `build_edit` with `frame` (any of the fields above;
`{}` lays it out again as it is) and optionally `config` (the members'
row) through any member: the frame laid out again with these fields over
its definition, in one undo step `Edit Wall 1`. A wall's `length` moves
its end along it. The members whose place stays keep their components
(placed anew, their length, row and cuts; connectors on them stay), new
places are made, the others removed as by `build_remove`; the frame's
fasteners are taken away and driven anew. The frames that depend on it
are laid out again too: the walls it joins and those that join it
(before and after the edit), and the roofs on any of these walls; one
that can no longer be laid out stays as it was, with a warning. The
answer as `build_frame`'s, with `changed` (`frame`, `config`).
Members of a frame are otherwise ordinary parts: a member edited alone
(its length, ends) keeps its change until the frame is laid out again.

**Removing.** `build_remove` with `"set": true` on a member removes the
whole frame with its fasteners. A lead removed alone hands the frame to
the next member. Walls that join a removed wall keep their layout until
they are laid out again (their join is then left out, with a warning).

## BUILD: choosing and swapping fasteners

**A spacing set's fasteners.** `build_place` with `spacing` takes
`spacing.fastener` and `spacing.fastener_count` (as a frame's; none: no
fasteners, the default). Each member is then fastened to its hosts: at
every junction of a member with a part outside the set that has no
connector (a joist on the beams it stands on and reaches, a deck board on
each joist it crosses), `fastener_count` of them as `build_connect` drives
them, in the same undo step as the set. The answer adds `fasteners`, the
junctions fastened, and its `warnings` the fasteners'. The set keeps them
in its definition: `build_edit` with `spacing` (which may change
`fastener` and `fastener_count`) takes the set's fasteners away and
drives them anew with the members, in its one undo step, and answers
`fasteners` too; `build_remove` with `"set": true` removes them with the
set. A set's fasteners are the wood fasteners at junctions of exactly one
of its members with another part; one connected there by hand is taken
away with them when the set is laid out again. `build_edit` with
`spacing.fastener` is class `remote`.
