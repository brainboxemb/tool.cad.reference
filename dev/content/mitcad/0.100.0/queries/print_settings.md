{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "print_settings",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/print_settings.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/print_settings.json)

Print profiles \> The Print property sets

## Upstream example (not replay-verified)

```json
{
  "body": "F2.b0",
  "query": "print_settings"
}
```

## Native reference text

Print profiles > The Print property sets

| Query | Fields | Result |
|---|---|---|
| `print_settings` | `body` (uid or name) with `occurrence` (the path that places it), or `occurrence` (a path), or `component`; the root's when none is given; `plate` (a [print plate](#print-plates)'s id or name: the settings on that plate; left out, a body's or an occurrence's own plate) | `levels` (`owner`, `level`, `name`: nearest first), `plate` (`{id, name}` of the plate it prints on, null without plates), `printer` and `process`: `profile` (`id`, `name`, `owner`, `level`, `owner_name`: the nearest chosen) and `values`, `filament`: `material` (`id`, `name`), `appearance` (the one it prints with: its own, else that of the component whose default material it is made of, else the material's default), `variant` (`{"printer", "nozzle", "label", "match"}`, `label` "Bench X, 0.4 mm nozzle", `match` `exact` or `printer`; null: the base), `variants` (how many the material has) and `values`; each value `key`, `name`, `value`, `text`, `unit`, `from` (`property`: `owner`, `level`, `owner_name`; `profile`: `profile`, `profile_name`, `owner`, `level`, `owner_name`; `material`: `material`, `material_name`; `plate`: `plate`, `level` `plate`, `owner_name`), and `variant` (its label) for a value the variant gives; `slicer`: each slicer key's `slicer`, `key`, `value` and where it comes from |

### Print profiles > The Print property sets

**A body's own values from the Make tab.** The Make tab's body card adds
and clears a body's own print values with the property commands; there
is no command of its own:

- **Add Print Value…** sets the chosen printer or process key on the
  body at the value the body prints with: `set_property` with the
  body's uid as `owner`, `set` `Print Process` (or `Print Printer`), the
  key and the `value` that `print_settings` gives for the body (its
  `values[].value`, as the profile or the nearer level holds it). One
  undo step, `Set perimeters`. A value typed on the card afterwards is
  another `set_property` (`Set perimeters` again). 100 % infill can bring
  the pattern with it, a second `set_property` before it in the same undo
  step ([100 % infill](#100--infill-and-its-patterns)).

- These are the body-level properties of the `Print` property sets:
  `print_settings` gives them `from: property`, `level: body`,
  [`make_differences`](#bodies-that-differ-from-their-component) lists
  their plain names, and the 3MF exports write them as the body's own
  (PrusaSlicer's object `perimeters`, Bambu Studio's part `wall_loops`,
  Cura's `wall_line_count`). Test:
  `a_print_value_added_to_a_body_reaches_the_3mf_export`
  (`core/model-tests/print/src/print_files_tests.rs`, mock kernel).

### Print profiles > Export to a slicer

`export` of a 3MF with `dialect` (`bambu_studio`,
`orcaslicer`, `qidi_studio`, `prusaslicer`, `cura`; [3MF](import-export.md#3mf)) writes
each body's effective settings (`print_settings` of its placements
written, a part per group that prints alike: below): the printer and
process values every part shares as the project's, the others per part,
a filament slot per distinct material and appearance in the order of
first use (more slots than the printer's filament slots is a warning).
The result adds `dialect`, `filaments` (each part's slot from 1) and
`warnings` (values a slicer does not take). A value out of
the range a dialect takes (Bambu Studio's -1 for "automatic" in
`raft_first_layer_expansion`, `tree_support_wall_count`, which OrcaSlicer
refuses; the key map's `range` of the dialect key) is left out of that
dialect's file, and the slicer keeps its default, with a warning. Whether
the file carries settings at all is decided by what is chosen ([Print
jobs: geometry only or a print project](#print-jobs-geometry-only-or-a-print-project)).
STL files carry no settings.

## A filament's variants

- **Resolution.** What a body prints with ([Print profiles](#print-profiles),
  `print_settings`, the export) takes the material's values with the
  variant its printer picks over them: the variant of the printer and its
  nozzle (`match` `exact`), else one of the printer for any nozzle, else
  the printer's of the nearest nozzle (`printer`), else none (the base).
  The printer profile's names (its printer model, its name and its
  slicers' preset names, each also without the nozzle) and its
  `nozzle_diameter` (else the nozzle its name says) are what is matched,
  in any case and spacing.

The material commands take the variants:

| With variants | Fields | Result |
|---|---|---|
| `body_material` | as in [Materials](app-and-agents.md#materials) | also `variant` (as `print_settings`', null: the base) for a material with variants |

## A filament's colour is its appearance

- **What prints.** The appearance a body prints with is its own, else
  that of the component whose default material it is made of, else the
  material's default; `print_settings`' `filament` gives it as
  `appearance`, and its colour is the filament's `filament_colour`.
  The [export](#export-to-a-slicer) makes a filament slot per material and
  appearance in the order of first use: two bodies of one material in two
  colours are two slots with the same values (the material's and its
  variant's) and different colours, as the slicer's colour map and an
  automatic material system take them. The `purge_volumes` query makes
  the same slots ([Purge volumes](#purge-volumes)). The warning for more
  filaments than the printer has slots counts these slots.

## Print plates

- **Plate settings:** process values of the key map (the `Print Process`
  set, not the keys kept per slicer), in its JSON form, as a profile keeps
  them. The plate is a level of the settings order: profile < plate <
  component < occurrence < body. Its values come after the design's own
  (the root's values and its profiles) and before every component's,
  occurrence's and body's, so a body's own value wins. A body prints
  on the plate of its own item, else of the outermost occurrence item of
  its placement, else the first plate (none without plates);
  `print_settings` gives a value from the plate as `{"from": "plate",
  "plate": "plate2", "level": "plate", "owner_name": "Vase"}` and names the
  plate (`"plate": {"id", "name"}`, null without one).

Queries:

- `{"query": "print_plates"}` → `{"plates": [{"id", "name", "index",
  "items": [{"body" | "occurrence", "name", "count", "missing": true when
  gone}], "values": [{"key", "name", "value", "text"}], "pieces",
  "bodies": [{"body", "name", "occurrence", "occurrence_name"}]}],
  "unplaced": [{"body", "name", "occurrence", "occurrence_name"}]}`:
  `pieces` the objects the plate prints (the first plate's with the
  placements on no plate), `bodies` each placement it prints once, as
  the export makes them (a body item's first shown placement, an
  occurrence item's bodies by their paths, `occurrence` empty for a body
  not placed; `print_settings` of each gives the settings
  the export gives it), `unplaced` the placements on no plate. Nozzle
  assignments add `nozzles`, `filaments` and `printer_nozzles` ([Nozzle
  assignments of print plates](#nozzle-assignments-of-print-plates)).

- `print_settings` takes `"plate"` (id or name): the settings on that
  plate; left out, a body's or an occurrence's own plate.

## Infill Zones: infill_zones

**Which zones count.** The body's last Infill Zones feature that is built,
not suppressed and before the timeline marker. Outside its zones the
body's own `fill_density` stays. The zones go with the body and its plate;
they stay where they were made when a later feature changes the body.
`print_settings` of the body gives them as `infill_zones`
(`{feature, name, zones: [{density, share}], mean}`), and `print_estimate`
counts them and gives the same per body.

## Materials

What bodies are made of (`core/model-leaves/src/material.rs`,
`document/materials.rs`, `api/materials.rs`). A material is an object:

| Query | Fields | Result |
|---|---|---|
| `materials` | | the built-in materials the design does not replace, in their order, then the design's: the fields above, `built_in`, `replaces_built_in` (a design's material with a built-in's id), `class` (its own or worked out, as in `library_items`), `class_fixed` (true when print settings make it an FDM plastic), `display_color` (its appearance's), `appearances` (every one it offers, its default first; the default alone without a list, none without an appearance), `bodies` (uids of bodies that name it), `components` (whose default it is) and `component_appearances` (`{"C2": "plastic_black"}`: the components that chose one of its appearances) |
| `body_material` | `body`, `occurrence` (the path that places it, `O1/O4` or names) | the material's fields and `source`: `body` (with `made_from`, the body whose material it is, when the body takes the material of the body it was made from), `component` (with `component`, whose default it is) or `default` (the built-in default's fields, steel, which stands for a density only: the body has no material; with `print_material`, `id` and `name` of what a slicer gets meanwhile: the print default `pla`); `appearance_set_by_hand`; for a material with variants `variant` (as `print_settings`' `filament` gives it, null: the base) |
| `material_conflicts` | `bodies`, `material` (null: their components' default) | `bodies`: `{uid, name, appearance}` of those whose appearance was set by hand and would change: the new material does not offer it |

## Material and process notes

Its `label` is `{"text": …, "lines": […]}`, worked out whenever the
annotations are asked for, so that it follows the design:

- A process note: `Printer: <profile>` and `Process: <profile>`, the
  printer and process profiles the body prints with (the nearest level's
  choice, `Slicer default` when none chose one), then each printer or
  process value set on the body, its occurrences or its components
  rather than taken from a profile, as `print_settings` gives it, in the
  key map's order: `["Printer: Bench", "Process: Standard", "Walls: 5"]`.

## Simulation: print strength

Its print values come from the first body's print settings (the
`print_settings` levels: body, occurrence, component, plate, the
design's): `layer_height`, `extrusion_width` (a percentage of the
nozzle's diameter turned into mm; 0, automatic, gives none),
`perimeters`, `top_solid_layers`, `bottom_solid_layers`, `fill_density`
and `fill_pattern`. The build direction is up from the bed of the body's
print orientation (`set_print_orientation`), in the design's axes, else
+Z. Every body of the study takes them; a body whose own values differ
from them keeps the study from being solved, and the check names it. The
study's own `print` part sets any of them instead:

```json
{"cmd": "add_simulation_study", "kind": "print_strength", "bodies": ["F1.b0"],
 "print": {"layer_height": 0.2, "infill_density": 30, "infill_pattern": "gyroid",
           "build_direction": [0, 0, 1], "shear_strength_z": 15}}
```
