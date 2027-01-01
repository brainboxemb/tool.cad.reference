{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_mounts",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/build_mounts.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/build_mounts.json)

Mount Component

## Upstream example (not replay-verified)

```json
{
  "query": "build_mounts"
}
```

## Native reference text

Mount Component

| Query | Fields | Result |
|---|---|---|
| `build_mounts` | none | `mounts`: each mounted component with `component`, `name`, `occurrence`, `joint`, `adds`, `features`, `mount`, `out_of_date`, `message`, `hardware`, `set`, `operation`, `operation_kind`, `breaks_spacing`, `setup`, `component_features`, `copied`; `count` ([The mounts listed](#the-mounts-listed)) |

### Mount Component > Mounting

`build_mount` (the query `build_mount_preview` takes the same fields and
changes nothing):

- `repeat`: `count` mounts in all (at most 1000), each `distance` further
  along from the one before (towards end B from end A, towards end A from
  end B): the first the component itself, the others copies of it (Paste
  New), each its own component, joint, points, holes and hardware, their
  records' `set` the first; one undo step. The first mount's record keeps
  the `repeat` (`count`, `distance`), as `build_mounts` lists it in
  `mount`.

### Mount Component > Hole kinds and hardware

- **Rivet nuts** (`kind` `rivet_nut`, the rivet nuts of [Rivet
  nuts](#rivet-nuts)) in each hole of a profile without a slot there, such
  as a tube:
  - The size: `rivet_nut.size`, else the screw size the component's hole
    is a clearance of (`screw_size_for`, as Tapped: 5.5 mm is M5); a size without a rivet nut (M4 to M10) is refused
    in words. `head` `flat` (default) or `reduced`, `material` `steel`
    (default) or `aluminum`.
  - The hole: per hole, in the profile's component, a Hole of the rivet
    nut's mounting hole (`RivetNut::hole`, 7 mm for M5), naming it
    (`"rivet_nut": {"size": "M5"}`), no thread, `extent` `distance` the
    wall: through the first wall whatever `depth` says. The wall is
    measured under the hole as `first_wall` measures it, and
    `RivetNut::grip_for` chooses the shortest grip that holds it within
    0.01 mm; no grip holding it is refused in words, with nothing changed:
    `the wall is too thick for a rivet nut M5: it is 8 mm thick, and the
    rivet nut grips walls 0.5 to 5.5 mm thick; choose another size or a
    drilled or tapped hole` (too thin likewise). A hole over a slot is
    refused (`… a rivet nut needs a wall to grip: choose Slot nut there`),
    a hole that meets no wall too.
  - The component lies on the rivet nuts' heads: the mount's joint has
    `offset` the head's height (the highest head of its holes; 1 mm for an
    M5 flat head, 0.6 mm reduced), along the side's normal. Each linked
    point is on the hole frame's axis where it meets the side's face
    (`coordinates` 0, 0 and the lift along the hole frame's z), so that the
    Hole starts on the profile's face; `build_mounts`' out-of-date check
    reads the point's coordinates in the hole frame.
  - The rivet nut: per hole, whether `hardware` is given or not, the
    library component of its head (`RivetNutHead::component`:
    `rivet-nut-flat`, `rivet-nut-reduced`) in the row `RivetNut::row`
    (`M5 0.5-3 Steel`), of `hardware`'s library when it names one, else
    MitCad's component library; held rigidly by its `seat` frame (shaft,
    under the head, z along the body) on the component's hole frame moved
    by the lift onto the profile's face (a `frame_override` shift), not
    flipped: its body in the hole, its head on the wall under the
    component. A rivet nut the library cannot give is a warning (`the
    rivet nut of the hole … is left out: …`). It is hardware of the mount
    (`adds`, `added_by` the component), made anew when the mount is
    edited.
  - The screw (with `hardware`): of the rivet nut's thread, on the hole
    frame as the other kinds' screws; its length when left out the
    component's wall at the hole, the washer and the rivet nut's
    `screw_reach` (the head's height and the body's length: 12.5 mm for M5
    flat 0.5-3), the next standard length up: a 4 mm bracket on M5 flat
    rivet nuts takes M5x20.
  - The preview gives `lift`, and per hole `kind` `rivet_nut`, `drill`
    (the mounting hole), `depth` (the wall) and `rivet_nut` `{size, head,
    material, wall, grip, component, row, reach}`.

### Mount Component > Editing and keeping a mount up to date

- **Holes out of date.** A timeline step added after the mount that moves
  the component (a new joint, a Move feature) is not seen by its points.
  `build_mounts` lists the mount `out_of_date` with the `message` in words
  (`The holes of <name> are out of date: a later step moved it. Bring them
  along to cut them where it is now.`); `build_mount_refresh`
  (`component`) moves its points and holes to the marker, after that
  step, one undo step `Bring the holes of <name> along`; with `"set":
  true` those of every mount of its operation that is out of date (`Bring
  the holes of <n> mounts of <name> along`). The application marks such
  components and offers it (app/COMMANDS.md).

### Mount Component > A mount dissolved or removed

- **`build_mount_dissolve`** `{"component": "Bracket"}`: the mounted
  component's Build record (role `mounted`, its `adds` and `mount`) is
  dropped and everything the mount made is kept as it is: the component's
  occurrence and its joint, the linked points, the holes, and the screws,
  washers and nuts, each still a Build fastener of its own but not added
  by the mount (`added_by` cleared). Nothing in the timeline changes. One
  undo step, `Dissolve the mount of Bracket`. Refused in words for a
  component that is not mounted (`Bracket is not mounted by Mount
  Component: there is no mount to dissolve`). Afterwards
  `build_mounts` does not list it and `build_mount_edit` refuses it
  (`Bracket is no mounted component`).

### Mount Component > The mounts listed

`build_mounts` lists each mounted component with:

- `component`, `name`, `occurrence` (the component's occurrence in the
  Build host, as `at.occurrence` names a path from it), `joint` (the joint
  that places it), `mount` (the record's fields, with a repeated set's
  `repeat`; a shaft mount's with `kind` `shaft`), `out_of_date` and
  `message` (above). A set measured from end B whose stored copies lie
  towards end B although its `distance` is positive (older versions made
  such) has its `repeat`'s `distance` listed with the sign turned, the way
  the copies lie, so that editing the set keeps them there;

- `adds`: what the mount made, its construction points and holes (`F12`)
  and its hardware (`C5`); an application opens the mount's panel on any
  of them and loads it from `mount`;

- `features`: the features it added (the linked points first, then the
  holes; the application's timeline marks them while the mount is out of
  date);

- `hardware`: each part the mount added with its `component`, `name`,
  `part` (its derived part) and `joint` (the joint that places it);

- `set`: the lead of the repeated set or pattern it is in (null for none);

- `operation`, `operation_kind` and `breaks_spacing`: the [operation that
  made it with others](#the-mounts-of-one-operation) (null, null and false
  for a mount alone);

- `setup`: the mounted component's mount setup frames (its
  `mount:<frame>` joint origins, `build_mount_setup`'s or carried by a
  copy, in the component or a component placed in it, `F12`); a setup is
  listed in one mount only, the component's earliest in the timeline (a
  setup several mounts share is in the first's), and a setup with no
  mount is in no list;

- `component_features` and `copied`: for a mount that made its component
  (`copied` true for a copy `build_mount`'s `copy`, a repeat or a pattern
  pasted), the copy's own features: the run of its features right before
  the mount's own first feature in the timeline (its plate, its Base),
  without the setup frames; empty for a component mounted itself, whose
  own features are not the mount's. None of these is one of a mount's own
  features. The record keeps `copied` (a Build record's field, written by
  the mount that pasted the copy, cleared when Replace moves the record to
  another component).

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

## Mount Component: a shaft into a hole

The record: the component's Build record (role `mounted`) keeps the joint
and no `adds`, its `mount` the fields with `kind` `shaft`
(`build_mounts`' `mount.kind`). `build_mounts` lists it, the timeline's
mount cell holds its joint, `build_mount_dissolve` and `build_mount_remove`
take it as any mount, also in an operation of several, where a shaft
mounted again stays. `build_mount_edit` (and Build's edit of a mounted
component) mounts it again with the fields given over its record's
(`hole`, `flip`; a profile mount's field is refused in words: `a shaft
mount is changed by its shaft, hole, depth, joint, angle, flip and
clearance`). A repeat or a pattern of a shaft mount is refused in words.
Replace Component of a shaft-mounted component needs no mount setup
([Replacing Build and mounted
parts](#replacing-build-and-mounted-parts)).
`build_mount_setup` refuses a round face, pointing here ([Mount
setup](#mount-setup)).

## The mounts of one operation

One Mount Component often mounts several components. `build_mounts` gives
each of them the operation that made it, so that an application shows them
as one (the timeline's one cell with its mounted components as a tree):

- `operation`: the component of the operation's first mount (the one
  mounted first, whichever component was made first), the same for every
  mount of it; null for a mount alone;

- `operation_kind`:
  - `repeat`: a Count set (`build_mount`'s and `build_mount_edit`'s
    `repeat`), edited as one set by any of its mounts;
  - `pattern`: a pattern's or a mirror's copies with the mount they copy
    (`build_mount_edit`'s `pattern`); each is edited alone;
  - `series`: what one panel mounted one after the other (`build_mount`'s
    and `build_mount_shaft`'s `series`), on profiles and as shafts in
    holes; each keeps its own settings. A Count set or a pattern joined to
    a series is in it whole, and is still edited as one set;

- `breaks_spacing`: true for a mount between the first and the last of a
  Count set, without which the others are no longer evenly spaced.

### Mount Component on a flat face > Where it lies

The component is held by a **Rigid** joint whose origin B is the face with a
`place` of its own (`edge1`, `edge2` or `center`, `distance1`, `distance2`,
`align`, `toward`): it follows the face when the face moves, and keeps its
distances when the face changes its size. `build_mounts` lists `place`,
`center` and `existing` in `mount` as `build_mount` takes them.
