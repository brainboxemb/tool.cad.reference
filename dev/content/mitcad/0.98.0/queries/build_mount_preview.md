{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "build_mount_preview",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/build_mount_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/build_mount_preview.json)

Mount Component

## Native reference text

Mount Component

| Query | Fields | Result |
|---|---|---|
| `build_mount_preview` | `build_mount`'s fields; `setup` (`{face, holes}`: the picks `build_mount_setup` would take, for a component without its setup) | what `build_mount` would do, nothing changed: `component`, `name`, `profile`, `side`, `face`, `from`, `offset`, `from_ends` (`{a, b}`: where the profile's end A and end B are), `lift`, `placement` (`origin`, `x`, `y`, `z` in the design), `holes` (each `frame`, `diameter`, `kind`, `size`, `drill`, `thread`, `depth`, `over_slot`, `at`, `screw_length`, `crossings`, `hardware`, `rivet_nut`), `warnings`; `moved` and `occurrence` for a component in the design; `copies` with `repeat` ([The preview](#the-preview)) |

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
  face's plane (within 0.01 mm) and its z is parallel to the face's.
  Without `face` the component lies on the first face frame that has such
  holes; without `holes` it takes those of the face used. So a foot with a
  cylinder's face and a base lies on the base, by the base's holes, and the
  hole frame of a pin or a bore is no screw hole. With `holes` alone the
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
  `at` that point with `plane` the profile's side frame
  (`{"mount": "F5:mount(slot_x+_1)"}`): it starts on the side's face,
  square to it, into the profile. Linked geometry reads the placements at
  its own place in the timeline, so the holes follow the component when
  its joint is edited or it is dragged. The profile's component must
  allow references to others and the component references from others
  (both by default); else it is refused in words.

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
  meets no wall of … there: choose Through Profile or a distance`. With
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
