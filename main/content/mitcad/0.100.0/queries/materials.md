{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "materials",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/materials.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/materials.json)

Materials

## Native reference text

Materials

| Query | Fields | Result |
|---|---|---|
| `materials` | | the built-in materials the design does not replace, in their order, then the design's: the fields above, `built_in`, `replaces_built_in` (a design's material with a built-in's id), `class` (its own or worked out, as in `library_items`), `class_fixed` (true when print settings make it an FDM plastic), `display_color` (its appearance's), `appearances` (every one it offers, its default first; the default alone without a list, none without an appearance), `bodies` (uids of bodies that name it), `components` (whose default it is) and `component_appearances` (`{"C2": "plastic_black"}`: the components that chose one of its appearances) |

### Import and export > USDZ

- The result adds `materials` (their names, in order: appearance ids,
  `color rrggbb`, `default look`), `skipped` (`body`, `name`, `reason`)
  and `warnings`.

#### Import and export > .f3d import with the timeline > Appearances and materials of an .f3d file

The report's `appearances`: `bodies`, `bodies_set` (the stored design's
solids, and those whose replayed body got the file's appearance),
`faces`, `faces_set`, `materials`, `materials_set`, `overrides`,
`overrides_set`, `not_in_design` (body records of bodies the stored
design does not hold: a snapshot blob's copies of bodies the history
holds, bodies taken by later operations), `hidden` and `hidden_set` (the
file's bodies whose light bulb is off, and those hidden; left out when
none), `appearances` (each made: `id`, `name`, `asset`, `schema`,
`preset`, `base_color`, `notes` on what MitCad's parameters do not hold
— translucency, emission, bump maps, an image's offset — and `texture`:
the image the colour comes from, as the file names it, with its `size` and
`offset` in mm and `rotation`; `maps`: the images of its other maps by
MitCad's map name, `roughness`, `normal`, `bump`, `cutout`; and
`missing_images`: those of all these images that the file does not hold,
left out when none; the others are the user's own, embedded in the
appearance unless a note says why not),
`physical_materials` (`asset`, `preset`, `name`, `category`,
`classification`, `density` kg/m³, `mitcad`, `bodies`) and `gaps` (what
did not come in, and why). The readable report gives a line
`appearances: bodies x/y, faces x/y, …`, and where images are missing a
line `appearance images not in the file: <appearance> (<image>, …), …`.
Left out when the file has none.

#### Import and export > .rvt import > The .rvt import's result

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
`openings_missing_lines`, `times` (where the import's time went: the
seconds of each step it went through, by the step's name: `read`,
`reference`, `linked_models`, `levels_and_grids`, `plans`,
`kept_geometry`, `prepared_items`, `feature_batches` and of it
`feature_evaluation` (summed over the threads, so it may be more than
the batches took), `checks`, `results`, `fallbacks`, `group_copies`,
`base_features`, `properties`, `links`; `mitcad_import_rvt::TIME_STEPS`
says what each holds; `rvt.corpus` prints them, and the application logs
them with its import process's other parts, `Import times of <file>: …`),
and `elements`: a line
per element (`id`, `link`, `global_id`, `kind`, `category`, `name`,
`level`, `outcome` (`features`, `mesh`, `reference body`, `box`,
`parts`, `not built`), `features`, `bodies`, `volume`, `checked_against`,
`reference_volume`, `volume_difference`, `box_difference`, `hidden`,
`notes`)), `warnings` and `seconds`.

### Import and export > .solidcraft import

- Colours: the file's `appearances` of bodies (by name), faces (a point
  on the face) and components become document appearances, one per
  colour and opacity, named by the file's name of the look (SolidCraft's
  `Custom` by its colour, `Custom(204,51,51)` or
  `Custom(210,226,240,0.35)`, as SolidCraft names a colour without a
  name; a name a library or document appearance has gets ` (2)`). A body
  gets its own look, else its component's (the bodies the component owns
  itself); a face its own at the file's point (the body's face nearest
  it, within 5 % of the body's size), by MitCad's topological name. A
  body the file gives no look keeps MitCad's (the file stores no default
  colour). Physical materials (`materials`, `user_materials`) are not
  mapped. Colours of bodies that did not come in and faces not found are
  named in the report's notes. Part of the import's undo step.

### Import and export > glTF import

The query `{"query": "gltf_file", "path": "robot.glb"}` answers the file
as the import reads it, without changing anything: `generator`, `nodes`
(each node the scene places, in the order of a walk from the roots:
`name`, `path` (names joined by `/`), `mesh`, `children` (count),
`triangles`, `texture_coordinates` (its mesh has some for its image) and
`uv_bounds` (their box as MitCad keeps them, `[[u, v] low, [u, v]
high]`, else null), `materials` (per primitive: `name`, `base_color`
sRGB, `alpha`, `metallic`, `roughness`, `texture`,
`metallic_roughness_texture`), `transform` (rows of 4 in the parent,
millimetres, a root's turned to Z up) and `world` (in the design)),
`meshes`, `triangles`, `materials`, `images` (read), `notes` (the words)
and `note_details` (each note with its detail for agents).

### Print profiles > Import from a slicer

| Command | Fields | Result |
|---|---|---|
| `import_print_profile` | `path`, `dialect`, `into` (`design` the default, `user`, `project`), `project`, `choose` (into the design: the root chooses the printer and process read; true by default) | into the design (one undo step `Import Print Settings plate.3mf`): `printers`, `processes` (`id`, `name`), `materials` (`id`, `name`: a name the design already holds is numbered, `PLA (2)`, `PLA (3)`, ...; `colour`: its appearance's `#RRGGBB`, or `#RRGGBBAA` for one kept with its alpha; `source`: the file it came from), `chosen`, `nozzle_assignments` (a project whose plates assign nozzles by hand: [Nozzle assignments of print plates](#nozzle-assignments-of-print-plates)); into a library: `items` (`kind`, `id`, `name`, `version`, `path`); both `dialect` and `report`: `mapped`, `mapped_keys`, `kept`, `kept_keys`, `left_out`, `problems`, `log` |
| `import_slicer_presets` | `dialect` (`bambu_studio`, `orcaslicer`, `qidi_studio`), `folder` (the slicer's data folder, `slicer_presets`' `folder`), `presets` (`[{path, same_name, review}]`, `same_name` `copy`, `override` or `update_print_settings` with its `review`; may be empty with `merge_separate`), `into` (`design` the default, `user`, `project`), `project`, `printers` (`[{"printer", "nozzle"}]`, a nozzle null or left out for any: only the presets and variants of those printers and nozzles come in, a preset for any printer always; all when left out), `merge_separate` (merge the target's [materials kept apart](#a-filaments-variants) first, in the same undo step) | as `import_print_profile`'s (into the design `printers`, `processes`, `materials`, each `id` and `name`; into a library `items`), the overridden items among them, with `overridden` (`kind`, `id`, `name`; in a library `version`, `path`), `copied` (`kind`, `name`, `from`: the preset's name), `updated` (with `update_print_settings`), `merged` (`[{"id", "name", "from"}]`, `from` the ids merged; with `merge_separate`), `dialect`, `into`, `report` |

## A filament's colour is its appearance

- **A material's appearances.** A [material](app-and-agents.md#materials) keeps its
  default `appearance` and `appearances`: the others it offers, in their
  order (PLA Basic: Bright Green, then Black, White, Translucent Blue).
  The `materials` query gives each material's `appearances`: every one it
  offers, its default first (the default alone without a list, none
  without an appearance). `create_material` and `edit_material` take
  `appearances`, every appearance it offers in order, in the place of its
  list: the default stays when it is among them, else the first is the
  default (none for an empty list); each must exist. `appearance` alone
  makes one of the list the default (the old default staying in the
  list), or replaces the default with another one; with
  `appearances` too, it is the default and the list keeps the others.
  `library_items` gives a material row's `appearances` too.

- **A component's appearance.** `set_component_material` takes
  `appearance_id` too: the appearance of the component's default material
  that its bodies without one of their own print with (left out: the
  material's default; refused without a material). The design file keeps
  it in the component's `component_materials` entry (`appearance`). A
  file whose entry names an appearance neither the design nor the library
  has (edited by hand) opens all the same: that appearance is dropped, the
  component keeps its material and shows the material's appearance, and
  `load_warnings` says so (`component_materials[0]: there is no
  appearance no_such_look; the component shows its material's`). The
  `materials` query gives a material's `component_appearances`
  (`{"C2": "plastic_black"}`, only the components that chose one).

## Print jobs: geometry only or a print project

The **`print_job`** query answers what a job sends, before Send:

| query | fields | answer |
|---|---|---|
| `print_job` | `bodies` (uid or name, in the list's order), `dialect` (the slicer), optional `materials` (the job's choices so far per body: a material id or `null`; bodies not listed take the design's material, their own or their component's, else `null`; unless every body is listed, a mixed list is made sendable: the bodies without a material take the first body's, so that the list shows what is sent), optional `choose` (`{"body", "material"}`: a choice in the list; without `body` it is Set to all), optional `occurrences` (per body the occurrences picked, as the export takes them; else those shown), optional `plates` (`true`: the design's print plates are sent, not `bodies`, below) | `delivery`, `status`, `bodies`, `common`, `printer`, `process`, `notes`, `left_out`, `settings_notice`, `capabilities`, and `refused` for a refused choice (below) |

The answer: `delivery` (`geometry` or `project`), `status` (`receiver`:
geometry only, the receiver's own settings; `complete`: a printer, a
process and every material chosen; `partial`: some parts come from the
receiver's defaults, or the destination leaves chosen settings out),
`bodies` (`body`, `name`, `material`, `material_name`), `common`
(`{"material", "mixed"}`: the job-level value, the material every body
has or `mixed`), `printer` and `process` (`{"chosen", "name"}`), `notes`
(in words, what comes from the receiver's defaults: no printer, a printer
with only MitCad's own settings, no process), `left_out` (in words, the
chosen settings the destination does not take), `settings_notice` and
`capabilities` (`project`, `printer`, `materials`, `sends`, `note`).

The delivery is by the export's rule on the settings the export reads
(`Document::job_settings`): each body at the occurrences it is sent at,
and the design's filament changes and pauses, which make a project too.
With `plates` it is that of an export of the plates: every body the
plates print, with its plate's own values and filament changes; its
material is the design's unless `materials` gives it one (`null` for
every body the plates print after None and Set to all), and `bodies`,
`common` and `choose` stay about the bodies listed. One case differs: a
filament change above the top of the print is left out only when the
export has made the meshes, so that a file with nothing else chosen is
then geometry only.

**UltiMaker Cura** gets no project stacks: `capabilities` are `sends`
`["geometry", "extruder_slots", "process_values"]` with `printer` and
`materials` false and a `note` that Cura uses the printer and materials
chosen in Cura. Each body's slot is its object's `cura:extruder_nr`
(0-based) and its process values its per-model settings. A chosen
printer, materials, or process values Cura has no per-model setting for
are listed in `left_out` and in the export's `warnings`.

## Piping

- `build_piping_choices` with the fields of `build_piping`, or with
  `occurrence` and those of `build_piping_edit`: what can be chosen and
  what the choices come to; nothing changes and no library's design is
  read for it but the one placed on an ordinary body. `materials`;
  `joints` and `shapes` (`{"name", "possible"}`); `other_ends` (both, or
  empty when there is nothing to choose); `sizes`; `components`,
  `suppliers`, `standards` (a choice when there are several); `options`
  (`{"name", "values", "value"}`, in the order of the component's table,
  without those whose value follows from the others, such as the insertion
  depth of a reducer's small end); `connected_ends`; `choice` (the choices
  now, its `options` those given that hold) and `moved` (those that were not
  possible, `options` among them); a `component` in `by_hand` that does not
  fit the picked end stays in `choice` and is the first of `components`,
  before those that fit, with `picked` null and the reason in `problem` (one
  that is not in `by_hand` gives way to one that fits, as the panel goes on
  from end to end; one that other choices exclude is in `moved` and no
  longer in `by_hand`); `rotate` (`value`, its
  `step` and `fine` step, and `base`, where 0 is from the target's x axis
  about its z, radians); `depth` (`kind`: `gap`,
  `insertion_depth`, `root_gap`, `gasket`; `default`, `value`); `length`
  (`min`, `max`, `value`, `run`: it has a `to`, `from`: where along the
  target's z it counts from, and laid to an end that may be aside `aside`, mm
  off the axis, and `angles`, in its two joints); `allowed_angle` (`value` and
  `default`, for a pipe on a target); `modeled_threads` (on or off; null for a
  component without threads to model); `picked` (the component: `library`, `url`,
  `rev`, `component`, `name`, `access`, `config`, `shape`, `material`,
  `connected_end`, `options`: the values of all its options, `offered`: the
  version of its library that MitCad Cloud
  offers while the library is not on this computer, which
  `community_library_fetch` gets before it can be placed); `target` (`kind`: `end`, `round`, `flat`; an end as
  `build_piping_ends` gives it); `at` (the target's frame in the design);
  `insert` (the component as `mount_preview` and `insert_component` take
  it: `library`, `parameters`, `mount`; null when its library is not here);
  `problem` (why it cannot be placed, in words) and `notes`
  (`{"level", "message"}`: walls that differ as `warning`, a taper `R`
  thread in a parallel `G` one, which needs sealant, as `info`; only
  the warnings come in the `warnings` of the placing).

## Material properties

| Query | Fields | Result |
|---|---|---|
| `material_units` | `units` (`metric` or `imperial`: the design's when left out), `temperature` (`C` or `F`, the preferred unit when left out) | `units`, `temperature`, `quantities` (`density`, `stress`, `temperature`, `expansion`, `conductivity`, `strain` (the elongation, %), `specific_heat`, `ratio`: each `{symbol, scale, offset}`, a value in the model's unit shown as `value * scale + offset`: psi's scale is 145.0377), `properties` (`{key, name, group, group_title, quantity, unit}` in their order), `curves` (the stress–strain curve and the S-N curve, whose `strain_name` is Cycles, each `{key, name, group, group_title, strain_name, stress_name, strain_quantity, stress_quantity, unit, max_points}`, `unit` its stresses'), `printing` (the print settings' `temperature` and `bed_temperature`: `{key, name, quantity, unit}`) |
| `material_dataset` | `search` (words each found material's name, material, grade, id or other names hold, any case; all when left out), `region` (`european` or `american`: only the grades of that region's standards; every material, those of no region too, when left out; another word is refused) | `name`, `license` (the third-party dataset's), `caution` (to check the values against the supplier's data), `sources` (`{name, license}` of each part: `material-properties dataset`, `Apache-2.0`; `MitCad wood and panel materials`, `MIT`; `MitCad European material grades`, `MIT`), `count` (all its materials), `materials`: `{id, name, class, density, properties, filament, reference, appearance}` in the model's units (`appearance`: the look a material made from it gets), with `region` (`european`, or `american` for the third-party dataset's metals; none for the printing materials, woods and panels) and, for a European grade, `other_names` (its number, older names and American counterpart, by which it is found), `values` (by property, `density` too: `{kind, source, of, from, to, gauge}`, `kind` `minimum`, `typical` or `characteristic`, `source` in words with its address, `of` `thickness` or `diameter` and `from`, `to` the sizes in mm the value holds for, `gauge` an elongation's gauge length; what does not apply is left out) and `missing` (the properties no public source gives) |
| `export_materials` | `format` (`json` or `csv`), `ids` (the design's and built-in materials; the design's own when left out and no `materials` are given), `materials` (materials given whole, as `materials` or `library_items` list them: a library's items), `units` (the design's when left out), `temperature` (the preferred unit when left out) | `text` (the file), `count`, `format`, `units`, `temperature` |

## What a material cuts like

`materials`, `body_material`, `library_items` and `material_dataset` give
`machining`; the first two also `cuts_like`, the group's name ("Aluminum
6061"). Library copies and updates, the [files of
materials](../../../../docs/material-files.md) and the comparison of versions
(by the group's name) have it. The design file writes it with the material
only when it says something.

## Simulation: a component placed repeatedly

- **Per body, every placement.** These name a body by uid and apply to it
  in every placement the study has it in: a material override
  (`materials`), a nonlinear study's plastic body (`nonlinear.plastic`; a
  law taken from the material is that of the body's first placement in
  the study), an idealisation (`idealisations`, beam or shell), and a
  heat generation's `bodies` (heated in each placement).

## Simulation studies

- **Study:** `name`, `kind` (`static`: linear static analysis; `modal`
  and `buckling`: [Modal and buckling
  studies](#modal-and-buckling-studies); `thermal` and
  `thermal_stress`: [Thermal simulation
  studies](#thermal-simulation-studies); the other analyses come with
  their phases), `bodies` (each `body`, and
  `occurrence`, a path from the root, for a body placed by a component),
  `materials` (a material id for a body instead of its own; without one
  the body's own, through its occurrence path), `supports`, `loads`,
  `load_cases` (none: one case of every load with factor 1), `mesh`,
  `solver`, `contact_tolerance` (mm, default 0.1: faces of different bodies
  this close count as touching).

| Command | Fields | Result |
|---|---|---|
| `add_simulation_study` | `name` (when left out, the next free name of its `kind`: `Static1`, `Modal1`, `Buckling1`, `Thermal1`, `ThermalStress1`, `Nonlinear1`, `Topology1`, `Aircraft1` for `aerodynamics`, `DropTest1` for `drop`; `Thermal2` when `Thermal1` exists), `kind`, `bodies` (uids or names, or `{body, occurrence}`: the body in a placement, [a component placed more than once](#simulation-a-component-placed-repeatedly)), `materials` (`{body, material}`, the body by uid or name), `supports`, `loads`, `load_cases`, `mesh`, `solver`, `contact_tolerance` (each in the file form above) | `name`; undo step `Add Bracket` |
| `edit_simulation_study` | `name`, `new_name`, and any of the parts of `add_simulation_study`: each one given replaces the study's | `name`, and `settings_off` when [bodies taken off](#simulation-bodies-taken-off-a-study) had settings; undo step `Edit Bracket` (none when nothing changes) |
| `delete_simulation_study` | `name` | undo step `Delete Bracket` |
| `copy_simulation_study` | `name`, `new_name` (`<name> Copy`, numbered when taken, when left out) | `name`; the study's type, bodies, settings, materials, supports, loads, contacts and probes, without its mesh and results; undo step `Add Bracket Copy` |
| `solve_simulation_study` | `name`, `cache` (a results folder: current results are taken from it, new ones written to it), `vtk` (a `.vtu` file of one load case: the mesh with the displacement, von Mises, stress and strain averaged at the nodes, the shear strains the tensor's components, half of the engineering ones, the body per cell), `load_case` (the VTK file's; the first when left out) | `study`, `from_cache`, `file` (the results file written), `vtk`, and the results in brief as `simulation_results` gives them; refused in words while the check finds problems |
| `clear_simulation_cache` | `cache` (the folder) | `removed`: the results files removed |

## Simulation: each study's material of a body

The `simulation_studies` query gives each study's `body_materials`, one
per body in the order of `bodies`: `body` (and
`occurrence`), `name` (as `body_names`), `material` and `material_name`
(what the study uses), `override` (true when the study's `materials`
names one for the body: the study's own, used by this study only), `own`
and `own_name` (the body's own material through its occurrence path, which
an override never changes) and `own_set` (false when nothing sets one and
the body takes the built-in default). Study Material and the Browser's
rows under a study read it. `edit_simulation_study`'s `materials` without
a body removes its override. Test: `cli.simulation_study_materials`.

## Simulation: print strength

The `simulation_print` query gives each value as `{value, from, body}`,
`from` `study`, `body`, `orientation`, `default` or `missing`, `body` the
value without the study's own; also `shear_strength_z`, the `materials`,
what is `missing` in words and the print's `estimate` with these values
(`mass` g, `filament_length` m, `filament_volume` and `volume` mm³, as
`print_estimate`'s, and `print_time` s). The print time is the extrusion's:
one wall loop at `external_perimeter_speed`, the others at
`perimeter_speed`, the infill at `infill_speed` (at 100 % at
`solid_infill_speed`), each held down by `filament_max_volumetric_speed`;
travel, acceleration, cooling, supports and heating are not in it, so a
print takes longer. It is null while a speed it needs is not given:

```json
{"query": "simulation_print", "study": "PrintStrength1"}
→ {"study": "PrintStrength1",
   "values": {"layer_height": {"value": 0.2, "from": "body", "body": 0.2}, …,
              "build_direction": {"value": [0, 0, 1], "from": "default", "body": [0, 0, 1]}},
   "shear_strength_z": {"value": 17.64, "from": "material", "body": 17.64},
   "materials": [{"id": "3dprinting/petg/default", "name": "PETG"}],
   "missing": [], "estimate": {"mass": 12.4, "filament_length": 4.1, "print_time": 2650, …}}
```

## Simulation: bodies taken off a study

`edit_simulation_study` with `bodies` takes the settings of each body the study
has no more off it in the same undo step, unless the command gives that part of
the study itself. Its answer names them in `settings_off`, which is left out
when none went:

| `setting` | What goes |
|---|---|
| `material` | the body's row in `materials` |
| `mesh_size` | the body in the `bodies` of `mesh.local`, and the whole size when it names nothing else |
| `plastic` | the body's row in `nonlinear.plastic` |
| `drop_law` | the body's row in `drop.bodies` |
| `beam`, `shell` | the body's row in `idealisations` |
| `thermal_condition` | the body in the condition's `bodies`, and the condition when it names nothing else; `name` is the condition's |
| `kept_body` | the body in `topology.keep_bodies` |
| `contact` | the contact whose `itself` it is; `name` is the contact's |
| `bolt` | the bolt whose body it is; `name` is the bolt's |
| `aircraft_part` | the body in a surface, a control surface (`name`) or the fuselage (no `name`); a control surface without its ends and its hinge goes with its last body |
| `heat` | the body's row in `cooling.heat`, its power or its held temperature |
| `emissivity` | the body's row in `cooling.emissivities` |
