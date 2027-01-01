{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "mount_frames",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/mount_frames.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/mount_frames.json)

Mount frames

## Upstream example (not replay-verified)

```json
{
  "occurrence": "O1",
  "query": "mount_frames"
}
```

## Native reference text

Mount frames

| Query | Fields | Result |
|---|---|---|
| `mount_frames` | `occurrence` (a path from the active component; empty: its own) | `component`, `frames`: the mount frames at the marker of the component the path ends in and of those placed in it, each `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `height` (when given; the number its value gives now), `system` (a grid's) or `systems` (a foot's), as the names they are now, `feature`, `occurrence` (its path name), `path`, `frame` (`{origin, x_axis, y_axis, z_axis}` in the design; inside a flexible occurrence where its joints stand now, [Frames in flexible occurrences](#frames-in-flexible-occurrences)) |

### Component libraries > Library designs of several parts

Code: `core/model/src/document/design_parts.rs`, the insert in
`component_options.rs` (`insert_library_read`, `insert_with_options`), the
derived part's `bodies` in `features/derived_part.rs`; the manifest's
`parts` in `core/vcs/src/library/parts.rs` (`part_frames`, `parts_json`),
its use in `library_show` (`core/vcs/src/library/api.rs`,
`component_json`); the browser's Part row in `app/files/LibraryDialogs.cpp`
(`LibraryBrowser::showParts`), the parts and frames read in
`app/library/MountFrames.cpp` (`designPartsOf`, `partMounts`). Tests:
`core/model-tests/links/src/design_parts_tests.rs` (mock kernel: a case of
two parts inserted as two components with their own frames, an option
changed on the lid reaching the shell and undone in one step, a second
case keeping its own options, the parts list's two rows, one part alone,
the refusals,
`a_paste_new_copy_of_a_part_is_in_no_options_group`),
`core/vcs/src/tests/library_parts.rs` (`library_add` with `parts`, the
round trip, `library check`'s errors and warnings, `library_show`'s
`parts` with their frames, a fetched case inserted through the resolver),
the unit test of `part_frames` in `parts.rs` (frames on the bodies, named
by a part, on a fixed plane, suppressed), the app.unit test `mount_frames`
(the parts read, a part's own frames), the ctest `cli.library-parts`
(`library add --part`, `library check`, the case fetched, inserted and
listed).

## Mount frames

  A number stays a number (in the file too, `[3, 2]`); an expression
  becomes a parameter of the joint origin (`cells_x`, `cells_y`,
  `pitch_x`, `height`, ...; unitless for the counts, mm for the pitch and
  the height) as its `offset` does, and the feature query and the file
  give its name. The values are read with the parameters at each
  recompute: cells and a footprint are whole numbers of 1 to 10000, a
  pitch and a height lengths above 0. A value that is not refuses the
  command (`mount: a grid's cells along x must be a whole number, got
  2.5: use floor(…) or round(…) for a whole number`, `mount: the height
  is a length above 0`) and, when a parameter change brings it in, fails
  the joint origin with that message. Everything that reads a frame
  takes the numbers its values give now: `mount_frames`, `mount_preview`
  and a placement on a grid (a grid that a parameter grows takes parts
  on its new cells, the parts on it keep theirs; a grid's `height` that
  a parameter lowers refuses the next part too tall for it, the parts on
  it stay), an inserted part's frames (the source's values with its row
  or options, written into its joint origins as numbers when they are
  made or read again) and the library's `mounts` and `library_check`
  (the design's parameters as saved).

`analysis_shape` with `{"shape": "mount_preview", ...}` and the same
fields gives the part's bodies where the placement puts them, in the
design's coordinates; without `mount` where `insert_component` without
`mount` and `transform` drops the part in, at the active component's
origin (Place Component's preview before a pick). `mount_frames` is class
`model`, `mount_preview` `file IO` (it reads the part as
`insert_component` does); with `library` (and no `path`, `base`,
`copy_into_project` or `parts`) both are `model`, as `insert_component`'s:
a library not installed is refused.

### Mount frames > Systems

- The answers' frames (`mount_frames`, `insert_component`'s `frames`,
  `mount_preview`'s `frames`) give a grid's `system` and a foot's
  `systems` as the names they are now.

## Placing on a hole frame

`at` names the hole's frame in one of these ways, for `insert_component` and
`mount_preview` alike:

| `at` | The frame |
|---|---|
| `frame`: its name, without `geometry` | the mount frame of that name of the occurrence's component or of one placed in it (the `mount_frames` query lists them); a `face`, `grid` or `foot` frame can be named so too, for a frame that goes on it |
| `geometry`: its joint origin (`"F9"`) | that frame; also the joint origin on a derived part's frame (`{"mount": "F7:mount(hole)"}`) |
| `geometry`: the hole's rim or round wall | the `hole` frame of the component at the end of the hole the pin goes in from (`toward`, the other end with `flip`), when one lies there within 0.01 mm with its z out of the hole; without one, the rim or the wall itself. A `shaft` frame only |

## Threaded ends

- `mount_frames` lists a frame's `thread` evaluated: `side`, `designation`,
  `standard`, `major_diameter`, `pitch`, `length`, `shoulder` (null without
  one) or `rim`, and `gap` when it gives one; for an occurrence with the
  values of its row. `mount_preview` and `insert_component`'s `mount` give
  `threads` where two threaded ends meet, as `joint_gap` does; the
  placement is at the default gap.

## Pipe ends

- `mount_frames`, `mount_preview` and `insert_component` give a frame's
  `port` with the values of its row.

## Frames in flexible occurrences

The mount frames of what a flexible occurrence moves are where its joints
stand now, at every depth of nesting
([Flexible subassemblies](assemblies.md#flexible-subassemblies)):

- `mount_frames` gives them there, through every flexible occurrence on the
  way from the root. A rigid occurrence of the same component and the
  component's own design keep theirs.
