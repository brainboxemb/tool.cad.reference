{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "import_print_profile",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/import_print_profile.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/import_print_profile.json)

Print profiles

Native command reference has no JSON Schema for this entry.

## Native reference text

Print profiles

| Command | Fields | Result |
|---|---|---|
| `import_print_profile` | `path`, `dialect`, `into` (`design` the default, `user`, `project`), `project`, `choose` (into the design: the root chooses the printer and process read; true by default) | into the design (one undo step `Import Print Settings plate.3mf`): `printers`, `processes` (`id`, `name`), `materials` (`id`, `name`: a name the design already holds is numbered, `PLA (2)`, `PLA (3)`, ...; `colour`: its appearance's `#RRGGBB`; `source`: the file it came from, mitcad#1728), `chosen`; into a library: `items` (`kind`, `id`, `name`, `version`, `path`); both `dialect` and `report`: `mapped`, `mapped_keys`, `kept`, `kept_keys`, `left_out`, `problems`, `log` |

## Print profiles

**Headless MCP import.** `model_command` permits `import_print_profile` and
`import_slicer_presets` into the design only (`into` omitted or `design`).
`project` paths and library targets are refused. Source paths, including
`folder`, selected presets and every inherited preset, must stay inside the
configured workspace; relative paths start there. The live connection
continues to refuse these file commands. MCP reads neither installed slicer
folders nor print libraries. For inherited JSON use `import_slicer_presets`
with a copied data folder containing `user/<account>/` and/or `system/`;
`import_print_profile` can infer this folder when its preset lies in the
same layout. A standalone inherited JSON file or a missing base is refused.
All array sources are checked before any entry runs, under the command memory
guard. A whole call shares a limit of 4,096 file reads, 4,096 directory entries
and 64 MiB of input bytes plus expanded preset snapshots, including repeated
sources in an array. The existing package reader also bounds unpacked entries and
reads archives in memory without extracting files.

**Import.** `import_print_profile` reads a slicer's settings, never its
geometry:

- a 3MF project: the Bambu Studio family's
  `Metadata/project_settings.config` (the member by the model's
  `Application`: `BambuStudio-`, `OrcaSlicer-`, `QIDIStudio-`; `dialect`
  when the file does not say), PrusaSlicer's `Metadata/Slic3r_PE.config`,
  or Cura's stacks under `Cura/` (the global and extruder stacks' instance
  containers the file carries, the nearest first, and the materials' own
  files for the type, maker, colour and density; values Cura works out
  by formulas are left out);

- a Bambu-family preset (`.json`) or exported bundle (a zip of presets),
  a PrusaSlicer configuration (`.ini`) or config bundle (its `print`,
  `filament` and `printer` sections, `inherits` within the bundle; the
  presets only others inherit from are left out).

| Command | Fields | Result |
|---|---|---|
| `import_slicer_presets` | `dialect` (`bambu_studio`, `orcaslicer`, `qidi_studio`), `folder` (the slicer's data folder, `slicer_presets`' `folder`), `presets` (`[{path, same_name}]`, `same_name` `copy` or `override`), `into` (`design` the default, `user`, `project`), `project` | as `import_print_profile`'s (into the design `printers`, `processes`, `materials`, each `id` and `name`; into a library `items`), the overridden items among them, with `overridden` (`kind`, `id`, `name`; in a library `version`, `path`), `copied` (`kind`, `name`, `from`: the preset's name), `dialect`, `into`, `report` |

## Purge volumes

- **Import** (`import_print_profile` into the design): a Bambu-family
  project's `flush_volumes_matrix` (its first extruder's table, times the
  first entry of its `flush_multiplier`) or a PrusaSlicer project's or configuration's
  `wiping_volumes_matrix` (unless `wiping_volumes_use_custom_matrix` is
  0) becomes the pairs set by hand of its materials, in the same undo
  step; a table of another size is left out (the report says so). None of
  these keys is kept as the slicer's text; the report counts them as
  read.

## A filament's variants per printer and nozzle

- **Import.** `import_print_profile` and `import_slicer_presets` merge the
  presets of one filament into one material: the same name before its
  `@` (any case: "Shop PLA @Bench X", "Shop PLA @Bench Y 0.6 nozzle") and
  the same colour. A preset is for the printers it is compatible with
  (its slicer's `compatible_printers`), else for the printer its name's
  `@` part names ("@Bench X 0.6 nozzle", "@MK4 0.6"; a bare last number
  is a nozzle only when it has a decimal point and is 0.1 to 2 mm, so
  "@Ender 3" is the printer Ender 3), else for any. A
  preset for any printer is the base and the others its variants with
  the values that differ from it; without one the base is the values all
  of them share and each preset's other values its variants. A preset for
  several printers gives each a variant. Two presets for any printer, and
  a filament of one preset, stay as they were. The merged material is
  named as the filament; each variant keeps its preset's own
  `filament_settings_id`, so that a slicer finds its preset. A project's
  purge volumes follow its merged materials.
