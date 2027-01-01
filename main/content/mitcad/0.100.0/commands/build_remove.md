{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_remove",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_remove.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_remove.json)

BUILD: profile assemblies \> Commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_remove.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_remove` | `component`, `set` (true: every member of its spacing set, timber frame or frame along sketch lines, [A frame along sketch lines](#a-frame-along-sketch-lines), with their fasteners) | `removed`: `components` (it and what it `adds`), `features` (its bound lengths, its holes in other parts, and what depends on them), `detached` (the bound lengths of other parts that end on it or start from it, detached first, so those parts keep their lengths) and `freed` (the parts placed on it, not grounded, that stay where they are, freed of it: their joint to it goes, they keep their pose as a part placed without a joint, their bound lengths to it become typed lengths as `detached` says); the joints of what goes, also those of a part joined to it from outside (a shaft through its hole), go, and what they placed stays where it is, with what is joined to it, a move of it on the timeline taken into account; `notices`: one information per freed part in words ("<part> stays where it was, no longer placed on <removed>.", its occurrence its place) and the cut-scope exclusions it dropped; the ends of profiles along sketch lines whose joints met a removed one's line are left square, one information each ([Joint conditions](#joint-conditions)); the cuts `with` it go out of the other members ([Joinery](#joinery)); an inward end cap removed alone gives its member its length back ([End caps](#end-caps)); undo step `Remove <name>`, which brings all back |

### Commands > Timeline and parameters

- `delete_feature` refuses while other features refer to the feature
  (`Extrude1 is used by Fillet1; …`); with `"dependents": true` they go
  too (the `dependents` query lists them). A cut whose `cut_scope` only
  excludes the feature's component or body does not refer to it:
  the delete goes ahead, the cut stays, and an exclusion of
  a body the feature made is dropped with an `info` notice.
  A joint that goes as a dependent (one on a face, an edge, a frame or a
  joint origin of what goes) leaves what it placed where it is,
  as `build_remove` and `delete_occurrence` do:
  its sides keep their pose, a move of them on the
  timeline taken into account (`Document::held_placements`), and so does
  every component that other joints, rigid groups, constraints and motion
  links join to them ([What stays when a joint
  goes](assemblies.md#occurrences-and-placements-in-commands)); only the
  joints to what goes are removed, and undo brings back the features,
  the joints and the occurrences' own placements. A free part of a
  flexible occurrence such a joint placed stays as that occurrence's own
  placement of it ([Flexible
  subassemblies](assemblies.md#flexible-subassemblies)). A joint deleted by
  itself (its own `uid`) lets what it placed go back where it was
  placed.
  The parameters the deleted features owned go with them, also when they
  use each other's in expressions, whichever way; one that something left
  uses (a feature, another parameter's expression) becomes a user
  parameter with its expression and value. The same holds for features
  that `delete_occurrence`, `build_remove` or several commands joined by
  `merge_undo` delete ([Merging steps](documents.md#undo-revisions-and-the-saved-state)).
  Tests: `core/model-tests/assembly/src/deleted_together_params_6722_tests.rs`.

### Feature definitions > Assembly scope for Extrude Cut

**Exclusions are no references.** An occurrence in `excluded` or a body in
`excluded_bodies` names what the cut leaves alone, so it makes the cut a
dependent of no feature that builds that occurrence's bodies or that body:
the `dependents` query does not list the cut for them, `delete_feature`
deletes them without refusing, `delete_feature` with `"dependents": true`
does not take the cut along, and they may be suppressed or moved after the
cut. An exclusion of an occurrence that is not placed yet at the cut or
is not in the design (designs saved from Edit in Place by earlier versions
may name the assembly that was around them), or of a body that is not there at the cut, leaves nothing alone there and
does not fail it. When a delete (`delete_feature`, `delete_occurrence`,
`build_remove`) takes the excluded occurrence or body out of the design,
or the feature that made the body, the exclusion is dropped from the
scope: the cut keeps working, and the command's result has an `info`
notice about the cut (`target`: its uid) for each exclusion dropped. Undo
restores it. The real references keep their dependencies: an explicit
scope's `included` components, `participants`, `object_links`, the
profile's sketch and its projections, and planes on another component's
geometry. The cut scope is the only stored list of what something leaves
out: `combine` (its tools and `tool_links`), `split_body` (its tools and
`tool_links`), the moves (the bodies and occurrences they move), the
patterns (their objects) and Section Analysis (its plane's and axis'
occurrences) name only what they use, so what they name stays a
reference; the `interference` query's `bodies` are a query's input, not
stored in the design.

#### Components and occurrences > Component commands and queries > Occurrences and placements in commands

- **What stays when a joint goes.** A joint, a rigid group or a constraint
  set that goes with something else places nothing any more: with a component
  it is on (`delete_occurrence`, `build_remove`), with a feature its geometry
  is of (`delete_feature` with `dependents`), with either in `delete_set`,
  with a mount (`build_mount_remove`), or with a member that an edit of a
  spacing set or a timber frame takes away (`build_edit`). What it placed
  stays where it is; the members that such an edit keeps go where it lays
  them out.

### Flexible subassemblies > Free parts of a flexible occurrence

- **When the parent's joints go.** When the joints of the parent that
  place a free part go with what they are joined to (`delete_occurrence`,
  `delete_feature` with `dependents`, `build_remove`), the part stays
  where they left it, kept the same way (`Document::held_free_parts`), as
  an occurrence of the parent keeps its pose then; undo brings the joints
  back and drops it. A joint deleted by itself lets the part go back, as
  it does for an occurrence of the parent: where a drag left it, else
  where its component places it.

### Mount Component > Editing and keeping a mount up to date

  `count` (1 or more, at most 1000) and `distance` (mm, a number or an
  expression), each kept when left out; a mounted component of no set
  becomes the first of one. The first mount is mounted again with the
  other fields given, then each copy k at the first's offset plus k times
  the distance (towards end B from end A, towards end A from end B), with
  the first's fields: the copies there edited in place (the same
  components, points and holes), more made as `build_mount`'s repeat makes
  them (Paste New), those no longer counted removed with what they added
  (`build_remove`). Count 1 leaves the first alone and drops its
  `repeat`. One undo step `Edit <name>`; the answer's `copies` lists the
  set, the first first. Without `repeat`, `build_mount_edit` edits the one
  mount. The application's Mount Component runs this command for its
  Count and Spacing.

  - `pattern` is a Rectangular, Circular or Path Pattern or a Mirror
    definition of components (as `add_feature` takes it) whose objects are
    the mounted component's occurrence alone. The model works it out as
    the feature would place its copies, then takes the feature out again:
    no pattern feature stays in the timeline.
  - Each copy's face frame is where the pattern puts the component's face
    frame. It must land on a side of a profile placed with the Build tab: a
    side frame (a slot, a member's face or a side's middle) that it faces,
    on that side's plane (within 0.01 mm, the component's lift on rivet
    nuts included) and within the profile's body along it; of a side's
    slots and middle the one across which it is nearest the original's
    Across. The copy is then a Paste New of the component, mounted there
    with the original's fields: its own `side`, `at.occurrence` (the
    profile), `at.offset` from the original's `from`, `across` and `rotate`
    (in quarter turns; Flip kept), its own joint, linked points, holes and
    hardware. Each copy is checked to lie where the pattern put it (0.01
    mm).
  - Copies that all land on the original's own side, Across and turn, the
    k-th k times one spacing further along: Build's repeat,
    `build_mount_edit` with `repeat` `{"count": copies + 1, "distance":
    spacing}` (a Pattern on Path along the profile, or a Rectangular
    Pattern along it), editable as one set. Any others (a Circular Pattern
    about the profile's axis puts one on each side, a Mirror across a
    plane through the profile's axis one on the opposite side, across a
    plane of the frame one on the mirrored profile) are the original's set
    (each copy's `set`): `build_remove` with `set` takes them all;
    `build_mount_edit` with `repeat` on such a set is refused in words
    (`the copies of <name> were mounted by a pattern, not repeated along
    its profile: ...`).
  - Mirrored copies are the same component, not mirror images: the
    pattern's copy is made rigid as Mirror of components makes it
    (`component_pattern.rs`), and the copy is mounted turned so.
  - Refused in words, nothing changed: another feature type (`... not by
    box`), a pattern that fails or makes no copies of the component, a
    pattern of other components too, a copy that lands on no side of a
    profile (`copy 2 of Bracket lands on no side of a profile: ...`) or is
    turned off the quarter turns on its side, a copy in a set (`pattern
    the set's first mount`), a pattern that puts the copies of a repeated
    set's first mount elsewhere than along its profile.
  - One undo step `Pattern <name>` (`Edit <name>` when it is Build's
    repeat); the answer is `build_mount`'s, `copies` the original first.

- `build_remove` of a mounted component takes its points, holes and
  hardware with it (as a connector's), and a joint on a frame of a
  component inside it.

### Mount Component > A mount dissolved or removed

- **`build_mount_remove`** `{"component": "Bracket"}`, the timeline cell's
  Delete: the mount goes and its component stays. Its joint, its linked
  points, the holes it cut into the profile and its screws, washers and
  nuts (as `build_remove` takes a part: its derived part and joint) go,
  with the features that depend on them; the component stays where the
  mount put it (its occurrence held there), with what is joined to it,
  without a Build record. One
  undo step, `Remove the mount of Bracket`, which brings everything back.
  Refused in words for a component that is not mounted (`Bracket is not
  mounted by Mount Component: there is no mount to remove`).

### BUILD: profile assemblies > Commands

A part on the side can be centred in a free stretch and stay centred there:

- When one of the two goes (`build_remove`, a delete, the joint its slide
  is in deleted), the part keeps its place and is bound to the end of the side nearer its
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

- `build_remove`, `build_upgrade`, `build_end_cap`, `build_trim`,
  `build_panel_joint`, `add_casework`, `set_body_grain` and the queries are
  class `model`.

### BUILD: profile assemblies > Joint conditions

How profiles along sketch lines meet (code
`core/model-build/src/conditions.rs`), kept with each joint and changed
afterwards in one undo step for both members:

- **A member removed** (`build_remove`): the ends of the
  members left whose joints met its line, where no member is left along
  that line, become square (their joint and their cut go: as drawn), in
  the removal's undo step, with one information each in `notices`
  (`<name>'s End B is left square: <removed>, which it met, is removed.`).
  A joint that cannot be left square is said as a warning and kept; the
  member goes all the same. Following an ordinary deletion
  (`delete_feature`, `delete_occurrence`), the stored joint still puts its
  end at the line. `build_end_meets` reports the joint as stale in `why`
  when no member remains on that line. Undo restores the member and the
  joint's regular report.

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
  lays the set out again from where the members are, after the host or
  the span changed) and optionally `config` acts on the whole set, through
  any of its members: the members are laid out anew in one undo step. The
  first `min(old, new)` members keep their components (their joints,
  bound lengths and lengths are made anew; connectors and junctions on
  them stay), new ones are added after them, extra ones removed as by
  `build_remove` (what is joined to them stays where it is, with what is
  joined to that). `changed` has `spacing` (and `config`); the answer adds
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

**A frame is a component of its own**. `build_frame` makes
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
answer's `components` lists the parts, not the component),
`joins` and a roof's `walls`. The definition's points (`start`, `end`,
`outline`, `direction`) are in the component's coordinates, the host's
until the component is moved: a frame moved as one (its occurrence
moved) is laid out again where it is, and the frames around it read it
there; a frame edit's points are in the component's coordinates too.
`build_parts` gives each member `frame_component`; the lead's record keeps
it with the definition (`framing.component`). **A frame without its
own component** (a lead whose `framing` has no `component`) keeps its
members flat in their host: laid out again (MODIFY Timber Frame, or as a
frame another one depends on) they stay in the host, their fasteners
there too; nothing is re-parented, so paths other parts' joints and
bound lengths name stay valid. `build_frame` always makes a frame's
component. **The cut list** goes by frame: a frame's members are grouped
only with members of the same frame, each row names its frame (`frame`,
null for parts in no frame), the rows of parts in no frame first, then
each frame's by name; the stock is worked out over all of them. Tests:
`core/model-tests/build-frames/src/frame_component_tests.rs`.

**Editing a frame.** `build_edit` with `frame` (any of the fields above;
`{}` lays it out again as it is) and optionally `config` (the members'
row) through any member: the frame laid out again with these fields over
its definition, in one undo step `Edit Wall 1`. A wall's `length` moves
its end along it. The members whose place stays keep their components
(placed anew, their length, row and cuts; connectors on them stay), new
places are made, the others removed as by `build_remove` (what is joined
to them stays where it is, with what is joined to that); the frame's
fasteners are taken away and driven anew. The frames that depend on it
are laid out again too: the walls it joins and those that join it
(before and after the edit), and the roofs on any of these walls; one
that cannot be laid out stays as it was, with a warning. The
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
away with them when the set is laid out again.

## Panel joints

- **Once, where the parts are.** The cuts and the growth are made where
  the parts are when the command runs, as a sheet on a face is sized
  ([Sheets on a face](#sheets-on-a-face)): moving either part
  later does not follow. `build_remove` of either part takes the cuts
  `with` it out of the other one; the panel keeps its size.

## A frame along sketch lines

```json
{"cmd": "build_place", "part": {"source": "S1"}, "lines": {"curves": [{"sketch": "F1"}]}}
{"cmd": "build_edit", "component": "C3", "set": true, "config": "50x50x4"}
{"cmd": "build_edit", "component": "C1", "part": {"source": "S2"}, "config": "60x40x3"}
{"cmd": "build_remove", "component": "C3", "set": true}
```

- **Remove.** `build_remove` with `set: true` on a member, or on the
  frame's own component, takes every
  member and the frame's component; the group goes with its features.
  One member removed alone leaves the others in the frame (the lead's
  record handed to the next member). Undo brings the group, its members
  and the frame's component back; redo takes them again.

## Deleting Build operations

- `components`: occurrences. One goes as `delete_occurrence` takes it, a
  Build part as `build_remove` takes it, a mounted component with its mount,
  the own component of a frame along sketch lines with the frame. One inside
  another of them is left to it.

- `operations`: ids of `build_operations`. Also `spacing:<component>` with the
  first mount of a Count set or of a pattern's or a mirror's mounts, whose
  copies name it as their `set` in `build_parts`: the copies go, as
  `build_remove` with `set` takes them (Delete Spacing Set in the context
  menu). `build_operations` lists those mounts as one mount, not as a set.

## Frame plates

**Removing.** A member's record lists its plates among what it `adds`:
they go with it (`build_remove`), with their bolts and the holes they
made, and a plate goes with either of its members. A plate removed alone
gives its member its length back. Both plates of a pair go together; a
gusset of two goes alone.
