{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_mount_preview",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/build_mount_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/build_mount_preview.json)

Mount Component

## Native reference text

Mount Component

| Query | Fields | Result |
|---|---|---|
| `build_mount_preview` | `build_mount`'s fields; `setup` (`{face, holes}`: the picks `build_mount_setup` would take, for a component without its setup) | what `build_mount` would do, nothing changed: `component`, `name`, `target` and `target_name` (the component it goes on), `profile`, `side`, `from` and `offset` (null on a flat face), `on_face`, `holes_in`, `holes_in_assembly`, `holes_note`, `blocked` ([Mount Component on a flat face](#mount-component-on-a-flat-face)), `face`, `from_ends` (`{a, b}`: where the profile's end A and end B are), `lift`, `placement` (`origin`, `x`, `y`, `z` in the design), `holes` (each `frame`, `diameter`, `kind`, `size`, `drill`, `thread`, `depth`, `over_slot`, `at`, `screw_length`, `crossings`, `hardware`, `rivet_nut`, `existing`, `fit`), `warnings`; `moved` and `occurrence` for a component in the design; `copies` with `repeat` ([The preview](#the-preview)) |

### Mount Component > Mounting

`build_mount` (the query `build_mount_preview` takes the same fields and
changes nothing):

```json
{"cmd": "build_mount", "component": "Bracket",
 "at": {"occurrence": "O2", "geometry": {"body": "F5.b0", "face": "..."},
        "point": [20, 0, 500], "offset": 100, "from": "a"},
 "across": 0, "rotate": "90 deg", "flip": false,
 "hole": {"kind": "tapped", "depth": "first_wall"},
 "hardware": {"screw": "iso4762", "washer": true},
 "repeat": {"count": 5, "distance": 150}}
```

- `component`: a component of the design with its mount setup, by uid or
  name; its occurrence in the Build host that no joint places (one
  inserted at the origin) is the one placed, else a new one. A component
  mounted already is refused (repeat it, or mount a copy), and so is
  `setup` (`setup is for the preview only: give the component its mount
  setup first (build_mount_setup)`). `face` (its face frame) and `holes`
  (its hole frames) choose among its frames.

- **The default face and holes belong together.** A hole
  frame with a `diameter` belongs to a face frame when it lies in the
  face's plane (within 0.01 mm), its z is parallel to the face's, and no
  joint of the component lets the part it is on move against the face's
  part (joints with travel join them, and neither rigid groups, grounding
  nor joints without travel hold them together). So a hinge that lies
  flat is mounted by the holes of one leaf. Without `face` the component
  lies on the first face frame that has such holes; without
  `holes` it takes those of the face used. So a foot with a cylinder's face
  and a base lies on the base, by the base's holes, and the hole frame of a
  pin or a bore is no screw hole. With `holes` alone the
  face is the first one that has one of them. When no face frame has such
  holes, the first face frame and every hole frame with a diameter are
  used. A `face` given without holes on it while another face has them is
  refused (`the chosen mount face has no mount holes: choose the face the
  holes are on`). The preview, `build_mount`, `build_mount_edit` and
  Replace choose alike.

- `at`: the profile's side as Build's placements pick it (`occurrence`
  from the Build host, the side's face, the click), `offset` from `from`
  (`a`: the component's near face from end A; `b`: its far face from end
  B; `middle`: its middle from the profile's), or, without `offset`, the
  click (from end A). `side` names the side frame instead of the pick (a
  mount keeps it). A side with two or more slots takes the component
  centred across it; `across` (mm) moves it along the side's y. `rotate`
  turns it in quarter turns about the side's normal, `flip` end for end.

- The joint: a slider between the component's face frame and the side's
  frame, flipped (face to face), its slide bound to `from` as Build's
  side placements are (`build_edit` edits it; the assembly tools too),
  `angle` the turn, `x_offset`/`y_offset` the offset across; on rivet
  nuts `offset` the head's height.

- Per hole, in the profile's component, after the joint: a construction
  point (`coordinates` of the component's hole frame, 0, 0, 0) linked by
  its `datum_links` to the component's occurrence, and a Hole placed
  `at` that point with `plane` the profile's side frame (a flat face
  itself on a face; holes made in the assembly are its own, [Where the
  holes go](#where-the-holes-go))
  (`{"mount": "F5:mount(slot_x+_1)"}`): it starts on the side's face,
  square to it, into the profile. Linked geometry reads the placements at
  its own place in the timeline, so the holes follow the component when
  its joint is edited or it is dragged. The component must allow
  references from others (the default); else it is refused in words. A
  profile whose policy allows no references to others gets its holes in
  the assembly.

- `hole` and `hardware`: [Hole kinds and hardware](#hole-kinds-and-hardware).

- `repeat`: `count` mounts in all (at most 1000), each `distance` further
  along from the one before (towards end B from end A, towards end A from
  end B): the first the component itself, the others copies of it (Paste
  New), each its own component, joint, points, holes and hardware, their
  records' `set` the first; one undo step. The first mount's record keeps
  the `repeat` (`count`, `distance`), as `build_mounts` lists it in
  `mount`.

- **A hole past an end of the profile** (beyond its length and its bodies
  along the side) is refused, whatever its kind and depth: `a hole of the
  component lies past an end of the profile: choose another Offset`; of a
  repeat's copy `a hole of copy 10 of 10 lies past an end of the profile:
  choose a lower Count, a smaller Spacing or another Offset`, the copies
  counted as `count` does, the first mount 1. The preview, `build_mount`
  and `build_mount_edit` with `repeat` say the same. A hole within the
  profile's length that meets no wall (beside it) is refused as `the hole
  meets no wall of … there: choose Through or a distance`. With
  hole kind `none` nothing is cut, and a component past an end is only
  warned of.

- `copy: true` (Shift+Mount's next side): a component mounted already has
  its occurrence pasted as a new component, which carries its mount setup,
  and the copy is mounted with the fields, in one undo step; the answer's
  `component` is the copy. A component not mounted yet is mounted itself.

- `series`: a mounted component whose operation the mount joins, in the
  same undo step ([The mounts of one
  operation](#the-mounts-of-one-operation)); each mount keeps its own
  settings. Another component is refused in words.

- The answer: `{component, occurrence, joint, points, holes, hardware,
  copies, warnings}`; the record's `mount` keeps the fields (without the
  click) to mount again. One undo step `Mount <name>`.

- The Cut List lists the holes as the profile's machining (`at` the side
  frame of the Hole's placement); the linked points are not the profile's
  own features, so identical profiles stay grouped.

- `part_info` reads a mounted component's mount frames from its own
  joint origins (and those of the components it holds), so that Build's
  rules see it as a part.

### Mount Component > The preview

`build_mount_preview` takes `build_mount`'s fields and changes nothing.

```json
{"query": "build_mount_preview", "component": "Bracket",
 "at": {"occurrence": "O1", "point": [10, 1.5, 150], "offset": 100, "from": "a"},
 "hole": {"kind": "drill"}, "repeat": {"count": 3, "distance": 120}}
```

### Mount Component on a flat face > The preview's `on_face`

```json
{"query": "build_mount_preview", "component": "Bracket",
 "at": {"occurrence": "O2", "geometry": {"body": "F5.b0", "face": "F5:top"},
        "point": [60.5, 40.2, 10], "snap": 4}}
```

The same component measured from another edge, where it is:

```json
{"query": "build_mount_preview", "component": "Bracket",
 "at": {"occurrence": "O2", "geometry": {"body": "F5.b0", "face": "F5:top"}, "point": [60.5, 40.2, 10]},
 "measure_from": {"edge": {"body": "F5.b0", "edge": "E{F5:side1|F5:top}"}}}
```

Code: `core/model-build/src/mount_face.rs` (`plan_on_face`, `hole_home`,
`poses`, `landing_face`, `face_mount_json`), `core/model-build/src/mount.rs`,
`core/model/src/document/target_face.rs`, `core/model/src/face_outline.rs`,
`core/model/src/features/joint_place.rs`,
`core/model-build/src/cut_list.rs` (`machined_apart`). Tests:
`core.model.build-frames` (`mount_on_face_tests.rs` and its folder, the
mock kernel),
`cli.build_mount_face` (the real kernel: an imported STEP block, a linked
plate and Update Link, one of four occurrences, four threaded holes) and the
UI test `ui-build-mount-face` (app/command-notes/mount-on-a-face.md).

#### BUILD: profile assemblies > A part's automatic name > The standard a part is named by

A size can have a standard of several regions (`ISO 4014` and `JIS B 1180`;
the rows' `standards`, [docs/libraries.md](../../../../docs/libraries.md#standards-and-suppliers-of-rows)).
`standards_region` says by which of them a new part is named:

- It is `international`, `europe`, `north_america`, `japan`, `korea`, `china`
  or `india`, in every `part` of a Build command (a frame's and a spacing
  set's too), in a `connection`, and in `build_mount`, `build_mount_preview`
  and `build_mount_edit` themselves, for the mount's hardware.
