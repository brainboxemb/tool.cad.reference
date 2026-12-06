{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "print_settings",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/print_settings.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/print_settings.json)

A filament's variants per printer and nozzle

## Native reference text

A filament's variants per printer and nozzle

| Query | Fields | Result |
|---|---|---|
| `print_settings` | as in [Print profiles](commands-2.md#print-profiles) | `filament` also gives `variant` (`{"printer", "nozzle", "label", "match"}`, `label` "Bench X, 0.4 mm nozzle", `match` `exact` or `printer`; null: the base) and `variants` (how many the material has); a value the variant gives is marked with its `variant` (its label) |

Print profiles

| Query | Fields | Result |
|---|---|---|
| `print_settings` | `body` (uid or name) with `occurrence` (the path that places it), or `occurrence` (a path), or `component`; the root's when none is given | `levels` (`owner`, `level`, `name`: nearest first), `printer` and `process`: `profile` (`id`, `name`, `owner`, `level`, `owner_name`: the nearest chosen) and `values`, `filament`: `material` (`id`, `name`) and `values`; each value `key`, `name`, `value`, `text`, `unit`, `from` (`property`: `owner`, `level`, `owner_name`; `profile`: `profile`, `profile_name`, `owner`, `level`, `owner_name`; `material`: `material`, `material_name`); `slicer`: each slicer key's `slicer`, `key`, `value` and where it comes from |

## A filament's variants per printer and nozzle

- **Resolution.** What a body prints with ([Print profiles](commands-2.md#print-profiles),
  `print_settings`, the export) takes the material's values with the
  variant its printer picks over them: the variant of the printer and its
  nozzle (`match` `exact`), else one of the printer for any nozzle, else
  the printer's of the nearest nozzle (`printer`), else none (the base).
  The printer profile's names (its printer model, its name and its
  slicers' preset names, each also without the nozzle) and its
  `nozzle_diameter` (else the nozzle its name says) are what is matched,
  in any case and spacing.

## Material and process notes

Its `label` is `{"text": …, "lines": […]}`, worked out whenever the
annotations are asked for, so that it follows the design:

- A process note: `Printer: <profile>` and `Process: <profile>`, the
  printer and process profiles the body prints with (the nearest level's
  choice, `Slicer default` when none chose one), then each printer or
  process value set on the body, its occurrences or its components
  rather than taken from a profile, as `print_settings` gives it, in the
  key map's order: `["Printer: Bench", "Process: Standard", "Walls: 5"]`.

## A filament's colour is its appearance

- **What prints.** The appearance a body prints with is its own, else
  that of the component whose default material it is made of, else the
  material's default; `print_settings`' `filament` gives it as
  `appearance`, and its colour is the filament's `filament_colour`.
  The [export](commands-2.md#print-profiles) makes a filament slot per material and
  appearance in the order of first use: two bodies of one material in two
  colours are two slots with the same values (the material's and its
  variant's) and different colours, as the slicer's colour map and an
  automatic material system take them. The `purge_volumes` query makes
  the same slots (each with its `appearance`, a material in two slots
  named `PLA Basic (Black)`); between two colours of one material the
  volume is their colours', never one set by hand (the design's volumes
  are by material). The warning for more filaments than the printer has
  slots counts these slots.

## A body's own print values from the Make tab

- **Add Print Value…** sets the chosen printer or process key on the
  body at the value the body prints with now: `set_property` with the
  body's uid as `owner`, `set` `Print Process` (or `Print Printer`), the
  key and the `value` that `print_settings` gives for the body (its
  `values[].value`, as the profile or the nearer level holds it). One
  undo step, `Set perimeters`. A value typed on the card afterwards is
  another `set_property` (`Set perimeters` again).

- These are the body-level properties of [The `Print` property
  sets](commands-2.md#print-profiles): `print_settings` gives them `from: property`,
  `level: body`, `make_differences` lists their plain names, and the 3MF
  exports write them as the body's own (PrusaSlicer's object `perimeters`,
  Bambu Studio's part `wall_loops`, Cura's `wall_line_count`).

## Print plates

- **Plate settings:** process values of the key map (the `Print Process`
  set, not the keys kept per slicer), in its JSON form, as a profile keeps
  them. The plate is a level of the settings order: profile < plate <
  component < occurrence < body. Its values come after the design's own
  (the root's values and its profiles) and before every component's,
  occurrence's and body's, so a body's own value still wins. A body prints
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
  not placed; mitcad#1807: `print_settings` of each gives the settings
  the export gives it), `unplaced` the placements on no plate.

- `print_settings` takes `"plate"` (id or name): the settings on that
  plate; left out, a body's or an occurrence's own plate.

## Print profiles

**Export.** `export` of a 3MF with `dialect` (`bambu_studio`,
`orcaslicer`, `qidi_studio`, `prusaslicer`, `cura`; [3MF](commands.md#3mf)) writes
each body's effective settings (`print_settings` of its placements
written, a part per group that prints alike: below): the printer and
process values every part shares as the project's, the others per part,
a filament slot per distinct material in the order of first use (more
materials than the printer's filament slots is a warning). The result
adds `dialect`, `filaments` (each part's slot from 1) and `warnings` (values a slicer does not take). A value out of
the range a dialect takes (Bambu Studio's -1 for "automatic" in
`raft_first_layer_expansion`, `tree_support_wall_count`, which OrcaSlicer
refuses; the key map's `range` of the dialect key) is left out of that
dialect's file, and the slicer keeps its default, with a warning.
