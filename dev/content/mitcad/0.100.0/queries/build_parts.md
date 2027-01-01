{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_parts",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/build_parts.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/build_parts.json)

BUILD: profile assemblies \> Queries

## Native reference text

BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_parts` | | `parts`: for each BUILD component, `component`, `name`, `role`, `source`, `part`, `joint`, `designation`, `supplier`, `part_number`, `config`, `length`, `ends`, `bound` (`{feature, parameter, to: {occurrence, geometry}, mode, add}`, `add` the value in mm, a length to a face's offset; or null), `flip`, `rotate`, `tilt` (radians, 0 square), `machining` (its own, as `build_edit` takes it), `added_by`, `adds`, `junction`, `from` (a part on a side or a rail: `a`, `b`, `middle` or `gap`, else null), `gap` (from `gap`: the two profiles it is centred between, `[a, b]`, null for an end; else null), `offset` (a part on a side or a rail: its offset from `from` in mm, as `build_edit`'s `at.offset` takes it; a part that slides with no `from` recorded, a bearing on a shaft: from end A; a part on a plane or a face: its offset along the normal; else null), `from_ends` (a part whose `from` is set: `{a, b}`, where the axis of the part it is on meets its end A and its end B, in the design, `b` null when that has no length; else null), `ground` (true for a part on a plane or a face), `slides` (true for a part that slides on another by its joint, a carriage on its rail), `limits` (such a part on a part cut to length: `{min, max, default_min, default_max}` in mm from the target's end A to the part's frame, `min` and `max` the joint's, null when its joint has none; else null); and by what the part is: `along` ([Members along an edge](#members-along-an-edge), [Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `kind`, `grade`, `set`, `spacing`, `cuts` and `board` ([Lists](#lists)), `seating` ([Wood fasteners](#wood-fasteners)), `frame`, `member`, `framing` and `frame_component` ([BUILD: timber frames](#build-timber-frames)), `frame_name` and `frame_kind` ([A frame along sketch lines](#a-frame-along-sketch-lines)), `end_cap`, `end_caps`, `cut_back` and `slotted` ([End caps](#end-caps)), `trims` ([Ends trimmed to a face](#ends-trimmed-to-a-face)), `grain` ([Panels in the cut list and wood grain](#panels-in-the-cut-list-and-wood-grain)), `edge_banding` ([A panel's grain in the view and edge banding](#a-panels-grain-in-the-view-and-edge-banding)), `section` (`{sketch, region}` for a profile whose section is a sketch's region, else null, [A sketch's region as a profile's section](#a-sketchs-region-as-a-profiles-section)) |

## Discard History

| Query | Fields | Result |
|---|---|---|
| `discard_history` | as the command's | `component`, `name`, `features`, `sketches`, `construction`, `assembly_features`, `suppressed`, `after_marker`, `new_bodies`, `kept_bodies`, `components`, `occurrences`, `sheet_bodies`, `build_parts`, `kept_components` (counts), `lost` (what goes, in words), `left_alone` (in words, or null), `blocked` (why the command cannot run, in words, or null); changes nothing |

- **Left alone:** linked and library components (refused: *a linked
  component is left alone: …*), BUILD parts (a derived component, a bound
  length, an edge frame, a frame plate: `build_parts`) and sheet metal bodies
  (`sheet_bodies`), with every feature they need and every feature that
  sets them; `left_alone` says it in words. A sketch that a member of the
  design has its section from stays too
  ([A sketch's region as a profile's section](build.md#a-sketchs-region-as-a-profiles-section)).

### Mount Component > Hole kinds and hardware

- **The slot nut chosen.** A `slot_nut` hole with `hardware` and no
  `hardware.slot_nut` gets the slot nut of the profile's system from the
  component libraries on this computer, as a connector's library names its
  nut: a `fastener` made for the profile's `system` (the pickers' rule of
  `library_build_candidates`) and held by a `slot` frame, in its row named
  by the screw size (`M5`), else one without rows whose name gives that
  size (`T-nut B8 M5`); the pickers' best first. Without one (a profile of
  no system, no such nut fetched) the hole gets the screw alone and a
  warning in words (`no slot nut of the profile's system in M5 is in the
  component libraries on this computer: ...`). The model reads the
  libraries through its resolver's `build_parts` (`LinkResolver`;
  `mitcad_model::library::LibraryBuildPart`: the library, url, version,
  component, name, `build` block and rows; a resolver that cannot list its
  libraries has none), which `mitcad-vcs` answers from the clones the
  pickers read, never fetching.

### Mount Component > Replacing Build and mounted parts

Code: `core/model/src/document/mount_setup.rs` (`mount_setup`,
`mount_holes_on`, `mount_solid_check`, `has_mount_setup`),
`core/model/src/features/joint.rs` (`MountSpec::diameter`),
`core/model/src/build/mod.rs` (`BuildRole::Mounted`, `BuildRecord::mount`),
`core/model/src/build/part_info.rs`, `core/model/src/library.rs`
(`LinkResolver::build_parts`, `LibraryBuildPart`),
`core/model-build/src/mount.rs` (`MountBuild`: `plan_mount_component`,
`build_mount`, `build_mount_again`, `mounts_out_of_date`,
`build_mount_refresh`, `build_follow_replace`, `build_follow_replace_later`,
`build_mount_set_edit`, `build_mount_pattern`, `landing`; `screw_size_for`,
`screw_length`, `slot_nut_for`; `ProfileHole::RivetNut`, `RivetNutInput`,
`MountRivetNut`, `rivet_nut_for`, `plan_hole`, `past_end`,
`copy_refusal`, `rivet_nut_piece`,
`plan_hardware`'s reach, `hole_json`'s `rivet_nut`; `repeat_plans`,
exported as `mount_repeat_plans`), `core/model-build/src/mount_dissolve.rs`,
`core/model-build/src/mount_cell.rs` (`mount_folds`),
`core/model-build/src/cut_list.rs`, `core/model-build/src/connect.rs`
(`plan_remove`), `core/model-api/src/build.rs` (`mounts_json`,
`mount_preview_json`, `build_mount_edit`'s `pattern`),
`core/model-api/src/components.rs` (`replace_component`, `mount_setup`),
`core/model-api/src/lib.rs` (the `feature` query),
`core/vcs/src/library/mounts.rs`, `core/vcs/src/library/api.rs`
(`build_parts`). The mock kernel's `square_tube_walls`
(`core/model-testkit`) reads long boxes as square tubes for
`segment_crossings`. Tests, in `core/model-tests/build-frames/src/`:
`mount_component_4345_tests.rs` (a bracket with four 5.5 mm holes on a 40
mm profile: the joint, linked points and holes in order, the record, the
Cut List; Tapped at M5's tap drill; the preview; an edit that moves the
holes and keeps their uids; Remove; a repeat of three, each with its own
holes, one removed; Replace by a bracket of 6.6 mm holes edits them in
place, by one without a setup refused with nothing changed; screws in
every hole; refusals in words; the screw size and length rules),
`mount_rivet_nut_4373_tests.rs` (a bracket with four 5.5 mm holes on a 40
x 40 tube with 2 mm walls: the preview, 7 mm holes 2 mm deep naming the
rivet nut at points on the tube's face, four `M5 0.5-3 Steel` rivet nuts
seated on the face under the bracket lying on their heads, four M5x20
screws, the mount not out of date; the reduced head and aluminum's rows
and reach; an 8 mm wall refused in words with nothing changed; the screw
lengths), `mount_component_4374_tests.rs` (a bracket of two 6.6 mm holes
over a B8 profile's slot gets the test library's B8 T-nut in M6 under
each, on an I8 profile the screws and the warning; three brackets 100
apart edited to four 120 apart, then two, and a copy's edit of the
distance; Replace by a plate without holes set up later, its holes added
and the mount made again in place, without `later` refused; a Circular
Pattern about a standing p40's axis mounts one bracket on each side, the
holes' middles at (±20, 0) and (0, ±20), 120 up, one undo step, its set
not edited as a repeat; a Mirror across YZ one on the x- side; a Pattern
on Path along the x+ side three 100 apart as Build's repeat, then edited
as one set; a quarter turn about Y refused, nothing changed;
`build_mounts`' joint and eight features, a point moved before the joint
out of date until `build_mount_refresh`), `mount_edit_4533_tests.rs`,
`mount_dissolve_4578_tests.rs`, `mount_cell_4578_tests.rs`,
`mount_repeat_4606_tests.rs` (three from end A at 100, 100 apart: copies
at 200 and 300, each moved 100 more along the standing profile; from end
B at 300: 400 and 500, towards end A, as are the copies of a set's edit and
of a pattern; a set stored with its copies towards end B stays there when
edited; count 1 none; the mount then puts them there; 1001
refused), `mount_past_end_7311_tests.rs` (a plate 69.85 long on a tube
1000 long: ten from end A at 50, 100 apart, and five from the middle, 200
apart, refused with the copy's number by the preview, the mount and the
set's edit; the first past an end; a hole beside the tube),
`mount_face_holes_6095_tests.rs` (a plate with two face frames,
the second with the holes, and a pin's hole frame: mounted, edited and
taken by Replace on the second with its four holes; `face` and `holes`
given win; a component with one face as before; of a hinge's two leaves in
one plane the first with its own holes, all of them when the joint has no
travel);
`cli.build_mount_end_b_sides` (three from end B on each of the four sides
of a tube joined from another's side, the real kernel: centred on the side,
every hole through the near wall) and `cli.mount_end_b_reported` (the
fifth tube of a reported frame);
`cli.pneumatic_cylinders_library` (the library's foot and flange on a
profile without a setup step); `cli.build_mount_mesh_refused`
(`tools/cli/tests/build_mount_mesh_refused.json`, the real kernel: a
block written to STL and read back into a component is a mesh, and its
mount setup is refused in words).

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

A part on the side can be centred in a free stretch and stay centred there:

- A design saved before the profiles that only touch a side counted opens
  with its parts where they were: `build_parts`' `offset` is then how far
  such a part is from the middle of its free stretch as it is now (-25.4
  for one centred from end A instead of from a 50.8 member across it), and
  `build_edit` with `at.offset` 0 centres it.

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

- `build_parts` gives a member along a sketch line `along.line`:
  `{"align", "rotate", "flip"}`. `build_edit` takes `along.align`,
  `rotate` and `flip` for it (with `along`'s offsets and `config`), the
  joint's turn and shift worked out again; `lie` is refused for it. The
  joints it is in keep its section anew in the same undo step.

### BUILD: profile assemblies > Profiles in parallel

Code: `core/model-build/src/parallel.rs` (`plan_parallel`,
`contact_override`, `parallel_of`, `ParallelCrateOps::edit_parallel`),
`place.rs` (`PlaceKind::Parallel`, `LengthInput::Match`), the record's
`parallel` in `core/model/src/build/mod.rs`, `core/model-api/src/build.rs`
(the preview's `parallel`, `build_parts`' `parallel`). Tests:
`core/model-tests/build-frames/src/parallel_tests.rs` (a 20 x 40 on a
400 mm 20 x 20 crossmember: matched and typed lengths, the three
references, above, below and beside, Rotate, a side with two slots
centred and on a slot, the target moved, turned and longer, a reopened
file, `build_edit`, refusals, side and end placements beside them). The
application: app/COMMANDS.md, BUILD, *Parallel*.

### BUILD: profile assemblies > Drags and travel limits

`build_parts` gives such a part `slides` and `limits` (`min`, `max` and
the defaults, in mm); BUILD's Placement shows them as Min and Max (empty
while a limit is its default), and Linear Component offers them for a
carriage.

### BUILD: profile assemblies > Carriages that move together

- **Stored offset.** The follower's offset (its joint's `position`,
  BUILD's Placement Offset) is rewritten from where it is after each
  command (in that command's undo step), so `build_parts` and Placement
  show where it is: a Rigid joint at offset 0 that moves it onto the
  other carriage gives it that carriage's offset. A bearing on a shaft
  (its slide along the shaft frame's z) has no `from` recorded; its
  offset is from end A, in `build_parts` as in `build_edit`; it has
  travel limits along the shaft as a carriage has along its rail
  ([Drags and travel limits](#drags-and-travel-limits)).

#### BUILD: profile assemblies > A part's automatic name > The standard a part is named by

A size can have a standard of several regions (`ISO 4014` and `JIS B 1180`;
the rows' `standards`, [docs/libraries.md](../../../../docs/libraries.md#standards-and-suppliers-of-rows)).
`standards_region` says by which of them a new part is named:

- The name is kept with the placed component, in its Build record:
  `"standard": {"name": "JIS B 1180", "region": "japan"}`, without `name`
  where the row had none. `designation` in `build_parts`, the component's
  name, `parts_list` (`designation`, `library.standard`) and `build_cut_list`
  follow it, on any computer. Parts of one size named by two standards are two
  rows of the cut list. A design without the field shows what it did.

### BUILD: profile assemblies > A connector's side and slot: Flip and Slot

The record keeps them (`connector_flip`, written only when true;
`connector_slot`, the number chosen, written only when one was), so a save
and reopen and `build_upgrade` leave the connector where it is.
`build_parts` gives a connector's `flip` from its record (another part's:
its `end_b` first), so `build_edit` with the opposite turns it and turns it
back.

Code: `core/model-build/src/connect.rs` (`SlotChoice`, `plan_connects`,
`plan_connect_by`, `edit_connector`, `make_connector`),
`core/model-build/src/place.rs` (`EditInput::slot`),
`core/model/src/build/mod.rs` (`BuildRecord::connector_flip`,
`connector_slot`), `core/model-api/src/build.rs` (the preview's fields).
Test: `core/model-tests/build-frames/src/connector_side_slot_tests.rs`
(a bracket with a side wall at an L of coincident ends and at a butt in
both orders; Flip, Flip again and undo, and `build_parts`' `flip` with
each; Slot 1, Slot 2 and Each on a side of two slots; eleven slots by
number; an edited connector through a save, a reopen and `build_upgrade`;
a nut that stays on its connector's frame when it flips; a bracket's nuts
and screws in its holes over the slots, placed anew when Flip and Slot
move it, and back with an undo).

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

Timber adds to the other answers (the cut list's timber rows: [The cut list](#the-cut-list)):

- `build_parts` adds to each part `kind` (`timber` or null), `grade`,
  `set` (the lead's component or null), `spacing` (the lead's: the
  definition and `count`), `cuts` (`{kind, with, junction, size}`), and
  `board` (a profiled board's `{profile, cover, joined}`, else null).

### BUILD: timber construction > Profiled boards

Tongue and groove boards, shiplap and feather-edge cladding and deck boards
(`build/profiled.rs`, tests `build/profiled_tests.rs`) are
timber members with a `board` block (docs/libraries.md, *Timber parts*):

- **Lists.** A profiled board's `mass` and `volume` come from its
  `board.area`. With profiled boards the cut list adds `profiled: true`,
  each row `profile`, `cover` (mm) and `area` (m², the area covered: the
  cover width × length × quantity; a ripped board covers what is left of
  it up to its cover width), and `totals.area`. `build_parts` gives each
  part's `board`.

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

**What is kept.** The lead (a wall's top plate, a floor's first rim, a
gable roof's ridge board, a mono-pitch roof's first rafter) keeps the
frame's definition in its record (`framing`: `{frame, count}`, its parts
as `{source, config}`, `joins` and `walls` as the frames' leads); every
member's record has `frame` (the lead) and `member`, its place in the
frame: `plate.top.0`, `plate.bottom.0` (`.0`, `.1`, ... when a door cuts
it or it is spliced; a spliced top plate's further pieces `plate.top.0.1`,
...), `stud.start`, `stud.end`, `stud.<k>`, `stud.splice.<n>`
(a backing stud under a plate's joint), `junction.<wall>.<end>`,
`opening.<n>.king.a`, `.trimmer.b`, `.header.<ply>`, `.sill`,
`.cripple.top.<k>`, `.cripple.bottom.<k>`; `rim.<side>`, `joist.<k>`,
`joist.<k>.tail.a`, `opening.<n>.trimmer.a.<i>`, `.header.b.<i>`,
`block.<row>.<k>`; `ridge`, `rafter.a.<k>`, `rafter.b.<k>`,
`rafter.<k>`. `build_parts` adds `frame`, `member` and the lead's
`framing` (`{definition, count}`).

## Panels in the cut list and wood grain

**Grain.** `build_edit` takes `grain` for a panel: `"width"` (along its
design's x) or `"height"` (y), kept in its component's BUILD record;
`null` (or an empty text) takes it back to along its longer side. Another
direction is refused ("the grain runs along the panel's width or
height"), and so is a part that is no panel ("only a panel has a grain
to set"). `build_parts` gives each part `grain`: `{along, set}` for a
panel, null for other parts. A timber member's grain runs along its
length.

### Panels in the cut list and wood grain > A panel's grain in the view and edge banding

`null`, or no edges, takes the banding off. It is kept in the
component's BUILD record (`edge_banding`, `EdgeBanding` in
`core/model/src/build/mod.rs`). Refused in words, nothing changed: an edge a panel
does not have ("an edge band goes on the panel's edges along its width or
its height"), a thickness out of range ("an edge band is more than 0 and
at most 10 mm thick"), a part that is no panel ("only a panel has edge
banding"). `build_parts` gives each part `edge_banding` (`{edges,
thickness}`, null without).

Code: `EdgeBandingInput`, `edge_banding_of` (`core/model-build/src/place.rs`),
`SheetRow` (`core/model-build/src/wood_list.rs`), `build_cut_list` and
`build_parts` (`core/model-api/src/build.rs`), the MCP schema
(`core/mcp/src/schemas/build.rs`). The application's side:
[app/COMMANDS.md](../../../../app/COMMANDS.md), "A panel's grain in the view,
its Grain and Edge Banding". Tests:
`core/model-tests/build-timber/src/panel_joint_tests.rs`
(`a_bodys_own_grain_comes_before_its_panels`,
`edge_banding_gives_the_size_to_cut_and_the_bands_length`),
`grain.rs`'s `a_panels_own_grain_runs_its_way_on_the_faces_along_it`,
`planning_tests/wood_list.rs`'s
`edge_banding_gives_the_size_to_cut_and_the_bands_length`,
`cli.build_panel_grain`, `app.unit`'s `grainProjectionTests`.

## A frame along sketch lines

- **Its records.** Each member's `build_parts` row has `frame` (the
  lead), `member` (`line.1`, `line.2`, ... in the order of the lines),
  `frame_component`, `frame_name` and `frame_kind` (`lines`; a timber
  frame's members `timber`); the lead's `framing` has `name`, `count`
  and `lines` (the `lines` picked) and a null `definition` (a timber
  frame's). The cut list's rows go by frame, as a timber frame's do.

- **Its corners.** `corners` (`mitre`, `butt` or `none`, as
  `build_place`'s `lines.corners`) in that edit, alone or with a swap,
  treats every joint of the frame anew in the same undo step, as a
  placing with those corners treats it: the joints the members keep with
  one another now are left square first (an end joined to a profile outside
  the frame keeps that joint, and `framing.corners` does not count it), then each L mitered or butted (the member of
  the line picked first running through), each T's stem to the near side
  and three or more ends at a point as the placing does, `none` leaving
  every end as drawn; after a swap, at the new size. The treatment is
  recorded with the frame (the lead's `framing.lines.corners`). Without
  `corners` the joints stay as they are, also ones changed one by one
  with `joint`. The lead's `build_parts` row says how the joints are
  treated now in `framing.corners`: `mitre`, `butt` or `none` when every
  joint is as that treatment makes it, `custom` when they are mixed or
  changed one by one. `corners` on one member without `set`, or on a
  part in no such frame, is refused in words (`joint` changes one
  joint). What the treatment cannot make is said in the answer's
  `warnings`, in the placing's words: a miter of members
  that do not meet in a corner, two members stopping at three or more
  ends that would still overlap (their ends left square); the list is
  left out when there is none. Profile Frame shows them in its panel
  while it previews and in the status bar after Change, as Profile
  shows a placing's.

## A sketch's region as a profile's section

- **Its source.** The first placement adds a source of the design for
  the region (`library_sources`, kept in the design file with
  `section`), named after the sketch (`Sketch1 profile`, then `Sketch1
  profile (2)` for another region); each later one of the same region
  uses it again, so the members of one region share it and two regions
  never do, even at equal lengths. Its design is made by MitCad: the
  sketch's curves and points where the sketch solved them, fixed, the
  region extruded along +Z by its length parameter `L` (1000 mm by
  default), the frames `end_a` and `end_b` of a library profile. Its
  `build` says `role: profile`, the length parameter and the section's
  box (`section.width`, `section.height`); no system, no slots, no
  supplier, no material, so the cut list gives no mass. Its designation
  is `<name> L=<length>`. It is not a library's part: `library_parts`
  leaves it out, `update_library_parts` refuses it, and `build_parts`
  names it in each member's row (`section`: `{sketch, region}`, null
  for a library's part).

## Text options of a placed part

- **Lists.** The designation writes an option's text for `{Size}`
  (`HEB 200 EN 10365, Steel S355J2, L=500`), in `build_parts`,
  `build_cut_list`, `parts_list` and the part's automatic name. A cut
  list row of such a part has `size` (`Size HEB 200, Material Steel
  S355J2`), and parts of other texts are other rows with stock of their
  own (`Beam (Size HEB 200, Material Steel S355J2)`). A timber member
  that its row names has `size` only with a text of its own. In
  `parts_list` each option's `value` in `options` is its text. The Build
  workspace's lists and their exports show these answers.

## The source of a Build part

A placed part is made by its derived part, whose `source` says from what;
the record's `source`, and so `build_parts`, the cut list and the parts
list, is always that one. `edit_feature` that gives the derived part another
`source` changes the record in the same undo step, and answers a warning:
the lists are right, but the joints, the lengths and what is placed on the
part stay as they were for the old section, which `build_edit` with `part`
carries over. A source the design does not have is refused. A design saved
with the two apart lists right when it is opened.

## Deleting Build operations

- `operations`: ids of `build_operations`. Also `spacing:<component>` with the
  first mount of a Count set or of a pattern's or a mirror's mounts, whose
  copies name it as their `set` in `build_parts`: the copies go, as
  `build_remove` with `set` takes them (Delete Spacing Set in the context
  menu). `build_operations` lists those mounts as one mount, not as a set.

## Frame plates

`build_parts` gives a plate its `frame_plate` (as the query's entries) and
its `designation`, a member its `frame_plates` (`{"a", "b"}`: the base or
end plate there). `build_cut_list` lists the plates in `plates` with the
end caps, equal ones in one row: `designation`, `width`, `height`,
`thickness`, `area`, `holes` (`4 x 14 mm`), `material`, `mass`,
`quantity`, `frame` (true for these, false for an end cap's); a member's bolt holes are in its row's machining, and a member
cut to a level plate has `level` (`{"a", "b"}`, radians) and the length to
saw, its longest side. A plate goes on a cut sheet by its body like any
other plate, with its holes.

## Copes

`build_end_meets` gives each end its `cope`, null when it comes to no
member: `components` (what it is or would be cut to), `coped`, `gap`,
`angle` (between the two, radians) and `problem` (why it cannot be coped,
in words, else null); its joint's `condition` is then `cope`.
`build_parts` gives a member its `copes` (`{"a", "b"}`: `feature`, `to`,
`gap`, `angle`). `build_cut_list` gives a coped member's row `coped`
(`{"a", "b"}`: the angles, radians) and as its `length` the one to saw:
the longest side.

## Ends trimmed to a face

`build_parts` gives a profile with a trimmed end `trims` (`{"a", "b"}`: `to`
and `gap`, or null). `ends` there and in `build_cut_list` have `turn_angle`
(radians, about the profile's z from its +X tilt) for a cut that leans along
neither side of the section; `tilt` is then the nearest of the four. The cut
list's `length` of such a profile is the one to saw: its longest side.
