{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "filament_changes",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/filament_changes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/filament_changes.json)

Filament changes at print heights

## Native reference text

Filament changes at print heights

| Query | Fields | Result |
|---|---|---|
| `filament_changes` | `plate` (id or name; the design's own schedule when left out), `trial` (an event not in the schedule: [a trial event](#a-trial-event-mitcad1800)) | `plate` (`{id, name}` or null), `inherited` (the plate takes the design's), `layer_height`, `first_layer_height` (the plate's process), `changes`: `[{height, kind, material, appearance, message, material_name, color, boundary, print_z, layer}]` (`boundary` the layer boundary it happens at, `print_z` what the slicer gets, `layer` that layer's number from 1; `left_out` for the earlier of two on one boundary; `error` for an unknown material), `notes`, `schedules`: `[{plate, name, events}]` of the whole design; with `trial` also `trial`: `{height, place, body, warning}` |

## Filament changes at print heights

**Export** (`export` of a 3MF with a `dialect`; the result's
`filament_changes` lists each event written: `{plate, height, print_z,
layer, kind, material}`, `plate` from 0 in the design's plates' order):

- **PrusaSlicer** (`Metadata/Prusa_Slicer_custom_gcode_per_print_z.xml`,
  as PrusaSlicer 2.9.7's own reader and writer in
  `src/libslic3r/Format/3mf.cpp` take it): a `custom_gcodes_per_print_z`
  element per bed (`bed_idx`; bed 0 always, the others with events), a
  `code` per event and the `mode`. A change is a colour change (`type`
  0, M600 from the printer profile) of the plate's extruder (`extruder` 1
  in a project of one filament) with the filament's `color`; a pause is
  `type` 1 with its message as `extra`. A colour change keeps the first
  filament's settings: a warning says so when the two differ in type or
  temperatures.

- **The Bambu family** (Bambu Studio, OrcaSlicer, QIDI Studio:
  `Metadata/custom_gcode_per_layer.xml`, as their `bbs_3mf.cpp` /
  `qds_3mf.cpp` take it): `custom_gcodes_per_layer` with a `plate` per
  plate (`plate_info id` from 1), a `layer` per event (`top_z`) and the
  `mode`. Their G-code export leaves colour changes out, so a change is a
  filament change (`type` 2) to the filament's own slot (`extruder` from
  1), which the export adds to the project's filaments, in
  `MultiAsSingle` mode; a pause is `type` 1. A change to the filament
  already printing changes nothing there: left out with a warning (a
  pause stops for a new spool).
  - *Prime tower off.* When every plate's parts print with one filament
    (the second filament slot is only the manual change's), the project's
    `enable_prime_tower` is written `0` (and named in the process's
    `different_settings_to_system`), with a warning when the design had
    turned it on. With it on, the slicers build a tower for every plate
    of two filaments at the project's `wipe_tower_x` / `wipe_tower_y`
    (per plate; their defaults are a corner of their own printers' beds,
    and the export does not know the tower's depth, which they compute
    from the purge volumes): on a printer of another bed it falls
    outside the printable area, and Bambu Studio and QIDI Studio stop
    with -104 ("G-code outside of the printable area"). A manual change
    needs no tower: the printer purges the old filament in its own
    filament-change G-code, and the tower's other layers would only
    print waste. A project with a plate whose parts print with several
    filaments keeps the slicer's tower.
  - *Filament count.* The slicers count a project's filaments by its
    `filament_diameter` list (OrcaSlicer's `ToolOrdering`:
    `num_filaments = filament_diameter.size()`), and with one entry they
    take a filament change as a colour change, whose G-code their export
    leaves out (`GCode.cpp`, `emit_custom_gcode_per_print_z`: "inserting
    color gcode is removed"): a real OrcaSlicer run wrote no change. So a
    project of several filament slots always has `filament_diameter`
    with an entry per slot (1.75, their default, where no slot sets it).
    With two, a `MultiAsSingle` change becomes a tool change of that
    layer (`ToolOrdering`'s `custom_tool_changes`), which runs the
    printer's `change_filament_gcode` and writes `T<n>`.
  - *Filament change G-code.* For such manual changes (the prime tower
    off) on a printer without a `change_filament_gcode` of its own, the
    export writes `{if previous_extruder > -1}{if previous_extruder !=
    next_extruder}M600{endif}{endif}`, with a warning: M600 (Marlin's
    filament change, PrusaSlicer's default colour change) at each change,
    not at the print's first filament, for which the slicers run the same
    G-code with `previous_extruder` -1 (`GCode::set_extruder`). The
    slicers still write the tool change `T<n>`, which a printer of one
    extruder ignores or reports. A printer's own G-code stays. The M600
    is written only where the change G-code that counts is the file's
    (mitcad#2235, the rule of the relative extrusion reset below): the
    printer names no system preset of the export's own slicer (no preset
    name, or only a name another member of the family has), or its
    printer block (one kept from an imported project included) lists
    `change_filament_gcode` in `different_settings_to_system`. A printer
    that names a preset of the export's own slicer and does not list it
    keeps the key to that preset (for a printer of several extruders or
    a filament changer, its own tool change): it is not written or
    listed, and there is no warning.
  - *Relative extrusion.* Every Bambu-family export (with changes or
    without): with `use_relative_e_distances` on (the slicers' default
    when the printer does not say) and no line resetting E (`G92 E0`) in
    `before_layer_change_gcode` or `layer_change_gcode`, the export adds
    `G92 E0` as the last line of `before_layer_change_gcode` (where the
    family's own printer profiles keep it), writes
    `use_relative_e_distances` `1` when the printer did not say, and
    names both in the printer's `different_settings_to_system`.
    OrcaSlicer refuses a project with relative E and no reset at each
    layer (its `Print::validate`). Relative E stays, as the prime tower
    needs it; a printer with relative E off is left as it is. This is
    done only where the layer G-code that counts is the file's
    (mitcad#2211): the printer names no system preset of the export's
    own slicer (no preset name, or only a name another member of the
    family has, which this slicer may lack and then uses its built-in
    defaults), or its printer block (one kept from an imported project
    included) lists `before_layer_change_gcode` or `layer_change_gcode`
    in `different_settings_to_system`. A printer that names a preset of
    the export's own slicer and does not list either keeps both keys and
    `use_relative_e_distances` to that preset: none of them is written
    or listed by this step, so the slicer does not report modified
    G-code the design never set.

- **PrusaSlicer** is not changed by these: it writes a colour change
  (M600 from its printer profile) and no second filament.

- **Cura** keeps no such events in a project (they are post-processing
  scripts of the machine's settings): nothing is written, and a warning
  names each event's layer and height to add in Cura (Extensions, Post
  Processing: Filament Change or Pause at Height).

- **Without a dialect** nothing is written, with a warning.

```json
{"cmd": "set_filament_changes", "changes": [
  {"height": 10, "material": "pla_two", "appearance": "blue_pla"},
  {"height": 4, "kind": "pause", "message": "Insert the magnets"}]}
{"query": "filament_changes"}
→ {"plate": null, "inherited": false, "layer_height": 0.2, "first_layer_height": 0.2,
   "changes": [{"height": 4.0, "kind": "pause", "message": "Insert the magnets",
                "boundary": 4.0, "print_z": 4.2, "layer": 21, ...},
               {"height": 10.0, "kind": "change", "material": "pla_two",
                "appearance": "blue_pla", "material_name": "PLA Two", "color": "#0000FF",
                "boundary": 10.0, "print_z": 10.2, "layer": 51, ...}], ...}
```

Tests: `print_changes` (validation, layer rounding, the events placed,
the triangles cut into bands), `core/model-tests/print/src/filament_change_tests.rs`
(mock kernel: the two-colour box edited, undone, redone, saved and
reopened; each slicer's file read back; a rotated print bed; two bodies
sharing a plate and a conflict; a plate's own schedule; `model_render`'s
and USDZ's print colours).

### Filament changes at print heights > Filament changes at planes and faces

| Field | In | Meaning |
|---|---|---|
| `at` | `set_filament_changes` events, the file | The plane or face (a reference) instead of `height` |
| `body` | the same | The body an event at a plane is measured from (none: the plate's first) |
| `height` | `filament_changes` rows | The height used: given, or worked out (null when left out) |
| `source` | `filament_changes` rows, the export's `filament_changes` | `height`, `plane` or `face` |
| `place` | `filament_changes` rows | Where it is, in words (`10 mm`, `Plane3`, `a face of Body1`) |
| `at`, `body`, `places` | `filament_changes` rows; `at`, `body` in the export's events | The reference, the body measured from, a face's place |
| `left_out`, `warning` | `filament_changes` rows | Left out, and why in words |
| `found_as` | `filament_changes` rows | A face an edit renamed, by the name it is found as (Auto Fix writes it) |
| `event` | `filament_changes` rows | The event as the schedule keeps it (to edit and set again) |
| `start`, `choices` | the `filament_changes` result | The filament the plate starts with (its first body's `{material, appearance, name}`) and what a change can change to: each of the design's own materials in each appearance it offers, `{material, appearance, name, color}` (Send to Slicer's rows) |

```json
{"cmd": "set_filament_changes", "changes": [
  {"at": "F5", "material": "pla_two", "appearance": "blue_pla"},
  {"at": {"body": "F2.b0", "face": "F2:end(r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]})"},
   "kind": "pause", "message": "Insert the nuts"}]}
{"query": "filament_changes"}
→ {"changes": [{"height": 12.0, "source": "plane", "at": "F5", "body": "F2.b0",
                "place": "Plane1", "boundary": 12.0, "print_z": 12.2, "layer": 61, ...},
               {"height": 40.0, "source": "face", "place": "a face of Body1",
                "places": [{"kind": "face", "body": "F2.b0", "name": "F2:end(…)"}],
                "left_out": true, ...}], ...}
```

Tests: `core/model-tests/print/src/filament_change_tests.rs` (mock kernel:
a change at a construction plane follows its offset, one at a face follows
the body's growth, a plane not level in the print orientation is left out
with its warning, two bodies at different levels warn once, save and
reopen keep the references; the Bambu-family and PrusaSlicer events carry
the plane's height and move with it); `print_changes` (the references'
validation, the ring's segments).

### Filament changes at print heights > A trial event

The `filament_changes` query also takes `trial`, one event as
`set_filament_changes` takes it, which is not in the schedule (Filament
Change's plane or face picked, before its OK): the result's `trial` is
`{height, place, body, warning}`, where it would be on the plate (`plate`;
the design's schedule when left out), measured as the schedule's own events
are: `height` above the print bed (null when it would be left out, then
with its `warning` in words), `place` in words and, at a plane or face,
the `body` it is measured from. Nothing changes. Test:
`a_trial_event_gives_its_height_without_changing_the_schedule`.

```json
{"query": "filament_changes", "trial": {"at": "F5", "kind": "pause"}}
→ {"changes": [...], "trial": {"height": 15.0, "place": "Plane1", "body": "F2.b0"}, ...}
```
