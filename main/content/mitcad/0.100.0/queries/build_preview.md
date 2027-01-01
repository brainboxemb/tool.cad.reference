{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_preview",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/build_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/build_preview.json)

BUILD: profile assemblies \> Queries

## Upstream example (not replay-verified)

```json
{
  "at": {
    "point": [
      200,
      0,
      100
    ]
  },
  "part": {
    "source": "S1"
  },
  "query": "build_preview"
}
```

## Native reference text

BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_preview` | `build_place`'s, `build_panel`'s or `build_connect`'s fields; a frame's with `frame` | what the command would do, without changing anything. A placing: `frame` (the new part's own axes at its end A, z running from A to B), `axis`, `lifted` and `note` ([What a placing answers of the part](#what-a-placing-answers-of-the-part)), `place` (`side`, `end`, `frame`, `geometry`, `grounded`, `points`, `edge`, `lines` or `parallel`, as `auto` decided), `length` (`value`: the length given, else what the part's ray gives in `mode`, else the source's default; `default`; `target`: what the ray meets first, `{occurrence, geometry}` with a frame of another BUILD part facing it, or the `bind` given, null when nothing; and `mode`), `ends` (`a`, `b`: `{angle, tilt}` or null; `target`: the target's end cut), `tilt` (radians), `snaps` (on a side: `{kind, offset, point}` for each place a click snaps to: `kind` `end_a`, `end_b`, `middle`, `gap`, `grid`, `inline` or `flush_face` (with `with`: `{component, occurrence, name}`, the profile it lines up with), `offset` the new part's near face from end A, `point` where its middle then stands on the slot, in the design), `side` (on a side: `{kind, from, offset, point, width, gap, with, across}`: the snap the click took (`end_a`, `end_b`, `middle`, `gap`, `grid`, `inline`, `flush_face`; `with` the profile of a line-up, else null), null between snaps, or `clamped` when the placement was kept within the target; the reference and the offset from it the click resolved to, or the typed ones, as `at.from` and `at.offset` take them; where the part stands; its width along the slot; `across`, how it stands across a side with several slots (`middle`, `slot`; null on a side with one slot); `foot`, where the part's frame meets the slot, a tilted part's foot long point, in the design; null elsewhere), `end` (on an end: `{zone, direction, turns, offset, mitre}`: `zone` `straight` or `edge` (what the click chose) or `given` (`at.direction`); `direction` the new part's axis in the host's coordinates; `turns` the four unit vectors square to the target in the host's coordinates, +x, +y, -x, -y of its end frame; `offset` a corner's offset, null when straight; `mitre` `{cut, angle}` the placement will use, the default resolved (`cut` `none`, `new`, `existing` or `shared`, `angle` in radians or null); null elsewhere), `closing` ([Frames of members](#frames-of-members)), `points` ([Members by two points](#members-by-two-points)), `spacing` ([Spacing sets](#spacing-sets)), `lines` ([Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `host` (as `build_host` answers), `designation`, `warnings`. A panel: `frame`, `fits`, `reason`, `width`, `height`, `bound`. A connector: `frame`, `junction`, `fasteners` (`{frame, at}`), `fastener_parts`, `machining` (`{component, at, point, diameter, depth, thread}`), and a slot connector's `flip`, `flipped`, `flips`, `slot`, `slots`, `slot_frame`, `leans` and `frames` ([A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)); wood fasteners' `size` ([Wood fasteners](#wood-fasteners)); joinery's `cuts` ([Joinery](#joinery)). A frame: [BUILD: timber frames](#build-timber-frames), *Preview*. All: `body` (`"see analysis_shape"`) and `problems` (the refusal the command would give, then nothing else) |

### BUILD: profile assemblies > Placement

- **The first part,** on a plane, a point or a face, gets a `rigid` joint
  to that geometry, flipped, with a `frame_override` origin at `point`
  (anywhere on the plane, far from its origin too; without `point` at the
  geometry's own origin: the app's Enter on a chosen plane before the
  click that says where);
  without `at.geometry` it has no joint and is grounded at `at.point`
  (the origin when left out; the app's Enter without a pick), along the
  host's +Z. `at.direction` (the app's X, Y and Z buttons)
  turns it: grounded, its axis runs along it; on a plane or face the
  joint's `frame_override` turns the frame's z to it (its first axis that
  is not along it keeps the roll), so the part lies on an XY pick along
  X or Y from the click. The picked geometry may be the host's own (its
  origin planes, construction planes and faces) or any occurrence's
  under it, resolved through the occurrence path as joints resolve it.
  The override's origin and axes (the point, `at.direction`, the face's
  edge alignment and a lying part's lift) are kept in the plane's or the
  face's own frame (`frame_override.relative`), so that the
  part moves and turns with an origin plane, a construction plane or a
  planar face when it moves or turns at a recompute (an offset plane's
  distance edited, a body's height changed); on a planar face they are
  measured from the point of its plane nearest to the component's origin,
  so a face that grows in its plane leaves the part where it is, and only
  the face's movement along its normal (and a turn of its normal) moves
  it. On other geometry (a cylindrical face, an edge, a point) the
  override stays in the host's coordinates. On a plane or a planar face, an
  override in the host's coordinates (`frame_override.origin`, as a
  design may hold it) is read as it is
  and kept until the part's next placement edit
  (`build_edit`'s `at.offset`, `rotate` or `flip`), which writes the
  relative form at the same place; `build_preview`, `build_edit` and
  `build_parts`' `offset` read both.

### BUILD: profile assemblies > Commands

- `build_preview`'s `side` gives `from` and `offset` as `at.from` and
  `at.offset` take them.

A part on the side can be centred in a free stretch and stay centred there:

- `build_preview`'s `snaps` have a `gap` at the middle of each free
  stretch a profile bounds and the part fits in (where no end or middle
  snap is); its `side` has `gap`: `{start, end, a, b}`, the free stretch
  the part stands in (from end A; null on a profile), whatever its
  reference, so that a change of From to Middle of Gap can keep it in
  place. `build_parts` gives `gap` (the record's, else null).

- `build_preview`'s `snaps` have them, with `with`, where no end,
  middle, gap or grid snap is. A placing without `at.point`, a tilted
  part and a part on a side with no length have none.

- `build_preview`'s `side.across` says how the part stands: `middle`
  (on the side's middle), `slot` (on a slot of a side that has a middle),
  null on a side with one slot. `build_parts` and the queries that list a
  part's frames do not list the middles; a placed part's joint names one.

**Tilt.** A profile on a side can lean along its host: a
brace. `tilt` (an angle, `build_place`, `build_preview`, `build_edit`;
0 or left out: square) leans it in the plane of the host's axis and the
side's normal, positive towards the host's end B, negative towards end A,
never across the slot. It is from -80° up to 80°; more is refused (`the
tilt is 85 degrees; it is from -80 up to 80`). Only a part on a side
tilts (a profile standing on the slot with an end); on an end its
direction turns it, and a tilted part takes no `mitre`.

### BUILD: profile assemblies > Classes

- With a library's part, `part.library` and `part.component` (`rev` and
  `config` optional; `rev` left out: the newest version installed), they
  and `build_edit` with `part` are class `model` as well: over MCP they run
  when that library is on this computer, by the rule and with the refusals
  of `insert_component` ([docs/mcp.md](../../../../docs/mcp.md), *Installed
  component libraries*), and never read the network. The `build_preview`
  query likewise.

### BUILD: profile assemblies > Length to a face

- `build_edit` takes the same `length` (an offset left out is 0); the
  `build_parts` query names the mode `to_face` with the offset as `add`,
  and `build_preview`'s `length.target` is the face given.

### BUILD: profile assemblies > Along sketch lines

- `curves` are sketch lines (`{"sketch", "curve"}`), curves of one sketch
  (`{"sketch", "curves"}`) or whole sketches (`{"sketch"}`: its lines that
  are no construction, no reference geometry and no axis), of a planar
  sketch or a 3D sketch; `occurrence` the path from the BUILD host to the
  component they are in (empty: the host's own). Another component's lines
  are taken where that occurrence shows them, inside a flexible one too, and
  the members follow them there, when that component's sketch changes and
  when the occurrence moves. All the lines are of that one component: a
  sketch of another one is refused, by `build_preview` in the same words as
  by `build_place` (`the line or edge is in another component than the place
  it was picked in`). `chain` adds the
  straight lines of the same sketches joined end to end to the picked
  ones, over and over. Each line is taken once.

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

### BUILD: profile assemblies > Profiles in parallel

**Preview.** `build_preview`'s `place` is `parallel`; `side` is as on a
side (`from`, `offset`, `point`, `width` the part's length, `across`:
`middle`, `slot`, or null on a side with one frame), `snaps` is empty, and
`parallel` has `target` (component), `occurrence`, `frame` (the target's
frame it lies on), `across`, `rotate` (radians), `length` (`match` or
`typed`) and `normal` (the side's outward normal, in the design).
`length.value` is the target's length or the typed one.

### BUILD: profile assemblies > A connector's fasteners in its holes

- `build_connect` (and `build_preview`, whose `fasteners` list
  `{frame, at}` per hole) puts the entry's nut, screw and washer in each
  of its hole frames that lies **over a slot**: on the face of a slot
  frame of any profile in the BUILD host (within 0.5 mm), facing it,
  within half the slot's opening (`build.slot.opening`, else the
  system's slot width) of its centre line and along the profile's body.
  Every slot of the side counts, not only the one the connector mates
  with, so holes across a 40 or 80 mm side and a plate's hole over the
  other profile get theirs. The nut is turned a quarter about the hole's
  z when the hole's x runs across that slot. A hole over no slot (over an
  end, a closed side, a mounting plate's holes for a device) stays
  empty, without a warning. An entry without hole frames, or whose
  design has none of them (with a warning), puts its hardware on the
  face frame.

### BUILD: profile assemblies > A connector's side and slot: Flip and Slot

`build_preview` of a connector (the `build_connect` fields with
`"query": "build_preview"`) answers, beside a connector's other fields:

- `flip`: as asked; `flipped`: whether it is placed with its legs swapped
  (the default's way and `flip` together); `flips`: whether it can flip;

- `slot` (the number it goes on, of the first with `each`), `slots` (how
  many slots that side has), `slot_frame` (that slot frame's name);

- `leans`: the direction across the slot (a unit vector in the design's
  coordinates) its body leans to as placed, the edge its side wall takes;
  null for a connector the same either way;

- `frames`: the frame of each connector placed (two with `each` on a side
  of two slots), whose bodies the preview shape shows.

```json
{"cmd": "build_connect", "junction": "J3", "part": {"library": "…", "component": "bracket20x40-i5"}, "slot": 2, "flip": true}
{"cmd": "build_edit", "component": "C12", "flip": false}
```

### BUILD: timber construction > Face sides

A `face` frame of a member (`role: "profile"`) is a side as a slot frame
is: `build_place` (and `build_preview`, `build_edit`, `build_junctions`,
bound lengths) treat it as one, with these differences:

- `at.geometry` may be a face frame (`{"mount": "F7:mount(face_yp)"}`) or
  a side face of the member with `at.point`: the face frame of that side
  (the one on the face's plane when the kernel tells it, else the nearest
  to `at.point`). A side with a slot frame takes the slot; a
  face frame is taken only where a side has no slot frame.

- The new part sits anywhere along the side: no grid snaps (a member has
  no system); the end and middle snaps, `at.offset` and `at.from` (`a`,
  `b`, `middle`), keeping within the length, `rotate`, `flip`, `tilt`,
  `mitre` (`new`), bound lengths (`face`, `centre`, `through`), corners
  and shared mitres on an end work as for profiles.

- Across the side the new part stands centred on the side's centre line.

- No systems are checked between members (a part without `systems` fits
  any); a slot connector or nut is refused on a member (`a member has no
  slots`).

- A bound length's ray meets a member's face frames as it meets a
  profile's slot frames.

### BUILD: timber construction > Members by two points

`build_place` takes `to` and `lie`:

- The answer's `place` is `points`. `build_preview` answers as for any
  placing (`frame`, `length`, `box`). Without `length` its `length.value`
  is the points' distance (as placed), and `length.target` names what the
  ray from the start towards `to.point` meets first, the target an auto
  length binds to (null when nothing is in the way).

- **Between members**: without `length` (and without
  `spacing`), an end whose point is inside another member cut to length
  (a timber member or a profile; its box), while the other point is not
  on that member, is cut back to where the member's axis meets that
  member's face: a square butt there, so that a member clicked between two
  studs (on their centre lines, as the app's snaps give them) fits between
  them, not into them. A free member (no `at.geometry`: its axis through
  the points) is cut so too where its point is on a member's face and its
  axis runs through that member (a click on its far side); on the near
  face it ends there already. A member lying on a plane has its axis off
  the points: only a point inside a member counts (members lapped on a
  plane stay so). The far end so cut that meets a member end to end closes
  the corner (*Frames of members*: a square butt, `closing`). Ends that
  would meet leave nothing between them: refused (`nothing is left between
  them`). The member keeps the points given (`build_edit` places it anew
  from them, cut again). `build_preview` answers `points`: `{"start":
  {"on", "name", "cut"}, "end": {...}, "lies": "plane" | "free"}`, the
  member each point is on or in (its component and name, or null), whether
  that end was cut back, and whether the member lies on `at.geometry` or
  is free; its `length.value` is the length after the cuts.

### BUILD: timber construction > Members along an edge

`build_place` takes `along`: a member laid along a straight edge, lying
on a face beside it (a batten along a plate's edge, flush with it):

- The answer's `place` is `edge`. `build_preview` with `along` answers as
  for any placing (`frame`, `length.value` the run's length, `box`).

### BUILD: timber construction > Spacing sets

`spacing` is `{"mode", "distance", "count", "from", "to", "along",
"length", "fit"}`:

- `build_preview` with `spacing` answers the first member as a placing does
  and adds `spacing`: `{count, frames, rip}` (each member's own axes at its
  end A, and whether the last is ripped); `analysis_shape` with the same
  fields gives every member's bodies.

### BUILD: timber construction > Wood fasteners

`build_connect` at a junction of two members with a wood fastener as
`part` drives screws or nails through one member into the other:

- `build_preview` with the same fields answers `fasteners` (`{frame, at}`
  per fastener, `at` the joint's frame in the design), `fastener_parts`,
  `size` (`{config, diameter, length}`) and `warnings`.

### BUILD: timber construction > Joinery

The cuts are kept in the members' derived parts, in `cuts` (beside
`ends`):

- The answer: `component` null, `features` (the derived parts cut),
  `cuts` (`{component, kind, size}`), `warnings`; undo step `Connect
  half_lap`. `build_preview` with `joint` answers `cuts` likewise.

### BUILD: timber construction > Frames of members

  The bound length stays: moving either member (a length changed, a joint
  dragged) keeps the corner. `build_preview` answers it as `closing`:
  `{component, end ("a" or "b": the member's end at the corner), mitre
  ("shared" or "none"), angle}`, null when the placing closes no corner;
  its `length.mode` is the mode the length gets.

### BUILD: timber construction > Resting, lying as the host, typed corners

Four more rules (code `build/place.rs`, `build/spacing.rs`; tests
`build/close_tests.rs`, `build/timber_tests.rs`):

- **A typed length closes a corner too.** A part placed on an end whose
  typed length (`length` a value) ends on the face or the outer side of a
  member it meets as a corner (as *Closing a frame* finds it, the far
  end within 0.05 mm of that face or side) closes the corner as a bound
  length does: ending on the outer side after a mitred start, both ends
  get the shared mitre; on the face, a square butt. A typed length that
  ends inside the member gets a warning naming the two lengths that would
  meet it. `build_preview` answers it as `closing`. Its axis must run
  through the member, not along one of its faces. A member by two points
  (`place` `points`, whose start is square) with the points' distance or
  a typed length gets the same: a square butt where it ends on the
  member's face, else the warning; a bound length keeps the mode given.
  With the points' distance, an end in the member (or, free, on its outer
  side) is cut back to its face first (*Members by two
  points*): the square butt, no warning.

## BUILD: timber frames

    Its length runs from there: as far as `end` is along it (a second
    click, anywhere); else, unless `auto_end` is false, to the
    first wall frame its run meets: one it crosses (not one parallel to
    it), its centre line between that wall's end faces (not one it merely
    touches at a corner), beyond the side it starts from, their heights
    overlapping; the nearest along the run. It ends there butting against
    that wall's side as a start on a side does (`joins.end` that wall: its
    end stud and plates square against the side, a backing stud each side
    of it in that wall; with `corner: lapped` that wall's corner or T), its
    length to that wall's face. Else (nothing met, or `auto_end: false`)
    `length`. Refused without `end` or `length` when nothing is met, and
    when it would not reach beyond the wall's side (from an end, beyond its
    other side). The definition keeps the `start`, `end` and `joins`
    worked out (not `square`, `from`, `offset`, `snap`, `auto_end`). The
    answer, and `build_preview`'s with `frame`, add `junction`: `{kind
    ("side", "end", "L" or "T"), corner ("butt" or "lapped"), wall (its
    name), frame (its lead), end ("a" or "b" for an end or an L, else
    null), at (mm along the wall from its start to the new centre line),
    length (mm), from ("a", "b" or "middle"; null at an end), offset (mm;
    null at an end), to ({wall, frame, auto}: the wall its end butts
    against, `auto` true when its run met it, false for an end clicked on
    it; else null), run (mm: the new wall between the faces it butts
    against, from the wall's side, at an end from its far side)}`; null
    without `square`.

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

**Preview.** `build_preview` with `frame` (`build_frame`'s fields, or a
frame edit's with `component`) answers `place: "frame"`, `kind`, `name`,
`count`, `roles` (`{role: count}`), `members` (`[{member, role, start,
end, length, x, section}]` in the design: the axis, the section's X and
its `[W, T]`), `warnings`, `problems`, and for a wall `length` (as worked
out: the auto end's, mm) and `splices` (as `build_frame`'s). With
`square` it also answers `from_ends` `{a, b}`: where the end A and end B
that `from` names are in the design, the end faces of the wall it starts
on, on that wall's centre line at its base, or the ends of the body's face
at the new wall's base; null on a thin end face and without `square`.
**A refused preview** answers which frame it is and
what its start and auto end worked out: `name` (the default name given
first, `Wall 1`), `kind`, `junction`, `from_ends`, `length`, `count: 0`, no members,
and the reason in `problems` (the same as `build_frame`'s refusal, which
names the frame too).

## A sketch's region as a profile's section

- **Everything else as for a profile.** Preview (`build_preview`) and
  `build_place` use the same section and placement; Along sketch lines
  puts it on each line; `build_edit` changes its Length, Placement and
  Ends, and `part` with `section` gives a member along a line or an edge,
  or every member of a frame along sketch lines (`set`), that section
  (a sketch drawn after the member moves to just before it in the
  timeline, before the member's timeline group, with the later sketches
  and construction geometry it lies on, in the same undo step; refused,
  in words, when it needs anything else made after the member or follows
  a later change of a body);
  the cut list groups members by section, length and ends. A copy of a
  member brought from another design (Insert Component as a copy) keeps
  the shape its section had there, no longer following a sketch. Discard
  History and its Flatten keep the sketch, as they keep the members.

### A sketch's region as a profile's section > Connector fasteners kept clear

Which commands check, and what:

- the fasteners placed: `build_connect`, and `build_preview` of it;

- **Where no move clears** (round holes, too little play), the fasteners
  of that clash stay on their holes' centres and the answer says so: a
  warning in words in `warnings` and `notices`, whose `places` are the
  fasteners' occurrences (in `build_preview`, which has no parts yet, the
  heads' boxes), and `clashes`, a list of
  `{"with", "fasteners", "frames", "overlap"}`: `with` is `heads` (two screw
  heads), `fasteners` (other hardware of the connector), `connector` (its
  body) or `others` (another part's fasteners); `fasteners` the components
  placed, `frames` the connector's frames its own ones are on, `overlap`
  how far they reach into each other in mm (0 when they only touch or
  have less than 0.2 mm between them). Without a clash the answer has no
  `clashes`.

## Connections

- **`build_preview`** of `build_place`'s fields adds `meets`: what a
  connection is chosen by, as a junction of `build_junctions` has it (`kind`,
  `systems`, `a` and `b` with `part`, the library component, and `bores`, the
  core bores' diameters), or null where the profile meets none. With
  `connection` it adds `connection`: `count`, `parts` (`{name, frame}`),
  `holes` (`{component, at, direction, diameter, depth, thread, place}` in the
  design's coordinates), `warnings`, `notices`, `other_end` and `problem` (why
  it is refused, in words, else null). A preview of `build_connect`'s fields
  has the same `connection`. It is made on a copy of the design, so it shows
  what the command makes; the parts' bodies are in `analysis_shape`.

## What a placing answers of the part

A placing that is cut to length, and its `build_preview`, also have `axis`
(`{start, direction}`: the end that was placed and the way into the part)
in the Build host's coordinates, as `at.point` is. A part **lying** on a
plane or a face rests on it: `at.point` is on the plane, and the part's axis
above it by half its section. Then `lifted` (`{distance, direction}`, mm)
and `note`, in words, say so. To have the axis at a point, give the point
that much lower.

## Joining profiles placed earlier

- **The members a reason is about.** Each reason is also a warning in
  `notices` ([Notices](core.md#notices)), in `build_preview`'s `lines` and in
  the placing's answer: its `places` are the earlier members it is about,
  each by its path from the root (`{"kind": "occurrence", "path":
  "O1/O2"}`). A reason that several members share is there once, with all of
  them.

- **`build_preview`** makes the same plan. Its `lines` adds `existing`, each
  earlier member joined: `component`, `occurrence` (its path from the root),
  `name`, `was` and `length` (now and once joined, mm), `changed` (whether
  its length or cuts change; a member a T ends on does not), `frame` (its
  end A once joined) and `ends` (`{"a", "b"}`, as the new members');
  `notes` and `notices`; and `left_out`. In `joints`, `members` and `through`
  count the new members first, then `existing`. Its shape has the changed ones
  after the new members, as they will be. `count`, `frames`, `lengths` and `ends`
  stay the new members' alone.
