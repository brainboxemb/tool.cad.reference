{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_mount_refresh",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_mount_refresh.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_mount_refresh.json)

Mount Component

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_mount_refresh.json)

## Native command JSON Schema

Brings a mounted component's holes along after a later timeline step moved it: its linked points and holes move to the marker, so that they are cut where it is now. One undo step. Result: component and, with set, refreshed (the components whose holes were moved). The build\_mounts query says which mounts are out of date. model\_reference \{"section": "Mount Component"\}. Its reference: model\_reference \{"command": "build\_mount\_refresh"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_mount_refresh" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The mounted component (uid or name) |  |
| ` set ` | ` boolean ` | No | Every mount of its operation (build\_mounts' operation) that is out of date, in the same undo step | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_mount_refresh",
    "component": "Bracket"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Brings a mounted component's holes along after a later timeline step moved it: its linked points and holes move to the marker, so that they are cut where it is now. One undo step. Result: component and, with set, refreshed (the components whose holes were moved). The build_mounts query says which mounts are out of date. model_reference {\"section\": \"Mount Component\"}. Its reference: model_reference {\"command\": \"build_mount_refresh\"}.",
  "examples": [
    {
      "cmd": "build_mount_refresh",
      "component": "Bracket"
    }
  ],
  "properties": {
    "cmd": {
      "const": "build_mount_refresh"
    },
    "component": {
      "description": "The mounted component (uid or name)",
      "type": "string"
    },
    "set": {
      "default": false,
      "description": "Every mount of its operation (build_mounts' operation) that is out of date, in the same undo step",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "component"
  ],
  "title": "build_mount_refresh",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Mount Component

| Command | Fields | Result |
|---|---|---|
| `build_mount_refresh` | `component`, `set` (true: every mount of its operation that is out of date) | `component`, with `set` also `refreshed` (the components whose holes were moved); its points and holes moved to the marker, one undo step `Bring the holes of <name> along` |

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
