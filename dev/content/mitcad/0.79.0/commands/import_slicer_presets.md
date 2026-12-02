{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "import_slicer_presets",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/import_slicer_presets.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/import_slicer_presets.json)

A filament's variants per printer and nozzle

Native command reference has no JSON Schema for this entry.

## Native reference text

A filament's variants per printer and nozzle

| Command | Fields | Result |
|---|---|---|
| `import_slicer_presets` | as in [Print profiles](commands-2.md#print-profiles), and `printers`, `merge_separate` | as there, `merged` (`[{"id", "name", "from"}]`, `from` the ids merged) with `merge_separate` |

Print profiles

| Command | Fields | Result |
|---|---|---|
| `import_slicer_presets` | `dialect` (`bambu_studio`, `orcaslicer`, `qidi_studio`), `folder` (the slicer's data folder, `slicer_presets`' `folder`), `presets` (`[{path, same_name}]`, `same_name` `copy` or `override`), `into` (`design` the default, `user`, `project`), `project` | as `import_print_profile`'s (into the design `printers`, `processes`, `materials`, each `id` and `name`; into a library `items`), the overridden items among them, with `overridden` (`kind`, `id`, `name`; in a library `version`, `path`), `copied` (`kind`, `name`, `from`: the preset's name), `dialect`, `into`, `report` |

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

- **The printers in use.** `import_slicer_presets`' `printers`
  (`[{"printer", "nozzle"}]`, a nozzle null or left out for any) keeps
  only the presets and variants of those printers and nozzles; a preset
  for any printer always comes in. All when left out.

- **Materials kept apart.** Designs and libraries from before have one
  material per preset ("Shop PLA @Bench X" and "Shop PLA @Bench Y"); they
  load unchanged, without variants. `slicer_presets`' `merge` lists the
  target's groups of them (two or more plastics of one filament and
  colour, one of them for a printer, that can be merged: `[{"name",
  "items": [{"id", "name"}]}]`), `import_slicer_presets` with
  `merge_separate` merges them first in the same undo step (`merged` in
  its answer; `presets` may then be empty), and `merge_materials` merges
  some by id.

## Print profiles

**The printers of a process** (mitcad#1216: the Processes manager's
groups by printer and the process pickers' order, `app/COMMANDS.md`). A
process row of `library_items` also gives `printers`
(`[{"printer", "nozzle"}]`, empty: any printer), by the rule of the
filament presets ([A filament's variants per printer and nozzle](commands.md#a-filaments-variants-per-printer-and-nozzle), Import): the
printers of the process's `compatible_printers` (any slicer's kept text,
a JSON list or `"a";"b"`), else the printer its name's `@` part names
("0.20mm Standard @Bench X 0.6 nozzle" is Bench X with a 0.6 mm nozzle),
else none; each printer named without its nozzle. A printer row also
gives `printer_names`, the names it goes by (its printer model, its name
and its slicers' preset names, each also without the nozzle), which a
process's printers are matched against in any case and spacing. The
import of an installed slicer's presets (`import_slicer_presets`) keeps a
process's or filament's `compatible_printers` as the slicer has it, and
an empty list of a preset's own does not hide the list of the preset it
inherits from. Tests: `process_printers_tests` (`core/model-tests/print`)
and `print_profile::tests`.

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
