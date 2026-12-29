{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sheet_process",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/sheet_process.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/sheet_process.json)

Queries \> sheet\_process

## Native reference text

### sheet_process

```json
{"query": "sheet_process","component":"C0"}
```

`component` is optional (the active one when left out; MCP read-only). The
answer gives the profile of the component's newest sheet rules at the
marker (suppressed rules left out), else of its material, and the commands
the profiles filter:

```json
{"component":"C0","rules":"F1","process":"board","label":"Board","source":"rules",
 "commands":[{"command":"sheet.corner_relief","available":false,
   "reason":"Corner reliefs are for metal sheet; this part's sheet rules are for board."},
  {"command":"sheet.glue_flap","available":true}, …],
 "boards":[{"id":"c_flute","name":"Corrugated C flute 4 mm","thickness":4,"flute":"C","deduction":4}, …]}
```

- `rules` is null when the component has no sheet rules; then every
  command is available.
- `source` is `rules` (the rules name their `process`), `material` (the
  material's or its class's profile) or `default` (metal).
- `commands`: each filtered command with `available`, and when it is not
  available the `reason` in words, as the disabled command's tooltip shows
  it ("Finger joints are for laser-cut sheet (plywood, MDF, acrylic); this
  part's sheet rules are for board."). Filtered: Corner Relief and Hem
  (metal); Jog (metal and board); Glue Flap, Standard Box and Export Die
  Line (board); Finger Joint, T-Nut Slot, Kerf Bend and Flat Pack (laser
  sheet). The other sheet
  commands are offered for every profile.
- `boards`: the board profile's boards (`id`, `name`, `thickness`, `flute`,
  `deduction`), which [add_standard_box](#add_standard_box)'s `board` names.

Each sheet body's profile, allowance method and kerf: the
[sheet_bodies](#sheet_bodies) query. The profiles themselves: [Sheet process
profiles](#sheet-process-profiles).

Code: `sheet_process_json` in `core/model/src/document/flat_patterns.rs`,
`PROCESS_COMMANDS`, `fits` and `BOARD_PRESETS` in
`core/model-leaves/src/sheet/process.rs`.


## Sheet process profiles

The [sheet_rules](#sheet_rules) fields of the profile:

| Field | Meaning |
|---|---|
| `process` | `metal`, `board` or `laser_sheet`. Left out, the rules' component's material gives it: the material's own `sheet_process` (`create_material` and `edit_material` take it, null takes it away), else its class's (metal for Metal, laser sheet for Wood and General Plastic), else metal. Board is never taken from a class: a board material says so by its own `sheet_process`. |
| `kerf` | mm, at least 0, default 0: the width the cutting beam takes away. Cut sheets compensate each part for its own rules' ([Kerf compensation of cut sheets](#kerf-compensation-of-cut-sheets)), and a kerf bend's slits take it as their width when the lattice gives none. |
| `flute` | The board's flute, for the crease table. |

The Materials window's **Sheet Process** (By Class, which names the class's
profile, or Metal, Board, Laser Sheet) sets a material's `sheet_process`
(`edit_material`).

## Materials

What bodies are made of (`core/model-leaves/src/material.rs`,
`document/materials.rs`, `api/materials.rs`). A material is an object:

| Field | Meaning |
|---|---|
| `id` | letters, digits, `_`, `-`, and `/` between parts (`<vendor>/<product>`) |
| `name` | unique among the materials the design shows |
| `density` | g/cm³ |
| `appearance`, `appearances` | the default appearance a body gets with it (an id of the [appearances](#appearances)) and the others it offers, in order ([A body's appearance and its material](#a-bodys-appearance-and-its-material)) |
| `class` | `metal`, `plastic`, `fdm_plastic`, `resin`, `wood` or `other` ([Material classes](#material-classes)) |
| `filament` | values of the `Print Filament` set of the [print key map](printing.md#print-settings-key-map) by key: `filament_type`, `temperature`, `bed_temperature`, …; no `filament_colour`, which is its appearance's ([A filament's colour is its appearance](printing.md#a-filaments-colour-is-its-appearance)); the density is the material's own, not a `filament_density`. A key that names a slicer's own preset, `filament_settings_id`, holds `{"<slicer id>": "<name>", ...}`: the slicer's filament preset the material is based on, which a 3MF export writes as the filament's preset and as the preset it inherits from (in `inherits_group` for the Bambu Studio family, in PrusaSlicer's `inherits_cummulative`; an imported user preset inherits from its system preset instead, [A user preset's system preset](printing.md#a-user-presets-system-preset)); a material without one is written under its own name, inheriting from nothing (`print_files_tests`) |
| `slicer` | a slicer's filament settings the key map does not have, by slicer id: its keys as text, written back only to that slicer ([Print profiles](printing.md#print-profiles)) |
| `variants` | `[{"printer", "nozzle", "filament", "slicer"}]`: its values for other printers and nozzles, each only what differs from the material's own ([A filament's variants per printer and nozzle](printing.md#a-filaments-variants-per-printer-and-nozzle)) |
| `properties`, `reference` | mechanical and thermal values and where they came from ([Material properties](#material-properties)) |
| `sheet_process` | `metal`, `board` or `laser_sheet`: how a sheet of it is cut ([Sheet process profiles](sheet-metal.md#sheet-process-profiles)) |
| `machining` | `{"group", "numbers"}`: how it is machined ([What a material cuts like](#what-a-material-cuts-like)); left out: it has no cutting values |
| `based_on` | the material it was made from |
| `version`, `origin` | its version in its library, and `{"library", "id", "version"}`: where the design's copy came from (a library's or an import's; [Print profiles](printing.md#print-profiles)) |

| Command | Fields | Result |
|---|---|---|
| `create_material` | `id` (the next free `custom<n>` when left out), `name` (`Material 1`, `Material 2`, ... when left out, never `New …`; a copy `<its source's name> (copy)`, `(copy 2)`, ..., a copy of a copy counted on from its source's name; free among the design's and the libraries' names), `density`, `appearance`, `appearances`, `filament`, `slicer`, `variants`, `class` (stored on the material, but `plastic` for `fdm_plastic` when the material has print settings, which make it an FDM plastic anyway; left out, a copy keeps its source's class and a new one is stored as worked out, see `library_items`; a new `wood` one without `appearance` or `appearances` gets the class's look, `wood_oak`), `sheet_process`, `based_on` (a material whose fields it starts from, by id, or a library's item `{library, id}`: Duplicate, with the appearances it carries; 1 g/cm³ and nothing else without it), `version`, `origin`, `machining`, `properties`, `reference`, `dataset` (an entry of the [material dataset](#material-properties); not with `based_on`), `library` (`user` or `project`: made as a new item file of that library, [Items where they live](printing.md#print-profiles)), `project` | `id`; undo step `Create Material Acme PETG` (with a library item's appearances, one step). With `library`: `id`, `library`, `version` (1), `path`, the file's undo step; `version` and `origin` refused |
| `edit_material` | `id`, and the fields that change: `name`, `density`, `appearance` (null: none), `appearances`, `filament` (its keys are set, a key with null removed), `slicer` (a slicer's own keys by slicer id, a key with null removed), `variants` (every variant, in the place of those it has), `variant` (one: `{"printer", "nozzle", "filament"}` sets its values, a key with null removed, and makes it when the material has none of that printer and nozzle; `{"printer", "nozzle", "remove": true}` removes it), `class`, `sheet_process` (null takes it away), `version`, `origin`, `machining`, `properties`, `reference`; `library`, `project` (that library's item: the change applied key by key on its newest version and the design's copies) | undo step `Edit Material Acme PETG` unless nothing changes; a built-in one is refused (`create_material` with `based_on`, or with its id, makes one the design can change); `dataset` is refused. With `library`: `version` (the library's new one; the old one when nothing changed), `path`, one undo step for the file and the design's copies; `version` and `origin` refused |
| `delete_material` | `id`; `library`, `project` (that library's item file) | `bodies` and `components` that named it: they use the built-in of the same id when the deleted one took its place, else none of their own; its hand-set purge volumes go with it ([Purge volumes](printing.md#purge-volumes)); undo step `Delete Material Acme PETG`. With `library`: `path` (removed), `kept` (the design's copies that stay, its own unsaved items from then on: those bodies or components use), `removed` (unused copies taken out); one undo step with the file |
| `set_component_material` | `component` (uid, `C0` the root, or name), `material` (an id, or null: none of its own), `appearance_id` (one of the material's appearances for the component's bodies without one of their own; left out: the material's default; refused without a material), `library` (`base`, `user`, `project`: `material` is that library's item), `project` | `{}`; undo step `Set Default Material of Arm` unless nothing changes; a library's item is copied in first (or the design's copy of it reused) in the same step |
| `set_body_material` | `uid`, `material` (a built-in id below or one of the design's materials; with `library` that library's item; null: none of its own), `appearance` (`replace`: the material's appearance becomes the body's; `keep`: the body keeps its own; left out: replace unless the body's appearance was set by hand), or `appearance_id` (instead of `appearance`, refused together: the appearance for the body, one the material offers or one that joins its list), `library` (`base`, `user`, `project`), `project`, or `expression` (a text: a material id, else the name of one material; [Bindings](core.md#bindings-values-from-expressions)) | `{}`; undo step `Set Material of Body1` (material, appearance and the material's grown list together; a library's item copied in, or the design's copy of it reused, in the same step); nothing recomputed; the body must exist at the marker |
