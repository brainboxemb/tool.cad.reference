{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "build_parts",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/build_parts.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/build_parts.json)

BUILD: profile assemblies \> Queries

## Native reference text

BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_parts` | | `parts`: for each BUILD component, `component`, `name`, `role`, `source`, `part`, `joint`, `designation`, `supplier`, `part_number`, `config`, `length`, `ends`, `bound` (`{feature, parameter, to: {occurrence, geometry}, mode, add}`, `add` the value in mm, a length to a face's offset, mitcad#1630; or null), `flip`, `rotate`, `tilt` (radians, 0 square, mitcad#444), `machining` (its own, as `build_edit` takes it), `added_by`, `adds`, `junction`, `from` (a part on a side or a rail: `a`, `b`, `middle` or `gap`, else null), `gap` (from `gap`, mitcad#1401: the two profiles it is centred between, `[a, b]`, null for an end; else null), `offset` (a part on a side or a rail: its offset from `from` in mm, as `build_edit`'s `at.offset` takes it, mitcad#1885; a part that slides with no `from` recorded, a bearing on a shaft: from end A, mitcad#2274; a part on a plane or a face: its offset along the normal, mitcad#2046; else null), `ground` (true for a part on a plane or a face, mitcad#2046), `slides` (true for a part that slides on another by its joint, a carriage on its rail, mitcad#2088), `limits` (such a part on a part cut to length: `{min, max, default_min, default_max}` in mm from the target's end A to the part's frame, `min` and `max` the joint's, null in a design saved without them; else null) |

## BUILD: profiles in parallel

Code: `core/model-build/src/parallel.rs` (`plan_parallel`,
`contact_override`, `parallel_of`, `ParallelCrateOps::edit_parallel`),
`place.rs` (`PlaceKind::Parallel`, `LengthInput::Match`), the record's
`parallel` in `core/model/src/build/mod.rs`, `core/model-api/src/build.rs`
(the preview's `parallel`, `build_parts`' `parallel`). Tests:
`core/model-tests/build-frames/src/parallel_tests.rs` (a 20 x 40 on a
400 mm 20 x 20 crossmember: matched and typed lengths, the three
references, above, below and beside, Rotate, a side with two slots
centred and on a slot, the target moved, turned and longer, a reopened
file, `build_edit`, refusals, side and end placements as before). The
application: app/COMMANDS.md, BUILD, *Parallel*.

## BUILD: carriages that move together

- **Stored offset.** The follower's offset (its joint's `position`,
  BUILD's Placement Offset) is rewritten from where it is after each
  command (in that command's undo step), so `build_parts` and Placement
  show where it is: a Rigid joint at offset 0 that moves it onto the
  other carriage gives it that carriage's offset. A bearing on a shaft
  (its slide along the shaft frame's z) has no `from` recorded; its
  offset is from end A, in `build_parts` as in `build_edit`; it has
  travel limits along the shaft as a carriage has along its rail
  (*BUILD: drags and travel limits*, mitcad#2317).

## Panels in the cut list and wood grain

**Grain.** `build_edit` takes `grain` for a panel: `"width"` (along its
design's x) or `"height"` (y), kept in its component's BUILD record;
`null` (or an empty text) takes it back to along its longer side. Another
direction is refused ("the grain runs along the panel's width or
height"), and so is a part that is no panel ("only a panel has a grain
to set"). `build_parts` gives each part `grain`: `{along, set}` for a
panel, null for other parts. A timber member's grain runs along its
length.

## Wood grain in the view and edge banding

`null`, or no edges, takes the banding off. It is kept in the
component's BUILD record (`edge_banding`, `EdgeBanding` in
`core/model/src/build/mod.rs`); a design with it does not open in
versions before it. Refused in words, nothing changed: an edge a panel
does not have ("an edge band goes on the panel's edges along its width or
its height"), a thickness out of range ("an edge band is more than 0 and
at most 10 mm thick"), a part that is no panel ("only a panel has edge
banding"). `build_parts` gives each part `edge_banding` (`{edges,
thickness}`, null without).

Code: `EdgeBandingInput`, `edge_banding_of` (`core/model-build/src/place.rs`),
`SheetRow` (`core/model-build/src/wood_list.rs`), `build_cut_list` and
`build_parts` (`core/model-api/src/build.rs`), the MCP schema
(`core/mcp/src/schemas/build.rs`). The application's side:
[app/COMMANDS.md](../../../app/COMMANDS.md), "A panel's grain in the view,
its Grain and Edge Banding". Tests:
`core/model-tests/build-timber/src/panel_joint_tests.rs`
(`the_bodies_query_gives_a_panels_own_grain_for_the_view`,
`edge_banding_gives_the_size_to_cut_and_the_bands_length`),
`grain.rs`'s `a_panels_own_grain_runs_its_way_on_the_faces_along_it`,
`wood_list.rs`'s `edge_banding_gives_the_size_to_cut_and_the_bands_length`,
`cli.build_panel_grain`, `app.unit`'s `grainProjectionTests`.

## Discard History

- **Left alone:** linked and library components (refused: *a linked
  component is left alone: …*), BUILD parts (a derived part, a bound
  length, an edge frame: `build_parts`) and sheet metal bodies
  (`sheet_bodies`), with every feature they need and every feature that
  sets them; `left_alone` says it in words.

### BUILD: profile assemblies > Placement

- **The first part,** on a plane, a point or a face, gets a `rigid` joint
  to that geometry, flipped, with a `frame_override` origin at `point`
  (anywhere on the plane, far from its origin too; without `point` at the
  geometry's own origin: the app's Enter on a chosen plane before the
  click that says where, mitcad#1196);
  without `at.geometry` it has no joint and is grounded at `at.point`
  (the origin when left out; the app's Enter without a pick), along the
  host's +Z. `at.direction` (mitcad#394; the app's X, Y and Z buttons)
  turns it: grounded, its axis runs along it; on a plane or face the
  joint's `frame_override` turns the frame's z to it (its first axis that
  is not along it keeps the roll), so the part lies on an XY pick along
  X or Y from the click. The picked geometry may be the host's own (its
  origin planes, construction planes and faces) or any occurrence's
  under it, resolved through the occurrence path as joints resolve it.
  The override's origin and axes (the point, `at.direction`, the face's
  edge alignment and a lying part's lift) are kept in the plane's or the
  face's own frame (`frame_override.relative`, mitcad#2286), so that the
  part moves and turns with an origin plane, a construction plane or a
  planar face when it moves or turns at a recompute (an offset plane's
  distance edited, a body's height changed); on a planar face they are
  measured from the point of its plane nearest to the component's origin,
  so a face that grows in its plane leaves the part where it is, and only
  the face's movement along its normal (and a turn of its normal) moves
  it. On other geometry (a cylindrical face, an edge, a point) the
  override stays in the host's coordinates. A design saved with the
  absolute override (`frame_override.origin`, before mitcad#2286) opens
  unchanged and keeps it until the part's next placement edit
  (`build_edit`'s `at.offset`, `rotate` or `flip`), which writes the
  relative form at the same place; `build_preview`, `build_edit` and
  `build_parts`' `offset` read both.

### BUILD: profile assemblies > Commands

**Middle of Gap (mitcad#1401).** The profiles standing on a side's slot
(BUILD profiles whose slider joint is on that slot frame of that target)
split it into free stretches, each from the far face of the profile
towards end A (or end A) to the near face of the one towards end B (or
end B). A part on the side can be centred in one and stay centred there:

- `build_preview`'s `snaps` have a `gap` at the middle of each free
  stretch a profile bounds and the part fits in (where no end or middle
  snap is); its `side` has `gap`: `{start, end, a, b}`, the free stretch
  the part stands in (from end A; null on a profile), whatever its
  reference, so that a change of From to Middle of Gap can keep it in
  place. `build_parts` gives `gap` (the record's, else null).

- `build_preview`'s `side.across` says how the part stands: `middle`
  (on the side's middle), `slot` (on a slot of a side that has a middle),
  null on a side with one slot. `build_parts` and the queries that list a
  part's frames do not list the middles; a placed part's joint names one.

### BUILD: profile assemblies > Length to a face

- `build_edit` takes the same `length` (an offset left out is 0); the
  `build_parts` query names the mode `to_face` with the offset as `add`,
  and `build_preview`'s `length.target` is the face given.

### BUILD: profile assemblies > Along sketch lines

- `build_parts` gives a member along a sketch line `along.line`:
  `{"align", "rotate", "flip"}`. `build_edit` takes `along.align`,
  `rotate` and `flip` for it (with `along`'s offsets and `config`), the
  joint's turn and shift worked out again; `lie` is refused for it. The
  joints it is in keep its section anew in the same undo step.

### BUILD: profile assemblies > End caps

- `build_parts` gives a cap its `end_cap` (as `build_end_caps`' entries)
  and its plate as its `designation`, every part its `end_caps`
  (`{"a", "b"}`: the cap component or null), its `cut_back` (`{"a",
  "b"}`, mm or null) and `slotted` (a profile with slots, whose library's
  caps of its system come first).

### BUILD: timber construction > Members along an edge

`build_place` takes `along`: a member laid along a straight edge, lying
on a face beside it (a batten along a plate's edge, flush with it):

- `build_parts` gives such a member `along`: `{"feature", "joint",
  "lie"}`, its edge frame (whose definition has the edge, the face and the
  offsets), its joint and how it lies (`flat` or `edge`); null for other
  parts.

### BUILD: timber construction > Spacing sets

`spacing` is `{"mode", "distance", "count", "from", "to", "along",
"length", "fit"}`:

- The lead's record keeps the set (`spacing`: the definition and the base
  placement, the part as `{"source", "config"}`); every member's record
  has `set`, the lead's component. `build_parts` gives both.

### BUILD: timber construction > Lists

`build_cut_list` (a design without timber answers exactly as before):

- `build_parts` adds to each part `kind` (`timber` or null), `grade`,
  `set` (the lead's component or null), `spacing` (the lead's: the
  definition and `count`), `cuts` (`{kind, with, junction, size}`), and
  `board` (a profiled board's `{profile, cover, joined}`, else null).

### BUILD: timber construction > Profiled boards

Tongue and groove boards, shiplap and feather-edge cladding and deck boards
(mitcad#477; `build/profiled.rs`, tests `build/profiled_tests.rs`) are
timber members with a `board` block (docs/libraries.md, *Timber parts*):

- **Lists.** A profiled board's `mass` and `volume` come from its
  `board.area`. With profiled boards the cut list adds `profiled: true`,
  each row `profile`, `cover` (mm) and `area` (m², the area covered: the
  cover width × length × quantity; a ripped board covers what is left of
  it up to its cover width), and `totals.area`. `build_parts` gives each
  part's `board`.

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

**What is kept.** The lead (a wall's top plate, a floor's first rim, a
gable roof's ridge board, a mono-pitch roof's first rafter) keeps the
frame's definition in its record (`framing`: `{frame, count}`, its parts
as `{source, config}`, `joins` and `walls` as the frames' leads); every
member's record has `frame` (the lead) and `member`, its place in the
frame: `plate.top.0`, `plate.bottom.0` (`.0`, `.1`, ... when a door cuts
it or it is spliced; a spliced top plate's further pieces `plate.top.0.1`,
..., mitcad#536), `stud.start`, `stud.end`, `stud.<k>`, `stud.splice.<n>`
(a backing stud under a plate's joint), `junction.<wall>.<end>`,
`opening.<n>.king.a`, `.trimmer.b`, `.header.<ply>`, `.sill`,
`.cripple.top.<k>`, `.cripple.bottom.<k>`; `rim.<side>`, `joist.<k>`,
`joist.<k>.tail.a`, `opening.<n>.trimmer.a.<i>`, `.header.b.<i>`,
`block.<row>.<k>`; `ridge`, `rafter.a.<k>`, `rafter.b.<k>`,
`rafter.<k>`. `build_parts` adds `frame`, `member` and the lead's
`framing` (`{definition, count}`).

## BUILD: drags and travel limits

`build_parts` gives such a part `slides` and `limits` (`min`, `max` and
the defaults, in mm); BUILD's Placement shows them as Min and Max (empty
while a limit is its default), and Linear Component offers them for a
carriage.
