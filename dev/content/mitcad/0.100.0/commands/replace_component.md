{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "replace_component",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/replace_component.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/replace_component.json)

Replace Component

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/replace_component.json)

## Native command JSON Schema

Replaces a component with a library's component or with another component of the design, in all its occurrences or the one picked: the occurrences keep their ids, places and joints, and what named the old component's geometry goes to the replacement's. A placed Build profile replaced with a library's profile cut to length is changed as build\_edit with part changes it, and stays a Build part; with anything else it is no Build part and leaves the cut list (the answer's build\_part and warnings). One undo step. Result: component, name, replaced, removed, occurrences, references (what was re-pointed, and to what), unmatched, warnings. model\_reference \{"section": "Replace Component"\}. Its reference: model\_reference \{"command": "replace\_component"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "replace_component" ` | Yes |  |  |
| ` all ` | ` boolean ` | No | Every occurrence of the component; false: the one picked | default: ` true ` |
| ` base ` | ` string ` | No | The folder of a relative path (refused through MCP) |  |
| ` component ` | ` string ` | No | Instead of occurrence: the component to replace (uid or name), its first occurrence |  |
| ` library ` | ` object ` | No | The replacement from a library: the library's id, its version and the component's id (as installed\_libraries lists them), and a configuration row |  |
| ` link ` | ` boolean ` | No | With library: linked (read only), or false: a copy of its design with its history | default: ` true ` |
| ` modeled_threads ` | ` boolean ` | No | With library: its threads modeled in its bodies, as insert\_component's | default: ` false ` |
| ` mount_setup ` | ` string \| object ` | No | A mounted component's replacement without a mount setup: "later" leaves the mount to be set up, or the setup's picks \{"face", "holes", "name"\} as build\_mount\_setup's |  |
| ` name ` | ` string ` | No | The inserted replacement's name; left out: its own |  |
| ` occurrence ` | ` string ` | No | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` parameters ` | ` object ` | No | With library: its options by name, as insert\_component's |  |
| ` path ` | ` string ` | No | A design file instead of library (refused through MCP) |  |
| ` structure ` | ` string ` | No | How a STEP file's assembly comes in (refused through MCP, as path) | enum: ` ["components", "base"] ` |
| ` with ` | ` string ` | No | The replacement: another component of the design (uid or name) |  |


### Structure: ` library `

- ` component ` — ` string ` (required in this object): The component's id in the library
- ` config ` — ` string `: The configuration row to start from; left out: the design's default row
- ` id ` — ` string ` (required in this object): The library's id
- ` rev ` — ` string `: A version: a tag or a commit; left out: the newest installed
- ` standard ` — ` string `: The standard the part is named by when its row names several
- ` url ` — ` string `: The library's address; left out: any installed library of that id

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "replace_component",
    "component": "C2",
    "library": {
      "component": "p20x20",
      "id": "example-profiles"
    }
  },
  {
    "all": false,
    "cmd": "replace_component",
    "occurrence": "O3",
    "with": "C5"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Replaces a component with a library's component or with another component of the design, in all its occurrences or the one picked: the occurrences keep their ids, places and joints, and what named the old component's geometry goes to the replacement's. A placed Build profile replaced with a library's profile cut to length is changed as build_edit with part changes it, and stays a Build part; with anything else it is no Build part and leaves the cut list (the answer's build_part and warnings). One undo step. Result: component, name, replaced, removed, occurrences, references (what was re-pointed, and to what), unmatched, warnings. model_reference {\"section\": \"Replace Component\"}. Its reference: model_reference {\"command\": \"replace_component\"}.",
  "examples": [
    {
      "cmd": "replace_component",
      "component": "C2",
      "library": {
        "component": "p20x20",
        "id": "example-profiles"
      }
    },
    {
      "all": false,
      "cmd": "replace_component",
      "occurrence": "O3",
      "with": "C5"
    }
  ],
  "properties": {
    "all": {
      "default": true,
      "description": "Every occurrence of the component; false: the one picked",
      "type": "boolean"
    },
    "base": {
      "description": "The folder of a relative path (refused through MCP)",
      "type": "string"
    },
    "cmd": {
      "const": "replace_component"
    },
    "component": {
      "description": "Instead of occurrence: the component to replace (uid or name), its first occurrence",
      "type": "string"
    },
    "library": {
      "additionalProperties": false,
      "description": "The replacement from a library: the library's id, its version and the component's id (as installed_libraries lists them), and a configuration row",
      "properties": {
        "component": {
          "description": "The component's id in the library",
          "type": "string"
        },
        "config": {
          "description": "The configuration row to start from; left out: the design's default row",
          "type": "string"
        },
        "id": {
          "description": "The library's id",
          "type": "string"
        },
        "rev": {
          "description": "A version: a tag or a commit; left out: the newest installed",
          "type": "string"
        },
        "standard": {
          "description": "The standard the part is named by when its row names several",
          "type": "string"
        },
        "url": {
          "description": "The library's address; left out: any installed library of that id",
          "type": "string"
        }
      },
      "required": [
        "id",
        "component"
      ],
      "type": "object"
    },
    "link": {
      "default": true,
      "description": "With library: linked (read only), or false: a copy of its design with its history",
      "type": "boolean"
    },
    "modeled_threads": {
      "default": false,
      "description": "With library: its threads modeled in its bodies, as insert_component's",
      "type": "boolean"
    },
    "mount_setup": {
      "description": "A mounted component's replacement without a mount setup: \"later\" leaves the mount to be set up, or the setup's picks {\"face\", \"holes\", \"name\"} as build_mount_setup's",
      "type": [
        "string",
        "object"
      ]
    },
    "name": {
      "description": "The inserted replacement's name; left out: its own",
      "type": "string"
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
      "type": "string"
    },
    "parameters": {
      "additionalProperties": {
        "type": [
          "number",
          "string",
          "boolean"
        ]
      },
      "description": "With library: its options by name, as insert_component's",
      "type": "object"
    },
    "path": {
      "description": "A design file instead of library (refused through MCP)",
      "type": "string"
    },
    "structure": {
      "description": "How a STEP file's assembly comes in (refused through MCP, as path)",
      "enum": [
        "components",
        "base"
      ],
      "type": "string"
    },
    "with": {
      "description": "The replacement: another component of the design (uid or name)",
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "replace_component",
  "type": "object",
  "x-mitcad-restrictions": [
    "occurrence or component, one of them; library or with, one of them.",
    "MCP runs it only with library, a component of a library installed in MitCad (read from this computer, never fetched), or with another component of the design; path and base read a design file and are refused, and a library that is not installed is refused: install it in MitCad first.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Replace Component

| Command | Fields | Result |
|---|---|---|
| `replace_component` | `occurrence` (uid or path) or `component` (uid or name: its first occurrence); the replacement: `path` (a design file; or a STEP or IGES file, `.step`, `.stp`, `.iges`, `.igs` in any case, with `structure` for a STEP assembly; or a circuit board's `.kicad_pcb`), `library` (a library part, as `insert_component`'s, its row in `config`) or `with` (another component of the design, uid or name); `link` (a design file or library part: default true, linked, else copied with its history; a STEP or IGES file: false only; a board: true only); `parameters` (a design file or library part inserted with options, as `insert_component`'s: an open table's options); `modeled_threads` (a library part's, default false, [Modeled Threads](#modeled-threads-of-a-library-component)); `structure` (a STEP or IGES file only: `components`, the default, or `base`, as `import_file`'s); `all` (default true: every occurrence of the component; false: the one picked); `base` (the folder of relative paths; left out: the design file's); `name` (the inserted replacement's, checked as `insert_component`'s: in all occurrences it keeps its own instead of taking the old one's); `mount_setup` (a mounted component's replacement without a mount setup, [Replacing Build and mounted parts](#replacing-build-and-mounted-parts)) | `component` (the replacement), `name` (its name now), `replaced` (the old component), `removed` (true: it went, no occurrence of it was left), `occurrences` (those that place the replacement now), `references` (each origin or pick that named the old component's geometry, in timeline order: `feature`, `feature_name`, `slot` (a joint's `a`, `b`, `origin`, `from`, `to`, `row 2 (insert): a`, `origin 1`; a joint origin's direction `a: direction`; another feature's field, `projections 1`, `plane`, `bodies 2`), `matched` (`name`, `geometry`, `order`: a mount frame [paired by order](#how-mount-frames-are-paired), to be checked, or null: unmatched) and `message`, in words), `unmatched` (how many found no match), `inserted_name` (the replacement took the old component's name: the name it was inserted with, which `name` gives it; null otherwise, and when that name is only the old one numbered, `Bracket (1)`), `mount_setup_needed` (with `mount_setup: "later"`), `warnings`; with `modeled_threads` `cosmetic_threads` and `cosmetic_threads_message` |

### Options of inserted components > Which components have options

A library part whose design has options, linked without `parameters`
(placed in its row unchanged: Place Component's card left as it opened),
is linked as its bodies in its row as before (its name, designation and
body names, its version and row with `update_library_parts`), and its
library record says it has options (`"options": true`). It has them all
the same: `"has_options": true`, and the `configure` and `form` queries
with `component` answer its library design's options in its row, with no
values of its own (`parameters` empty). `set_component_parameters` on it
replaces it, in every place (or in the one `occurrence`), by the same
library part inserted with the values and the row given, as
`replace_component` does (its occurrences, the joints on them and its
origins, hidden or shown, stay), in one undo step `Change Options of …`; from
then on it is a component with options. Its stored properties (a typed
`Part number`, `Supplier`, `BOM Structure`) stay too, which
`replace_component` itself does not keep, and so do those of the
components inside it. In every place (its only
`occurrence` is that too) its name follows as **Names** above says:
`ISO 4017 M6x20` with Size M10 is `ISO 4017 M10x20`, a name typed stays.
What is on its faces stays on them in the new size, and what is on one the
new options leave out is marked and named in `link_messages`
([Linked faces followed on a
reread](linked-designs.md#linked-faces-followed-on-a-reread),
"Components with options").
`replace_component` itself keeps the old name, or takes the one it is given.
A copy (`"link": false`) has the design's own parameters and no options.

#### Geometry of other components > Sketch profiles of another component > Profile links through copies, moves, saves and replacements

A profile reference's `link` is kept, or rewritten as the other occurrence
links are, by every edit that moves occurrences, features or components,
in every feature that takes profiles (the list above). The body stays where
the design shows the regions:

- **Replace Component** (`replace_component`): a profile reference picked
  at a replaced occurrence names the matching sketch of the replacement (by
  name and type, then by order, as the other picks), with the same link.
  Without a matching sketch it keeps the old one and fails with `… no
  longer shows their sketch`.

### Inserting designs as components > Components inside a replaced board or design

`replace_component` of a component with components inside it (a board's
footprints, a design linked with its components) pairs each occurrence
inside the old component with one inside the replacement, at every depth:
of the same reference (a footprint's reference, `R1`; a linked design's
component by its name in the design; a name numbered as a free name,
`Bolt (1)`, as the name without the number) at the same place, else of the
same reference (the counterpart of the same number first), else of any at
the same place.

### Joints > Joint references through copies

- **`replace_component`** matches an origin's `direction` as it matches
  the origin's geometry (by name, else by place, faces, edges and
  vertices shared with the other references; construction geometry,
  sketch curves and mount frames by the feature map, a frame by its own
  name ([How mount frames are
  paired](linked-designs.md#how-mount-frames-are-paired)); an origin axis or a
  fixed axis of the occurrence stays) and reports it as a row of
  `references` of its own, `slot` `a: direction` (`b: direction`,
  `origin: direction`), with `matched` and a `message` in words: `its
  direction is along the replacement's edge of the same name`, or,
  unmatched, `the replacement has no edge that matches its direction by
  name or by place; the direction is lost, and the joint fails until it
  is given a new one`. An unmatched direction is marked as the origin's
  geometry is (on a face of the replacement no face is,
  `FaceName::replaced`), so the joint stays and keeps its direction
  field; it then fails with `the geometry its direction was along is
  gone: its component was replaced or its file changed, and nothing there
  matches it; pick a new direction in Edit Joint` (also for a face a
  linked design read again does not have, `linked_faces.rs`). An as-built
  slider's line is matched as slot `slide direction`.

### A design linked with its components > A new linked subassembly starts Flexible

`insert_component` with `link` (its default) of a design with
components, with or without `config` and `parameters`, and another
placement of a linked component the design already has in the same
options (`reused`), make the new occurrence Flexible when the mechanism it
keeps can move: a joint or as-built joint of the linked component, or of a
placement nested in it that the design makes flexible, that is not
suppressed (a row's suppression leaves it out of the link), has a free
motion that is not driven and whose limits leave it travel, and does not
join two parts the design holds fixed (grounded, the component's own
bodies, or tied to those or to each other by a rigid group). Otherwise,
and for a copy, a flat link (chosen parts, a design without components)
and a library part, the occurrence is rigid. The default is part of the
insert's undo step (`Insert <file>`), so one undo takes the occurrence and
its state away; nested placements keep the states the design gives them.
Nothing sets it later: existing occurrences, opening a design,
`update_link`, `replace_component` (whose inserted occurrence goes) and
copies keep their own state, and `set_occurrence_flexible` with `false`
keeps a new placement rigid through saving, reopening and updating the
link. The answer of `insert_component` does not say it; the `components`
query's `flexible` of the occurrence and the `joints` query's `flexible`
entry show it.

## Replace Component

`replace_component` swaps a component for another design file, a STEP,
IGES or circuit board file, a library part or another component of the
design, in all its occurrences (`all`, the default) or in the one picked
(This one), and keeps what held it wherever the replacement has the
geometry. One undo step, `Replace Bracket with Bracket_v2` (the old
component's name, then the replacement's as inserted).

```json
{"cmd": "replace_component", "occurrence": "O3", "path": "parts/Bracket_v2.mitcad",
 "base": "/project/designs"}
{"cmd": "replace_component", "occurrence": "O3", "path": "parts/HD-45.step"}
{"cmd": "replace_component", "occurrence": "O3", "path": "boards/switchover.kicad_pcb"}
```

Code: `core/model/src/document/replace_component.rs` (`ReplaceWith::Import`,
`ReplaceWith::Board`, `is_import_replacement_path`; the other features'
picks in `replace_component/picks.rs`), `core/model-base/src/topo.rs`
(`FaceName::replaced`), `Kernel::vertex_positions`
(`core/model-base/src/kernel.rs`; OCCT: `datum_vertex_points` in
`core/cpp/bridge/datum.cpp`), the command in
`core/model-api/src/components.rs` (`replace_component`: the path's kind,
`link`, `structure`, `mount_setup`). Tests:
`core/model-tests/links/src/replace_component_tests.rs` (mock kernel: an
edited copy with the same face names keeps both joints; a replacement
without one block keeps the other block's joint by place and reports the
broken one; all occurrences and This one; one undo step and redo; another
component of the design, and refused while it is made after the joint; a
joint on a vertex the replacement renamed in place stays by place; a
sketch's projection follows to the replacement's face in This one and in
All occurrences, and one without a match stays marked and listed; a
library part in another row and with an open table's options; a
projection of a sketch the replacement has no counterpart for stays marked
and listed in both modes; This one with a sketch projecting through both
occurrences re-points the one and keeps the other; a sketch projecting a
derived body's face follows the derive to the replacement and builds; a
derive of a body the replacement does not have fails in words and the
design reads back; a projection seen in a saved Position follows, or stays
marked and listed, with its Position kept), `core/model-tests/links/src/replace_component_files_4113_tests.rs`
(mock kernel: a component imported from a STEP file with a joint on its top
face, replaced by a copy of the file written again with the part moved 10
mm along x and its faces in another order: the joint stays on the top face,
matched by place, the copy takes the old name, is not linked, and one undo
takes it back; `link: true` refused. A board inserted with options of its
own and a joint on its body, replaced by the same `.kicad_pcb` in another
folder: its options, its name and the joint kept, matched by name, the link
on the new path and up to date; `link: false` refused),
`core/model-tests/links/src/replace_component_frames_6931_tests.rs` (mock
kernel: mount frames, [How mount frames are
paired](#how-mount-frames-are-paired)),
`core/model-tests/links/src/replace_component_patterns_6580_tests.rs` (mock
kernel: the axes of a Circular Pattern, the path of a Pattern on Path and
the plane of a Mirror of components go to the replacement's, the copies
with them; without a counterpart each is counted, marked and said; an axis
on an occurrence that keeps the component stays),
`core/model-tests/links/src/replace_component_7075_tests.rs` (mock kernel:
features of a linked region, and a sweep and lofts of curves as a profile,
marked; a surface sweep's curves and a revolution's axis follow the region
to the replacement's sketch; each undone),
`core/model-tests/links/src/replace_component_7250_tests.rs` (mock kernel: a
pattern's boundary, two equal marks in a loft, a sweep and a cell grid, and a
Flex item's port matched to a face that is no end, each kept, marked and
undone; the same section, point or region picked twice refused), the unit
tests of the matching, of the marked picks and the derived names
(`replace_component/picks.rs`) and of
the missing body's ids (`core/model-base/src/ids.rs`); the application's
panel in `app/COMMANDS.md`, "Replace Component".

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Built-in materials and library appearances** are taken by their ids.
  **A material of the source design's own** (made there, or brought from
  a material library, with its `reference`) is copied into the design
  once and found again for every further body and insert: the same
  material by its id, else one of the same name (a numbered copy's name,
  `Oak (2)`, counts) or of the same material library `reference`, the
  design's own or a built-in, **whose density and every property agree**
  (Young's modulus, Poisson's ratio, yield and tensile strength,
  elongation, the endurance limit, the thermal values, the stress–strain
  curve and the S-N curve, point by point; a value or curve not given
  agrees only with one not given). A material with print settings (a
  filament) is found by its id or name only, not by its `reference`: one
  made from the built-in PLA (`based_on`) keeps that one's reference and
  values, and comes with its own name and print settings. A material of
  the same name with another value is a material of its own: an S355J2 of
  355 MPa from a thin component and one of 295 MPa from a thick component
  are `S355J2` and `S355J2 (2)`, and each body keeps its own strength, whichever
  component came first. This holds for an insert, linked or as a copy,
  for an update of a link and for `replace_component`; a design saved
  before keeps the materials it has until a link of it takes a changed
  source. A copy brought in gets a free id and name (`oak_2`, `Oak (2)`)
  when the design has another material of that id or name. The source's
  own appearances come
  the same way (their images from where the source keeps them: a
  library's embedded, a file's by their absolute path); one whose image
  cannot be read is left out, and the body shows its material's look.

### Mount frames > Origins of inserted components

A library part that `replace_component` inserts takes the setting of the
library part it replaces, hidden or shown, in the same undo step; in place
of a component that is from no library it is hidden. So does the
component that `set_component_parameters` or `set_occurrence_parameters`
makes of a library part: in place of a part in its row at its first change
of options, or for one `occurrence` alone, whose old component keeps its
setting for the others. A replacement the design already has (`with`, or a
component `reused` in the new values) keeps its own. Code: `Document::replacement`
(`core/model/src/document/replace_component.rs`). Tests:
`a_change_of_options_leaves_show_origins_as_it_was_7602`
(`core/model-tests/links/src/component_options_tests.rs`),
`an_occurrence_gives_its_origins_setting_only_to_a_component_made_for_it`
(`component_reuse_tests.rs` beside it) and
`a_library_components_origins_are_hidden_for_it_alone_unless_asked`
(`core/model-tests/joints/src/mount_system_3997_tests.rs`: a board on its
mount frame goes with the new size).

### Mount Component > Replacing Build and mounted parts

After `replace_component` re-pointed what held the old component, a Build
part's record moves to the replacement in the same undo step (the
Replace's label), with what it added: a connector's holes and fasteners
stay its own (the fasteners' `added_by` names the replacement). A placed
profile is different: a library's profile cut to length takes its place as
`build_edit` with `part` does it (*Replace Component*), and anything else
is no Build part, so that its record goes.

- **A replacement without a mount setup** is refused in words (`<name>
  has no mount setup: pick the face it lies on and its mount holes, then
  replace again`), with nothing changed: the old component stays, unless
  `replace_component` takes `mount_setup`:
  - `"later"`: the replacement takes the Build record (and keeps the
    joint, points and holes as Replace left them), with the warning
    `<name> has no mount setup yet: ...`; the answer has
    `mount_setup_needed: true`. `build_mount_edit` on it once it has a
    setup mounts it again (the same points and holes, new diameters).
  - `{"face": ..., "holes": [...], "name": ...}`: picks on the
    replacement's bodies, as `build_mount_setup`'s; the setup is made on
    it in the same undo step and it is mounted again at once.
  - A replacement that has a setup ignores `mount_setup`. A replacement
    of the design (`with`) gets the picks' setup before Replace moves the
    mount after it; with `"later"` the mount moves after it without a
    setup.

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

## A linked skeleton's parameters

- **When the link goes** (its last occurrence deleted, options or chosen
  parts given to it, its component converted to features), each of its
  parameters that something uses becomes a user parameter with its last
  value (`Height no longer follows a linked design: it is a user parameter
  of this design now, with its last value`), and the others go.
  `replace_component` of all occurrences hands them to the replacement's
  parameters of the same name first.

## Modeled Threads of a library component

| Where | Field |
|---|---|
| `insert_component`, `replace_component` with `library` | `modeled_threads` (default false) |
| `set_component_parameters` | `modeled_threads` (true or false; left out: as it is), alone or with `parameters` and `config`, for every occurrence or for `occurrence` alone. One undo step |
| The answers of `set_component_parameters`, `library_parts`, the `configure` and `form` queries of a component or a library's component, `library_show`, `library_search`, `library_configure` | `threads`: whether the component has a thread, modeled or not (null: not known, a library whose index was written before it kept the threads). `modeled_threads`: the choice, false or true, or null where there is nothing to choose: no cosmetic thread in the row, or no library component |
| `mount_preview` and its `analysis_shape` with `library` | `modeled_threads` (default false): the bodies with their threads modeled, as the insert makes them |
| The answers of `insert_component`, `replace_component` and `mount_preview` with `modeled_threads`, and of `set_component_parameters`, `set_occurrence_parameters` and the `configure` and `form` queries of a component whose choice is on (the two queries without values to try) | `cosmetic_threads`: how many of its threads stay cosmetic all the same (0: all are modeled); with any, `cosmetic_threads_message`: that in words. Neither is there while the choice is off |

### Picks on drawing views > References to a replaced component

`replace_component` pairs the occurrences inside the replaced component
with the replacement's ([assemblies.md](assemblies.md),
"Components inside a replaced board or design"). Beside the origins of
joints and constraints, these references to a component inside it follow
the pairing:

- **Other features' picks** (a sketch's plane on a footprint's face, its
  projections, a derive's bodies, construction geometry, tools: the picks
  Replace Component re-points on the replaced component itself) read
  through a path into a component inside the replaced occurrence
  (`O3/O7`): the path goes through the paired occurrence (`O3/O15`), the
  body to the paired component's body by its features, a face, edge or
  vertex to that component's of the same name, else at the same place,
  and a sketch or construction geometry by the feature map. The row's
  `matched` is `name`, or `geometry` when the occurrence or the geometry
  was found by place. A pick the paired component has no match for is
  marked on that component's first body (as an unmatched pick on the
  replacement is, `matched` null). Without a paired component (or one
  without bodies) the path is cut at the replaced occurrence and the pick
  is marked on the replacement ("its face was on a component inside the
  replaced one; …").

- **Drawings' references**, in all occurrences: a view's chosen or
  recorded bodies and its occurrence, annotations' and dimensions' picks,
  drawn lines' and lines' styles, the edge a local section's depth is
  measured to, a sheet's hatching choices, the leaders and offsets between
  its views, and a cut sheet's parts, whose occurrence path (from the
  drawing's component) goes into a component inside the replaced one.
  Their paths go through the paired occurrences, their bodies, faces and
  edges to the paired component's, matched as the picks are (the paths of
  comments, decals and selection sets into it go through the paired
  occurrences too; their bodies and faces follow where a drawing's or a
  feature's reference renamed the same ones). Each annotation's pick is a
  row of the answer with `feature` null and `drawing` the drawing's id
  (`D1`), `feature_name` the drawing's name and `slot` its view and
  annotation (`view 1, annotation 3`), or the link between views
  (`link 2`); what a view records it shows, a sheet's hatching and a cut
  sheet's parts are re-pointed without a row unless they have no match
  (`slot` `view 1`, `hatching`, `part 4`). A
  reference without a match keeps its path and names and is listed with
  `matched` null ("… the drawing reports it as not found until it is
  picked again"); the drawing then reports it as it reports any body or
  face it does not find. Such a replace keeps the old component and
  changes no drawing. Drawings of a component inside the replaced one go
  with that component.

#### BUILD: profile assemblies > A part's automatic name > The standard a part is named by

A size can have a standard of several regions (`ISO 4014` and `JIS B 1180`;
the rows' `standards`, [docs/libraries.md](../../../../docs/libraries.md#standards-and-suppliers-of-rows)).
`standards_region` says by which of them a new part is named:

- A part placed already keeps its own as long as it is of the same component,
  whatever region is given: with `build_edit`, `build_swap_fasteners`, a
  frame's or a set's edit and `build_mount_edit`. In a row that has not the
  kept standard it takes the first of the kept region. Made from another
  component, it takes the region given. `replace_component` with
  `library.standard` names a profile by that standard.

## Another part for placed profiles

[`replace_component`](linked-designs.md#replace-component) of a placed
profile by a library's profile cut to length is this change. Connectors are
removed and connected again; screws and nuts are swapped with
`build_swap_fasteners`.

## Display States

- A state that hides a component's origins (`folders`) also hides those of
  the component that takes its place by `replace_component`,
  `set_component_parameters` or `set_occurrence_parameters`, in the same
  undo step. A component inside the replacement takes the
  setting of the one it is paired with ([Components inside a replaced board
  or design](assemblies.md#components-inside-a-replaced-board-or-design)).
  When only some occurrences change, the old component's setting stays for
  the others. A replacement that was in the design when the state was saved
  keeps the setting the state has for it. Code:
  `DocState::keep_hidden_origins` (`document/display_states.rs`).
