{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "build_junctions",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/build_junctions.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/build_junctions.json)

BUILD: profile assemblies \> Queries

## Native reference text

BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_junctions` | `components` (optional: only the junctions of these) | `junctions`: `id` (`<a's component>:<a's at>\|<b's component>:<b's at>`, stable while the two parts and their meeting stay), `kind` (`L`, `T`, `cross`, `inline`), `a` and `b` (`component`, `occurrence`, `at` (`end_a`, `end_b`, the slot frame, or `side` on a closed side), `frame` (the part's own axes at its end A), `at_frame` (the `at` frame)), `angle` (between the axes), `systems` (`B8/30`), `space` (the free room in the inner corner: `{"x", "y", "z"}`: along a, along b to its farther end, across), `connectors` (components already there) |

## Weld symbols on drawing views

**The symbol** (`weld`, `WeldSymbol` in `core/model/src/drawing/annotate_def.rs`):

- `all_around` (a circle where the arrow's line meets the reference
  line), `field` (a field weld's flag there), `staggered` (both sides'
  intermittent welds staggered: welds on both sides), `tail` (a process
  number or a note, 1 to 200 characters; no tail when left out), `joint`
  (the BUILD joint a proposal is of, `build_junctions`' id).

**Proposals** (`core/model-api/src/drawing_welds.rs`): of the joints
`build_junctions` finds among the members (all when none are given),
those whose two parts the view shows (where the part's occurrence places
its body under the drawing's component) get a weld symbol on an edge of
the joint: of the meeting part's edges, those that lie on the other part
(every point within its box, within 0.01 mm; else the other way round),
of them one the view draws as a visible line, the longest seen; the arrow
at its middle. A fillet on the arrow side by default (`weld` for another
or for sizes and a tail), all around where those edges close a loop (the
meeting part's section round its end), `joint` the joint's id. Proposing
again: a joint with a proposal keeps it as edited (its edge found again
when its pick is gone), a new joint gets one, and the proposals of joints
no longer there (of the members asked for) go.

### BUILD: profile assemblies > Placement

The component records what BUILD made, in the design file too:

- `junction` (a connector's only) is the `build_junctions` id it was
  placed at.

### BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_place` | `part` (`{"library", "url", "rev", "component", "config"}`, or `{"source": "S1", "config"}` to reuse a source), `at` (below), `rotate` (an angle: 0, 90, 180 or 270 deg on a part's side or end, any angle on a plane or a face, mitcad#2046; a number is radians), `flip` (true: the other end first), `length` (a value, or `{"bind": {"occurrence", "geometry"}, "mode": "face"/"centre"/"through", "add"}`, or to a picked face `{"mode": "to_face", "face": {"occurrence", "geometry"}, "offset"}`, *Length to a face*; left out: the source's default), `mitre` (`{"angle", "cut": "new"/"existing"/"shared"/"none"}`; left out: none, also on a square corner; `shared` on a corner at another angle at offset 0, mitcad#427; every cut keeps the lengths as long points and a shared one makes the outer corners meet, mitcad#443), `tilt` (on a side, mitcad#444: an angle from -80 to 80 deg, positive towards the target's end B; *Tilt*), `parameters` (other source parameters), `name`, `limits` (a part that slides on another, a carriage on its rail, mitcad#2088: `{"min", "max"}`, lengths from the target's end A to the part's frame, each left out or null for its default; refused for another part; *BUILD: drags and travel limits*) | `component`, `occurrence`, `name`, `features` (everything it added), `joint`, `bound`, `adds`, `warnings`, `place` (`side`, `end`, `frame`, `geometry` or `grounded`); undo step `Place <designation>` |
| `build_edit` | `component`, and any of `at.offset`, `at.from` (on a side or a rail, mitcad#417: `a`, `b` or `middle`, on a side `gap`, mitcad#1401; an offset alone is from the part's reference, a `from` alone keeps the part where it is and recomputes its offset; on a plane or a face, mitcad#2046: `at.offset` is off it along its normal as `build_place` takes it, a bound length's ray moving with it, and a `from` is refused), `rotate` (quarter turns on a side or an end, any angle on a plane or a face), `flip` (true or false: which end meets), `length` (a value detaches, a `bind` binds), `ends` (`{"a": {"angle", "tilt"}, "b": ...}`; null squares an end; the length stays the long point, mitcad#443), `tilt` (a part on a side, mitcad#444: its tilt again, its ends recut; 0 squares it), `config`, `parameters`, `machining` (`[{"end": "a"/"b", "hole": {"diameter", "depth", "thread"}}]`: the part's own end machining, not a connector's; it replaces the whole list, an empty list takes it away), `shared_mitre` (`a` or `b`, on its own: the shared miter with the end this end meets, mitcad#1940, *Ends that meet*), `limits` (a part that slides on another, mitcad#2088: its travel limits again, as `build_place` takes them, each left out or null for its default; an offset outside the limits is refused), `joint` (`{"end", "condition", "through"}`, on its own: the condition of the joint an end of a profile along a sketch line is in, mitcad#2200, *Joint conditions*), `grain` (a panel's: `width`, `height` or null, mitcad#2604, commands.md *Panels in the cut list and wood grain*) | `changed` (`offset`, `from`, `rotate`, `flip`, `detached`, `length`, `bound`, `tilt`, `ends`, `config`, `parameters`, `machining`, `limits`, `grain`; a shared miter: `ends`, `length`, `moved`; a joint's condition: `joint`, `along`, `ends`); undo step `Edit <name>`, a shared miter's `Shared miter of <name> and <name>`, a joint's `Joint of <name> and <name>: <condition>`; a part's automatic name follows its new designation in the same step (mitcad#2030, *BUILD: a part's automatic name*) |
| `build_connect` | `junction` (an id from `build_junctions`), `part` (as `build_place`'s), `fasteners` (default true), `machining` (default true), `name` | `component`, `occurrence`, `adds`, `warnings` (a fastener that cannot be read is left out with a warning); undo step `Connect <designation>` |
| `build_panel` | `at` (`{"occurrence", "geometry", "point"}`: a face or a slot frame of one of the frame's profiles), `part`, `thickness` (for a part whose thickness is a parameter), `parameters`, `name` | `component`, `occurrence`, `bound`, `fits` (false, with `reason`, when a fixed-width sheet is too narrow or too wide), `adds` (the clamps of a surface panel); undo step `Place <designation>` |
| `build_remove` | `component` | `removed`: `components` (it and what it `adds`), `features` (its bound lengths, its holes in other parts, and what depends on them), `detached` (the bound lengths of other parts that end on it or start from it, detached first, so those parts keep their lengths) and `freed` (mitcad#1811: the parts placed on it, not grounded, that stay where they are, freed of it: their joint to it goes, they keep their pose as a part placed without a joint, their bound lengths to it become typed lengths as `detached` says); the joints of what goes, also those of a part joined to it from outside (a shaft through its hole), go, and what they placed stays where it is, a move of it on the timeline taken into account; `notices`: one information per freed part in words ("<part> stays where it was, no longer placed on <removed>.", its occurrence its place) and the cut-scope exclusions it dropped (mitcad#1236); the ends of profiles along sketch lines whose joints met a removed one's line are left square, one information each (mitcad#2234, *Joint conditions*); undo step `Remove <name>`, which brings all back |
| `build_upgrade` | | `upgraded` (the connectors and fasteners placed again) and `count`: the slot connectors and their fasteners that the first placing rule placed, placed by the current one (*Where a connector goes*, mitcad#1115), and the fasteners of the current rule held by a mount frame the wrong way round, set right (mitcad#2001); undo step `Place connectors by the current rule`, none when nothing changes. Then fasteners on a face frame whose source now lists hole frames go into the holes (commands.md, *BUILD: a connector's fasteners in its holes*, mitcad#3653; undo step `Put connectors' fasteners in their holes`). The application and `mitcad-cli` run it when they open a design; a refusal leaves the design as loaded, with a warning (mitcad#1151) |

### BUILD: timber construction > Face sides

A `face` frame of a member (`role: "profile"`) is a side as a slot frame
is: `build_place` (and `build_preview`, `build_edit`, `build_junctions`,
bound lengths) treat it as one, with these differences:

- `at.geometry` may be a face frame (`{"mount": "F7:mount(face_yp)"}`) or
  a side face of the member with `at.point`: the face frame of that side
  (the one on the face's plane when the kernel tells it, else the nearest
  to `at.point`). A side with a slot frame takes the slot as before; a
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

### BUILD: timber construction > Wood fasteners

`build_connect` at a junction of two members with a wood fastener as
`part` drives screws or nails through one member into the other:

- **The size.** `part.config` names the row. Left out, for a source with
  rows: the diameter is the largest row's `wood.diameter` not over the
  thinner member's smaller section dimension / 7 (else the smallest
  diameter); the length the shortest of that diameter at least the
  thickness gone through + 8 × the diameter (else the longest).
  `build_junctions` gives the numbers for a picker (`wood` below).

### BUILD: timber construction > Lists

`build_cut_list` (a design without timber answers exactly as before):

- `build_junctions` adds `wood` to a junction whose members are both
  timber: `{through, into, thickness, max_diameter, sections}` (the member a
  fastener goes through and the one it goes into, the thickness gone
  through, the largest diameter by the sizing rule, and `sections`
  `{"a": [W, T], "b": [W, T]}` for the pickers).

### BUILD: timber construction > Pickers

`library_search` and `library_build_candidates` (*Library commands*):

- A junction with `wood` (from `build_junctions`) is offered wood
  fasteners and outer connectors whose `fit` fits its members, and no
  slot connectors; a junction without `wood`, as before.

### BUILD: timber construction > Frames of members

Three rules for frames of members (code `build/place.rs`; tests
`build/close_tests.rs`):

- **Closing a frame.** A part placed on an end (`place` `end`) whose length
  is bound (`length.bind`) to a member its far end meets end to end, as a
  corner, gets that end made as its start: the ray from its start along
  its axis meets the member, not along the member's axis, within the
  member's section size of one of its ends (as `build_junctions` finds an
  `L`), and the member is not the one the start is on. Then:
  - with the start mitred (a cut at the end that meets, a corner's shared
    mitre), both ends at the corner get a shared mitre, each by half the
    angle between the axes (45° in a square frame), leaning towards the
    other's axis away from the corner, and the bound length's `mode` is
    `through`: the length runs to the member's outer side, the long point,
    so the outer corners meet;
  - with the start square, the bound length's `mode` is `face`: a square
    butt on the member's face, never into it.
