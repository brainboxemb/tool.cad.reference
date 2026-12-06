{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "materials",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/materials.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/materials.json)

Materials

## Native reference text

Materials

| Query | Fields | Result |
|---|---|---|
| `materials` | | the built-in materials the design does not replace, in their order, then the design's: the fields above, `built_in`, `replaces_built_in` (a design's material with a built-in's id), `class` (its own or worked out, as in `library_items`), `class_fixed` (true when print settings make it an FDM plastic, mitcad#1102), `display_color` (its appearance's), `bodies` (uids of bodies that name it) and `components` (whose default it is) |

### Import and export > USDZ

- The result adds `materials` (their names, in order: appearance ids,
  `color rrggbb`, `default look`), `skipped` (`body`, `name`, `reason`)
  and `warnings`.

#### Import and export > .f3d import with the timeline > Appearances and materials of the file

The report's `appearances`: `bodies`, `bodies_set` (the stored design's
solids, and those whose replayed body got the file's appearance),
`faces`, `faces_set`, `materials`, `materials_set`, `overrides`,
`overrides_set`, `not_in_design` (body records of bodies the stored
design does not hold: a snapshot blob's copies of bodies the history
holds, bodies taken by later operations), `hidden` and `hidden_set` (the
file's bodies whose light bulb is off, and those hidden, mitcad#1175;
left out when none),
`appearances` (each made: `id`, `name`, `asset`, `schema`, `preset`,
`base_color`, `notes` on what MitCad's parameters do not hold —
translucency, emission, bump maps — and `texture`: the image the colour
comes from with its `size` and `offset` in mm and `rotation`, which the
file does not hold, and `maps`: the images of its other maps by
MitCad's map name, `roughness`, `normal`, `bump`, `cutout`, mitcad#313,
which it does not hold either, so no texture set is made from them), `physical_materials` (`asset`, `preset`, `name`,
`category`, `classification`, `density` kg/m³, `mitcad`, `bodies`) and
`gaps` (what did not come in, and why). The readable report gives a line
`appearances: bodies x/y, faces x/y, …`. Left out when the file has none.

### Import and export > .rvt import

The command's result: `file`, `design` (the family's name, else the
file's), `bodies` and `report`: `format` (`rvt` or `rfa`), `kind`
(`project`, `family`), `release` and `build` (from `BasicFileInfo`),
`family` and `family_categories` (a family's `PartAtom`),
`external_files` (linked models and other files by name: `name`, `kind`,
`element`), `preview` (`bytes`, `size`), `schema` (`classes`,
`id_width`, `unknown_encodings`), `elements` (`declared`,
`with_records`, `walked`, `read_in_part`, `not_read`), `levels` (`id`,
`name`, `elevation` mm), `materials` (count), `import` (projects:
`levels` with `id`, `name`, `elevation`, `component`, `feature`, `link`,
`features`, `bodies`, `meshes`, `boxes`; `features` and `built` (elements
built as features, by kind), `fallbacks` (elements of those kinds that
came in as meshes or boxes), `reference`, `reference_agree` (the
reference's solids agreed with, by IFC class) and `reference_unmatched`
(its walls, slabs, roofs, columns, beams and members no feature agrees
with, and why), `bodies`, `meshes`, `oriented_boxes`, `boxes`,
`level_planes`, `grid_axes`, `grid_arcs`, `appearances`, `links` (`id`,
`file`, `found`, `component`, `elements`, `note`), `categories`,
`left_out`, `by_elevation`, `not_built`, `memory_low`, `warnings`, and
`geometry_meshes` and `geometry_triangles` (meshes of the geometry the
file keeps), `reference_bodies`, `hidden_boxes`, `curtain_walls`,
`railings`, `group_copies`, `openings_cut`, `openings_missing`,
`openings_missing_lines`, and `elements`: a line
per element (`id`, `link`, `global_id`, `kind`, `category`, `name`,
`level`, `outcome` (`features`, `mesh`, `reference body`, `box`,
`parts`, `not built`), `features`, `bodies`, `volume`, `checked_against`,
`reference_volume`, `volume_difference`, `box_difference`, `hidden`,
`notes`)), `warnings` and
`seconds`.

### Import and export > glTF import

The query `{"query": "gltf_file", "path": "robot.glb"}` answers the file
as the import reads it, without changing anything: `generator`, `nodes`
(each node the scene places, in the order of a walk from the roots:
`name`, `path` (names joined by `/`), `mesh`, `children` (count),
`triangles`, `texture_coordinates` (its mesh has some for its image,
mitcad#1862) and `uv_bounds` (their box as MitCad keeps them, `[[u, v]
low, [u, v] high]`, else null), `materials` (per primitive: `name`, `base_color` sRGB,
`alpha`, `metallic`, `roughness`, `texture`,
`metallic_roughness_texture`), `transform` (rows of 4 in
the parent, millimetres, a root's turned to Z up) and `world` (in the
design)), `meshes`, `triangles`, `materials`, `images` (read),
`notes` (the words) and `note_details` (each note with its detail for
agents).

## A filament's colour is its appearance

- **A material's appearances.** A [material](commands-2.md#materials) keeps its
  default `appearance` and `appearances`: the others it offers, in their
  order (PLA Basic: Bright Green, then Black, White, Translucent Blue).
  The `materials` query gives each material's `appearances`: every one it
  offers, its default first (the default alone without a list, none
  without an appearance). `create_material` and `edit_material` take
  `appearances`, every appearance it offers in order, in the place of its
  list: the default stays when it is among them, else the first is the
  default (none for an empty list); each must exist. `appearance` alone
  makes one of the list the default (the old default staying in the
  list), or replaces the default with another one as before; with
  `appearances` too, it is the default and the list keeps the others.
  `library_items` gives a material row's `appearances` too.

- **A component's appearance.** `set_component_material` takes
  `appearance_id` too: the appearance of the component's default material
  that its bodies without one of their own print with (left out: the
  material's default; refused without a material). The design file keeps
  it in the component's `component_materials` entry (`appearance`). A
  file whose entry names an appearance neither the design nor the library
  has (edited by hand) still opens: that appearance is dropped, the
  component keeps its material and shows the material's appearance, and
  `load_warnings` says so (`component_materials[0]: there is no
  appearance no_such_look; the component shows its material's`;
  mitcad#1150). The
  `materials` query gives a material's `component_appearances`
  (`{"C2": "plastic_black"}`, only the components that chose one).

## Material properties

| Query | Fields | Result |
|---|---|---|
| `material_units` | `units` (`metric` or `imperial`: the design's when left out), `temperature` (`C` or `F`, the preferred unit when left out) | `units`, `temperature`, `quantities` (`density`, `stress`, `temperature`, `expansion`, `ratio`: each `{symbol, scale, offset}`, a value in the model's unit shown as `value * scale + offset`: psi's scale is 145.0377), `properties` (`{key, name, group, group_title, quantity, unit}` in their order), `curves` (mitcad#3353: the stress–strain curve, `{key, name, group, group_title, strain_name, stress_name, strain_quantity, stress_quantity, unit, max_points}`, `unit` its stresses'), `printing` (the print settings' `temperature` and `bed_temperature`: `{key, name, quantity, unit}`) |
| `material_dataset` | `search` (words each found material's name, material, grade or id holds, any case; all when left out) | `name`, `license` (the third-party dataset's), `caution` (that the values are typical), `sources` (`{name, license}` of each part: `material-properties dataset`, `Apache-2.0`; `MitCad wood and panel materials`, `MIT`; mitcad#1552), `count` (all its materials), `materials`: `{id, name, class, density, properties, filament, reference}` in the model's units |
| `export_materials` | `format` (`json` or `csv`), `ids` (the design's and built-in materials; the design's own when left out and no `materials` are given), `materials` (materials given whole, as `materials` or `library_items` list them: a library's items), `units` (the design's when left out), `temperature` (the preferred unit when left out) | `text` (the file), `count`, `format`, `units`, `temperature` |

## Print jobs: geometry only or a print project

The **`print_job`** query answers what a job sends, before Send:

| query | fields | answer |
|---|---|---|
| `print_job` | `bodies` (uid or name, in the list's order), `dialect` (the slicer), optional `materials` (the job's choices so far per body: a material id or `null`; bodies not listed take the design's material, their own or their component's, else `null`; unless every body is listed, a mixed list is made sendable: the bodies without a material take the first body's, so that the list shows what is sent), optional `choose` (`{"body", "material"}`: a choice in the list; without `body` it is Set to all) | `delivery`, `status`, `bodies`, `common`, `printer`, `process`, `notes`, `left_out`, `capabilities`, and `refused` for a refused choice (below) |

The answer: `delivery` (`geometry` or `project`), `status` (`receiver`:
geometry only, the receiver's own settings; `complete`: a printer, a
process and every material chosen; `partial`: some parts come from the
receiver's defaults, or the destination leaves chosen settings out),
`bodies` (`body`, `name`, `material`, `material_name`), `common`
(`{"material", "mixed"}`: the job-level value, the material every body
has or `mixed`), `printer` and `process` (`{"chosen", "name"}`), `notes`
(in words, what comes from the receiver's defaults: no printer, a printer
with only MitCad's own settings, no process), `left_out` (in words, the
chosen settings the destination does not take) and `capabilities`
(`project`, `printer`, `materials`, `sends`, `note`).

**UltiMaker Cura** gets no project stacks: `capabilities` are `sends`
`["geometry", "extruder_slots", "process_values"]` with `printer` and
`materials` false and a `note` that Cura uses the printer and materials
chosen in Cura. Each body's slot is its object's `cura:extruder_nr`
(0-based) and its process values its per-model settings. A chosen
printer, materials, or process values Cura has no per-model setting for
are listed in `left_out` and in the export's `warnings`.

## Print profiles

| Command | Fields | Result |
|---|---|---|
| `import_print_profile` | `path`, `dialect`, `into` (`design` the default, `user`, `project`), `project`, `choose` (into the design: the root chooses the printer and process read; true by default) | into the design (one undo step `Import Print Settings plate.3mf`): `printers`, `processes` (`id`, `name`), `materials` (`id`, `name`: a name the design already holds is numbered, `PLA (2)`, `PLA (3)`, ...; `colour`: its appearance's `#RRGGBB`; `source`: the file it came from, mitcad#1728), `chosen`; into a library: `items` (`kind`, `id`, `name`, `version`, `path`); both `dialect` and `report`: `mapped`, `mapped_keys`, `kept`, `kept_keys`, `left_out`, `problems`, `log` |

| Command | Fields | Result |
|---|---|---|
| `import_slicer_presets` | `dialect` (`bambu_studio`, `orcaslicer`, `qidi_studio`), `folder` (the slicer's data folder, `slicer_presets`' `folder`), `presets` (`[{path, same_name}]`, `same_name` `copy` or `override`), `into` (`design` the default, `user`, `project`), `project` | as `import_print_profile`'s (into the design `printers`, `processes`, `materials`, each `id` and `name`; into a library `items`), the overridden items among them, with `overridden` (`kind`, `id`, `name`; in a library `version`, `path`), `copied` (`kind`, `name`, `from`: the preset's name), `dialect`, `into`, `report` |
