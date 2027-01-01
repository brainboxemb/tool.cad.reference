{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_junctions",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/build_junctions.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/build_junctions.json)

BUILD: profile assemblies \> Queries

## Upstream example (not replay-verified)

```json
{
  "query": "build_junctions"
}
```

## Native reference text

BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_junctions` | `components` (optional: only the junctions of these) | `junctions`: `id` (`<a's component>:<a's at>\|<b's component>:<b's at>`, stable while the two parts and their meeting stay), `kind` (`L`, `T`, `cross`, `inline`), `a` and `b` (`component`, `occurrence`, `at` (`end_a`, `end_b`, the slot frame, or `side` on a closed side), `frame` (the part's own axes at its end A), `at_frame` (the `at` frame)), `angle` (between the axes), `systems` (`B8/30`), `space` (the free room in the inner corner: `{"x", "y", "z"}`: along a, along b to its farther end, across), `connectors` (components already there), `connection` (what connects them, or null) and `alike` ([Connections](#connections)), `wood` (two timber members, [Lists](#lists)); *How junctions are found* below |

## Weld symbols on drawing views

**The symbol** (`weld`, `WeldSymbol` in `core/model/src/drawing/annotate_def.rs`):

- `all_around` (a circle where the arrow's line meets the reference
  line), `field` (a field weld's flag there), `staggered` (both sides'
  intermittent welds staggered: welds on both sides), `tail` (a process
  number or a note, 1 to 200 characters; no tail when left out), `joint`
  (the BUILD joint a proposal is of, `build_junctions`' id, or
  `"weld:<uid>"` for a model's weld).

### Weld symbols on drawing views > `propose_drawing_welds`

**BUILD's joints** (`core/model-api/src/drawing_welds.rs`): of the joints
`build_junctions` finds among the members (all when none are given),
those whose two parts the view shows (where the part's occurrence places
its body under the drawing's component) get a weld symbol on an edge of
the joint: of the meeting part's edges, those that lie on the other part
(every point within its box, within 0.01 mm; else the other way round), of
them one the view draws as a visible line, the longest seen; the arrow at
its middle. A fillet on the arrow side by default (`weld` for another or
for sizes and a tail), all around where those edges close a loop (the
meeting part's section round its end), `joint` the joint's id. Members
side by side (two sides crossing, `cross`, share no edge; and any joint
whose whole edges do not close a loop) are welded where they touch: the
runs of each member's edges within the other member's box in that
member's own coordinates (an edge along a face of the box within 0.01 mm
kept along it, runs under 0.1 mm left out; one run where both members'
edges coincide), the contact's outline. When those runs close a loop, the
fillet is all around and its arrow at the middle of one of them (chosen
as above); else the whole edges stand as above. A joint is `skipped` with
words naming it: `the cross joint of Rail and Post: the members touch
along no edge, so no weld can be placed` when neither whole edges nor
runs are found, `the view shows no edge of the T joint of Rail and Post`
when the view shows none of them.

A frame's plates ([Frame plates](build.md#frame-plates)) have joints too:
each base, end or splice plate and gusset with every member it touches, and
two end plates that face each other, but not with what its bolts hold it
to. Their ids are `<component>:member|<component>:plate` (a base or an end
plate with its own member) or `<component>:plate|<component>:member`;
`build_junctions` does not list them. A plate among `members` or `picks`
gets the welds of its own joints, a member those of its plates too.

### BUILD: profile assemblies > Placement

The component records what BUILD made, in the design file too:

- `junction` (a connector's only) is the `build_junctions` id it was
  placed at.

### BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_place` | `part` (`{"library", "url", "rev", "component", "config", "parameters"}`, or `{"source": "S1", "config", "parameters"}` to reuse a source, or `{"section": {"sketch", "region"}}`, a sketch's closed region as the section, [A sketch's region as a profile's section](#a-sketchs-region-as-a-profiles-section); `part.parameters`, {option: expression}, beside `part.config`: the command's own `parameters` win for a name in both, and the cut length is `length`'s; an option of a closed table in either chooses its row as `config` does, and values no row has together are refused), `at` (below: where it goes; `at.place` `parallel`: [Profiles in parallel](#profiles-in-parallel)), `rotate` (an angle: 0, 90, 180 or 270 deg on a part's side or end, any angle on a plane or a face; a number is radians), `flip` (true: the other end first), `length` (a value, or `{"bind": {"occurrence", "geometry"}, "mode": "face"/"centre"/"through", "add"}`, or to a picked face `{"mode": "to_face", "face": {"occurrence", "geometry"}, "offset"}`, [Length to a face](#length-to-a-face), or `{"match": "target"}` in parallel; left out: the source's default), `mitre` (`{"angle", "cut": "new"/"existing"/"shared"/"none"}`; left out: none on a square corner, `shared` on a corner at another angle at offset 0; every cut keeps the lengths as long points and a shared one makes the outer corners meet; *Mitres* below), `tilt` (on a side: an angle from -80 to 80 deg, positive towards the target's end B; *Tilt* below), `parameters` (other source parameters), `name`, `limits` (a part that slides on another, a carriage on its rail: `{"min", "max"}`, lengths from the target's end A to the part's frame, each left out or null for its default; refused for another part; [Drags and travel limits](#drags-and-travel-limits)), `to` and `lie` (a member by two points, [Members by two points](#members-by-two-points)), `along` (a member along an edge, [Members along an edge](#members-along-an-edge)), `lines` (a member along each sketch line, [Along sketch lines](#along-sketch-lines)), `spacing` (a set of members, with `spacing.fastener` and `spacing.fastener_count`: [Spacing sets](#spacing-sets), [BUILD: choosing and swapping fasteners](#build-choosing-and-swapping-fasteners)), `grade` (a member's own grade, [Lists](#lists)), `connection` and `both_ends` (how it is joined to the profile it meets, [Connections](#connections)) | `component`, `occurrence`, `name`, `features` (everything it added), `joint`, `bound`, `adds`, `warnings`, `part` and `mounts` (its derived part and that part's mount frames), `axis` and for a lying part `lifted` and `note` ([What a placing answers of the part](#what-a-placing-answers-of-the-part)), `place` (`side`, `end`, `frame`, `geometry`, `grounded`, `points`, `edge` or `lines`); a set adds `set`, `count` and `fasteners`, sketch lines `members`, `count` and `frame` ([A frame along sketch lines](#a-frame-along-sketch-lines)); undo step `Place <designation>` (a set's `Place <designation> x<count>`, sketch lines' `Place <part> along sketch lines: <n>`) |
| `build_edit` | `part` with `component` or `components` (placed profiles made from another part, [Another part for placed profiles](#another-part-for-placed-profiles)); or `component`, and any of `at.offset`, `at.from` (on a side or a rail: `a`, `b` or `middle`, on a side `gap`; an offset alone is from the part's reference, a `from` alone keeps the part where it is and recomputes its offset; on a plane or a face `at.offset` is off it along its normal as `build_place` takes it, a bound length's ray moving with it, and a `from` is refused), `at.across` (in parallel, [Profiles in parallel](#profiles-in-parallel)), `rotate` (quarter turns on a side or an end, any angle on a plane or a face), `flip` (true or false: which end meets; a slot connector: its legs swapped, [A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)), `slot` (a slot connector's slot, on its own with `flip`), `fasteners` (a connector's, on its own: [A connector's fasteners off and on](#a-connectors-fasteners-off-and-on)), `length` (a value detaches, a `bind` binds, `{"match": "target"}` in parallel), `ends` (`{"a": {"angle", "tilt"}, "b": ...}`; null squares an end; the length stays the long point), `tilt` (a part on a side: its tilt again, its ends recut; 0 squares it), `config`, `parameters` (an option of a closed table chooses its row as `config` does: the part's own values that go with the row it leaves are the new row's), `machining` (`[{"end": "a"/"b", "hole": {"diameter", "depth", "thread"}}]`: the part's own end machining, not a connector's; it replaces the whole list, an empty list takes it away), `shared_mitre` (`a` or `b`, on its own: the shared miter with the end this end meets, *Ends that meet* below), `limits` (a part that slides on another: its travel limits again, as `build_place` takes them, each left out or null for its default; an offset outside the limits is refused), `joint` (`{"end", "condition", "through"}`, on its own: the condition of the joint an end of a profile along a sketch line is in, [Joint conditions](#joint-conditions)), `to`, `at.point` and `lie` (a member by two points, placed anew from them, [Members by two points](#members-by-two-points)), `along` and `lie` (a member along an edge or a sketch line, [Members along an edge](#members-along-an-edge), [Along sketch lines](#along-sketch-lines)), `spacing` (a whole set laid out anew, [Spacing sets](#spacing-sets)), `frame` (a whole timber frame laid out anew, [BUILD: timber frames](#build-timber-frames)), `set`, `part` and `corners` (every member of a frame along sketch lines at once, `corners` every joint of it treated anew; another part for a member along a sketch line or an edge, [A frame along sketch lines](#a-frame-along-sketch-lines)), `connection` (with `set`: how every joint of such a frame is joined, null for none, [Connections](#connections)), `cuts` (`"refit"`: its joinery cut anew, [Joinery](#joinery)), `grade` (text; null clears), `grain` (a panel's: `width`, `height` or null, [Panels in the cut list and wood grain](#panels-in-the-cut-list-and-wood-grain)), `edge_banding` (a panel's, [A panel's grain in the view and edge banding](#a-panels-grain-in-the-view-and-edge-banding)) | `changed` (`offset`, `from`, `rotate`, `flip`, `slot`, `fasteners`, `detached`, `length`, `bound`, `tilt`, `ends`, `config`, `parameters`, `machining`, `limits`, `grain`, `along`, `lie`, `across`, `spacing`, `frame`; a shared miter: `ends`, `length`, `moved`; a joint's condition: `joint`, `along`, `ends`); a set's edit adds `set` and `count`, a frame's answers as `build_frame`, a frame along sketch lines' adds `frame` and, when its `corners` could not make a joint as asked, `warnings` ([A frame along sketch lines](#a-frame-along-sketch-lines)); undo step `Edit <name>`, a shared miter's `Shared miter of <name> and <name>`, a joint's `Joint of <name> and <name>: <condition>`; a part's automatic name follows its new designation in the same step ([A part's automatic name](#a-parts-automatic-name)) |
| `build_connect` | `junction` (an id from `build_junctions`), `part` (as `build_place`'s), `fasteners` (default true), `machining` (default true), `name`; a slot connector's `flip` and `slot` ([A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)); a wood fastener's `count` ([Wood fasteners](#wood-fasteners)); an outer connector's `side` and, for a post base instead of `junction`, `end` ([Brackets, hangers and post bases](#brackets-hangers-and-post-bases)); `joint` instead of `part` ([Joinery](#joinery)); `connection` instead of `part`, `junctions`, `replace` and `disconnect` ([Connections](#connections)) | `component`, `occurrence`, `part`, `mounts`, `adds`, `warnings` (a fastener that cannot be read is left out with a warning); fasteners that still touch each other: `clashes` ([Connector fasteners kept clear](#connector-fasteners-kept-clear)); with `slot` `each` also `members` and `count`; with `joint` `component` null, `features` and `cuts`; undo step `Connect <designation>` (joinery's `Connect <kind>`) |
| `build_panel` | `at` (`{"occurrence", "geometry", "point"}`: a face or a slot frame of one of the frame's profiles, *Panels* below; a member's face for a sheet), `part`, `thickness` (for a part whose thickness is a parameter), `parameters`, `name`, `faces` (a sheet's further faces, [Sheets on a face](#sheets-on-a-face)) | `component`, `occurrence`, `part`, `mounts`, `bound`, `fits` (false, with `reason`, when a fixed-width sheet is too narrow or too wide), `adds` (the clamps of a surface panel); undo step `Place <designation>` |
| `build_remove` | `component`, `set` (true: every member of its spacing set, timber frame or frame along sketch lines, [A frame along sketch lines](#a-frame-along-sketch-lines), with their fasteners) | `removed`: `components` (it and what it `adds`), `features` (its bound lengths, its holes in other parts, and what depends on them), `detached` (the bound lengths of other parts that end on it or start from it, detached first, so those parts keep their lengths) and `freed` (the parts placed on it, not grounded, that stay where they are, freed of it: their joint to it goes, they keep their pose as a part placed without a joint, their bound lengths to it become typed lengths as `detached` says); the joints of what goes, also those of a part joined to it from outside (a shaft through its hole), go, and what they placed stays where it is, with what is joined to it, a move of it on the timeline taken into account; `notices`: one information per freed part in words ("<part> stays where it was, no longer placed on <removed>.", its occurrence its place) and the cut-scope exclusions it dropped; the ends of profiles along sketch lines whose joints met a removed one's line are left square, one information each ([Joint conditions](#joint-conditions)); the cuts `with` it go out of the other members ([Joinery](#joinery)); an inward end cap removed alone gives its member its length back ([End caps](#end-caps)); undo step `Remove <name>`, which brings all back |
| `build_upgrade` | | `upgraded` (the connectors and fasteners placed again) and `count`: the slot connectors and their fasteners that the first placing rule placed (records without `rule: 2`), placed by the current one (*Where a connector goes* below), and the fasteners of the current rule held by a mount frame the wrong way round, set right; undo step `Place connectors by the current rule`, none when nothing changes. Then the fasteners of a connector of the current rule that sit on a face frame its source lists hole frames for go into the holes ([A connector's fasteners in its holes](#a-connectors-fasteners-in-its-holes); undo step `Put connectors' fasteners in their holes`). The application and `mitcad-cli` run it when they open a design; a refusal leaves the design as loaded, with a warning |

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

Timber adds to the other answers (the cut list's timber rows: [The cut list](#the-cut-list)):

- `build_junctions` adds `wood` to a junction whose members are both
  timber: `{through, into, thickness, max_diameter, sections}` (the member a
  fastener goes through and the one it goes into, the thickness gone
  through, the largest diameter by the sizing rule, and `sections`
  `{"a": [W, T], "b": [W, T]}` for the pickers).

### BUILD: timber construction > Pickers

`library_search` and `library_build_candidates` (*Library commands*):

- A junction with `wood` (from `build_junctions`) is offered wood
  fasteners and outer connectors whose `fit` fits its members, and no
  slot connectors; a junction without `wood` is offered what fits a slot
  junction.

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

- **`build_junctions`** adds `connection` to each junction: null, or
  `library`, `url`, `rev`, `id`, `name`, `mounted`, `mountable`, `flip`,
  `connector` (true: a connector component) and `components`. `alike` is the
  same text for the junctions of one kind between profiles of the same two
  systems, which *All Similar Junctions* connects together.
