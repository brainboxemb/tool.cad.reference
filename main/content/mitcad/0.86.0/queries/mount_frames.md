{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "mount_frames",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/mount_frames.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/mount_frames.json)

Mount frames

## Native reference text

Mount frames

| Query | Fields | Result |
|---|---|---|
| `mount_frames` | `occurrence` (a path from the active component; empty: its own) | `component`, `frames`: the mount frames at the marker of the component the path ends in and of those placed in it, each `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `height` (when given; the number its value gives now), `feature`, `occurrence` (its path name), `path`, `frame` (`{origin, x_axis, y_axis, z_axis}` in the design) |

## One part of a library design inserted alone

Code: `core/vcs/src/library/parts.rs` (`part_frames`, `parts_json`), its
use in `library_show` (`core/vcs/src/library/api.rs`, `component_json`);
the browser's Part row in `app/files/LibraryDialogs.cpp`
(`LibraryBrowser::showParts`), the parts and frames read in
`app/library/MountFrames.cpp` (`designPartsOf`, `partMounts`). Tests: the
unit test of `part_frames` in `parts.rs` (frames on the bodies, named by a
part, on a fixed plane, suppressed), `core/vcs/src/tests/library_parts.rs`
(`library_show`'s parts with their frames),
`core/model-tests/links/src/design_parts_tests.rs`
(`a_two_part_insert_exports_to_3mf_as_two_objects`,
`a_paste_new_copy_of_a_part_is_in_no_options_group`) and the app.unit
test `mount_frames` (the parts read, a part's own frames).

## Systems on mount frames and grid boards edge to edge

- The answers' frames (`mount_frames`, `insert_component`'s `frames`,
  `mount_preview`'s `frames`) give a grid's `system` and a foot's
  `systems` as the names they are now.

## Mount frames

  A number stays a number (in the file too, `[3, 2]`, as before); an
  expression becomes a parameter of the joint origin (`cells_x`,
  `cells_y`, `pitch_x`, `height`, ...; unitless for the counts, mm for
  the pitch and the height) as its `offset` does, and the feature query
  and the file give its name. The values are read with the parameters at
  each recompute: cells and a footprint are whole numbers of 1 to 10000,
  a pitch and a height lengths above 0. A value that is not refuses the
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
origin (mitcad#2868: Place Component's preview before a pick). `mount_frames` is class `model`, `mount_preview`
`file IO` (it reads the part as `insert_component` does); with `library` both are `model`, as `insert_component`'s (mitcad#2691).
