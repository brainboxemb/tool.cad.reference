{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "report",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/report.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/report.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `report` | | `timeline` and `bodies` with properties; with components also `components` and `instances` (with properties) |

# MitCad document API

The application and `mitcad-cli` drive a document only through JSON:
`Document::command`, `query`, `preview`, `run_script` and `report`
(`core/model-api/src/lib.rs`, exposed to C++ by `core/ffi/src/lib.rs`).
Geometry comes back as `Shape` handles (`body_shape`, `profile_shape`,
`preview_body_shape`, `preview_tool_shape`), so a new command needs no
change to the C++ bridge. A rejected command or query raises an error
(`rust::Error` in C++) with a message for the user and leaves the document
unchanged. The model's design (recompute, caches, file format, threads) is
in [docs/architecture.md](../../../docs/architecture.md).

## Queries

- `report` as text is `Document::report(false)` (what `mitcad-cli`
  prints).

### Import and export > .f3d import with the timeline

The result: `file`, `design`, `items` (timeline items), `counts` (items
per outcome: `parametric`, `partial`, `fallback`, `skipped`) and
`report`: per design `parameters` (imported, as values, renamed,
skipped, mismatched), `items` (`index`, `name`, `type`, `outcome`,
`features`, `verified`, `note` (the agents' text, with the sketch's ids)
and `note_message` (the same in plain words, which the import report
shows; mitcad#1741), `component` when not the root,
`geometric_deviation`: the largest distance in mm beyond 0.001 mm at
which a lookup of its decoded inputs took the replay's geometry for the
file's, when one did; `exact_retry` when it was tried again on the
file's stored state before it: `state`, `bodies` (`keep` or `replace`),
the replayed bodies `kept` and `replaced` and whether it `matched`
there, mitcad#283), `retry_question` (`item`, `answer`: where the
import asked about those bodies, and the answer), `geometric_tolerance`
(the option used),
`history` (`states`, `built`, `matched`, `reached_end`), `bodies` (each
of the file's stored solids with `file_volume`, the replayed body it
matched, `volume_difference`, `max_deviation`, `relative_difference`;
the last is missing when the boolean differences did not finish in
time, were left out because every sample lay within 0.01 mm, or gave
more than the deviations allow; `file_faces` and `mitcad_faces`, the
faces of both, mitcad#1175),
`extra_bodies`, `warnings` (among them one that names the final bodies
that are not those stored in the file: a stored body the replay has none
for, a volume more than 1e-6 relative or a number of faces other than
the file's, a replayed body the file does not store, mitcad#1175),
`components` (`components` made,
`occurrences` placed, `external` occurrences of other documents placed
as occurrences of empty components, `linked` those of them filled from their
documents' files, `placed_inside` the captured positions inside them
that placed copied occurrences, `items` per component), `joints`
(`joints` that came in as joints, their `fixed_sides` and
`inserted_sides` (on components of other documents), joints
`kept_as_built`, `as_built` joints, joint `origins`, `grounded`
occurrences, captured `positions`, `skipped` items, `ungrounded`: unground
items, mitcad#2706), `references` (the
documents the design refers to, below), `appearances` (below), `stopped`
when the import was stopped, `low_memory` when it ran low on memory, and
`upright` for a design modelled with another up direction (below).

### Import and export > FreeCAD import (.FCStd)

The result: `file`, `design` (the document's label), `items` (objects),
`bodies`, `counts` (objects per outcome: `body`, `component`,
`occurrence`, `parametric`, `partial`, `fallback`, `included`,
`skipped`) and `report`:

- `program_version`, `schema_version`, `units`, `objects_by_type`;

- `items`: per object `index`, `name`, `label`, `type`, `outcome`,
  `note`, `bodies`, `component`, `stale` when its stored shape may be out
  of date;

- `bodies`: each with its `object`, `file` when from another document,
  `uid`, `name`, `component`, `kind`, `volume`, `area`, `center` in its
  component, `color`, `visible`;

- `placed`: where each body, part, link and array element of the
  document shows its geometry: `path`, `bodies`, world `volume`, `area`
  and `center`;

- `components`, `occurrences`, `files` and `missing_files` (linked
  documents), `stale`, `warnings`;

- `sketches`: per sketch `object`, `label`, `outcome`, `feature`,
  `component`, `plane`, FreeCAD's `geometry` and `constraints` counts,
  MitCad's `entities`, `mitcad_constraints`, `dimensions`, `error` of the
  solved points, `dropped`, `notes`, `dimension_sources`, `expressions`,
  `shape` against the stored shape, and the profile curves' `edges`,
  `length` and world `center`;

- `features`: the history in timeline order, per object `object`,
  `label`, `type`, `body` (its PartDesign Body), `outcome`, `features`
  (the MitCad features made), `mitcad` (their type), `check` against the
  stored shape (`volume`, `area`, `center`, `solids` and FreeCAD's,
  `distance`, `pass`), `notes` (which reading was kept, or why it fell
  back) and a fallback's `fallback_group` (mitcad#539): `missing` (a
  translation MitCad does not have yet: the reason says "not
  translated"), `no_counterpart` (a scripted object, a plain shape, or
  one FreeCAD failed itself), `other` (translated, but it did not build or
  give FreeCAD's shape); the readable report counts them (`fallbacks by
  group: …`);

- `parameters`: per parameter `name`, `source`, `object` and its `cell`,
  `property` or `constraint`, `describe`, FreeCAD's expression
  `freecad`, MitCad's `expression`, `value`, `freecad_value`, `outcome`
  (`parameter`, `value`, `mismatched`, `skipped`) and `note`;

- `expressions`: every expression FreeCAD binds to a property: `object`,
  `path`, `expression`, `mitcad`, `outcome` (`parameter`, `expression`,
  `value`, `mismatched`, `unused`) and `note`;

- with `reference`, `reference`: `checked`, `differences`, `pass`
  (volumes of solids and areas within 1e-9 relative, world centres of
  mass within 1e-6 mm, places with bodies of the history
  (`placed[].replayed`) within the replay's 1e-6; sketches' edge counts,
  lengths and centres within 1e-6 relative; parameters' values against
  FreeCAD's values of the cells, properties and constraints within 1e-9
  relative). A place of stored shapes also has `placed[].fixed`: their
  `volume`, `area` and `center` with the kernel's plain fixed-point
  integration, as FreeCAD measures; where FreeCAD's measures are those,
  a difference is listed as not compared (MitCad integrates faces bounded
  by B-splines of many spans more exactly, mitcad#139).

### Import and export > .ipt import

The command's result: `file`, `design` (the part number), `bodies` (the
number imported) and `report`: `format` (`ipt`), `part_number`,
`material`, `mitcad_material` (the material set, or null), `release` (the
release that saved the file, as it says), `units` (the document's new
length unit, or null) and `unit_code`; `records` (each B-rep record:
`source`, `asm_version`, `bodies`, `history_states` (the states of the
ASM history the record carries), `truncated`); `imported`
(each body: `source` `<segment>#<record>/<body>`, `solid`, `valid`
(OCCT's checker), `volume`, `raw_volume` (before the solids were
oriented), `area`, `faces`, `issues`, `messages` (the builder's, with what
the checker finds wrong), `feature` (its uid), `feature_name` (its name,
the one the import report dialog shows, mitcad#1741),
`bodies` with `uid`, `name`, `kind`); `skipped` (bodies not built:
`source`, `error`); `geometry` (the import of the stored bodies only:
`bodies`, or why there are none: `none` in the file, or listed bodies
`not found`, mitcad#1913);
`warnings`; `seconds` {`read`, `build`}; and with
`reference`, `reference`: `file`, `step_solids`, `solids` (pairs:
`step_body`, `step_volume`, `step_area`, `body`, `name`, `volume`,
`area`, `volume_difference`, `area_difference`), `unmatched_step`,
`unmatched_bodies`, `max_difference`, `max_relative`, `valid`, with
`deviation` `max_deviation`, and `pass` (every STEP solid and every
imported solid matched, all within `max_relative`, every imported solid
valid).

### Import and export > .iam import

The command's result: `file`, `occurrences` (placed) and `report`:
`format` (`iam`), `release`, `units`, `unit_code`; `occurrences` (counts:
`placed`, `suppressed`, `hidden`, `of_missing_files`, `not_placed`,
`without_file`, `without_placement`, `copied`, `not_rigid`: a placement
that is not finite or flattens space, placed at the origin); `parts` (part files:
`files`, `imported`, `missing`, `failed`, `identity_confirmed`,
`identity_differs`, `replayed`, `as_bodies`, `copied_after_replay`
(members of `as_bodies` whose only placements are copies of replayed bodies);
`without_geometry`: parts whose files
hold no bodies, `without_geometry_reported`: of them those an assembly's
translation report says something of, `bodies_not_found`: parts whose
result lists bodies not found, mitcad#1913); `history` (the option);
`light_bulbs` (totals over the replayed part definitions, each counted
once regardless of the number of occurrences; `sketches_shown` /
`sketches_shown_in_file` and `construction_shown` /
`construction_shown_in_file`: of the items whose light bulb the file
tells, those shown after the import and those the file shows,
`differ_from_file`: those that differ; `copied` and `copies_differ`: the
parts' sketches and construction features copied into the assembly's
components, and of them those shown or hidden otherwise than in the part,
mitcad#2709);
`assemblies` (sub-assembly files); `resolution`
(files per way they were found); `files` (each: `saved`, `path`, `found`
(`as saved`, `relative to the assembly`, `by the saved path's tail`, `by
name`, `as chosen`, `in a searched folder`, `missing`), `found_by` (the
same as a key, mitcad#2658: `saved`, `relative`, `tail`, `folder_tree`,
`chosen`, `searched`, `missing`), `search_path` (the folder of
`search_paths` it was found in),
`kind`, `status`, `identity`, `occurrences`, `component`, `translation` (what
the translation report of an assembly converted from another format says
of a part without geometry, mitcad#1913), and for parts
`part`: the part import's `bodies`, `solids`, `valid`, `not_built`,
`history` (the part's design was read), `outcome` (`replayed`: its
design replayed and copied into the component; `bodies`: placed without
its design history), `copied_after_replay` (true when only mirrored or
scaled copies of replayed geometry were placed, omitted otherwise), `reason`
(why `bodies`: the placements mirror or scale the part,
`the stored bodies chosen` without `history`, `the part has no design history`,
`the replay failed: <error>`, `the replay hung: <notes>`; null when replayed),
`items` (the replay's timeline items), `verified` (of them, those checked against
the part's history), `parameters` (made), `counts` (items per outcome), `features`,
`hangs` (the watchdog's notes), `warnings` (how many), `units`,
`material`, `geometry` (as `import_ipt`'s), `light_bulbs` (as
`import_ipt`'s, for replayed part definitions), `seconds`);
`display`, `boxes`, `centers` (each `compared`, `agree`, `worst` in mm,
`failures`); `pass` (every display and range box check agrees);
`occurrence_list` (each placed or suppressed occurrence with its path
name, `file` index, `occurrence` uid, `grounded`, `hidden`, `copied`,
`checks`);
`warnings`; `seconds`.

### Import and export > IFC import

The command's result: `file`, `products`, `bodies` and `report`:
`format` (`ifc`), `file`, `schema` (`IFC2X3`, `IFC4`, `IFC4X3`),
`schema_name`, `view_definition`, `originating_system`, `project`,
`length_unit`, `angle_unit`, `units` (the document's units when set),
`products` (each: `id`, `global_id`, `kind`, `class`, `name`,
`outcome`, `component`, `bodies`, `occurrences`, `features`,
`parametric` and `stored` (item kinds), `volume`, `quantity`,
`quantity_difference`, `notes`), `outcomes` (products per outcome),
`maps` (each: `map`, `name`, `component`, `occurrences`, `bodies`,
`volume`, `notes`), `components`, `storey_planes`, `grid_axes`,
`appearances`, `features`, `bodies`, `quantities` (`compared`, `agree`,
`worst`, `differ`), `total_volume` (mm³, each map's bodies counted once
per occurrence), `warnings`, `low_memory`, `seconds`, `read_seconds`,
`instances`, `left_out_instances`, `text_report`.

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

### Import and export > .solidcraft import

The result has `file`, `design`, `format` (`solidcraft`), `items`,
`bodies`, `counts` (features `parametric`, `partial`, `unmapped`,
`failed`, `skipped`) and `report`: per feature its id, name, kind,
outcome, the MitCad features it became and notes; the parameters (the
design's expression and MitCad's, a renamed one's MitCad name); the
sketches with their points, curves and constraint and dimension counts
(the file's and those that came in) and what was left out; the joints;
the motion links (`links`: per link its number, name, coupling, outcome,
feature and notes); the bodies measured (volume, area, world box per placed body; `valid` when `expected` asks for it); the kinds
without a MitCad counterpart with their counts; notes; and `check` with
`expected`.

### Import and export > .dwg import

- **Report** (`report`): `version`, `units`, `drawing_units`, `unit_mm`,
  `units_assumed`, `extents` (`$EXTMIN`/`$EXTMAX`, mm), `bounds` (every
  placed body's box), `entities` and `taken` (by type), `left_out` (`type`,
  `count`, `why`: 2D entities, wires, entities without B-rep data, ...),
  `paper_space`, `objects`, `objects_failed`, `components` (`name`,
  `bodies`, `occurrences`, `placed` in all), `copied_inserts`, `bodies`,
  `solids`, `meshes`, `valid`, `solid_volume` (mm³, every placement),
  `cylinder_diameters`, `not_built`, `records` (each B-rep record's form:
  text, binary or binary from the data storage, and ASM version),
  `checks` (every body built and valid, the bounds within the extents,
  the `expect` values) and `pass`, `warnings`. The command's result:
  `file`, `bodies`, `components`, `report`.

### Import and export > .3dm import

- **Report** (`report`): `format` (`3dm`), `version` (the archive's: 50,
  60, 70, 80), `application`, `units` (the document's, when set),
  `file_units`, `unit_mm`, `units_assumed`, `tolerance` (the model's
  absolute tolerance, its units), `layers`, `objects` and `taken` (by
  kind), `left_out` (`type`, `count`, `why`, `design`), `components`
  (`name`, `bodies`, `occurrences`, `placed`, `component`),
  `copied_instances`, `bodies`, `solids`, `meshes`, `valid`,
  `solid_volume` (mm³, each body once), `render_mesh_fallbacks`,
  `not_built` (`source`, `error`, and for agents `object`: the object's
  index in the file; a SubD whose net makes no cage, or whose Form fails,
  is one), `forms` (each SubD's Form: `name`, `uid`, `source`, `object`,
  `component`, the cage's `vertices`, `faces`, `creases`, `corners`,
  `closed`, `built`), `checks` (every body built and valid, every solid,
  surface and mesh taken) and `pass`, `warnings`, `warning_details`,
  `notices`. The command's result: `file`, `bodies`, `components`,
  `notices`, `report`.

## Print profiles

| Command | Fields | Result |
|---|---|---|
| `import_print_profile` | `path`, `dialect`, `into` (`design` the default, `user`, `project`), `project`, `choose` (into the design: the root chooses the printer and process read; true by default) | into the design (one undo step `Import Print Settings plate.3mf`): `printers`, `processes` (`id`, `name`), `materials` (`id`, `name`: a name the design already holds is numbered, `PLA (2)`, `PLA (3)`, ...; `colour`: its appearance's `#RRGGBB`; `source`: the file it came from, mitcad#1728), `chosen`; into a library: `items` (`kind`, `id`, `name`, `version`, `path`); both `dialect` and `report`: `mapped`, `mapped_keys`, `kept`, `kept_keys`, `left_out`, `problems`, `log` |

| Command | Fields | Result |
|---|---|---|
| `import_slicer_presets` | `dialect` (`bambu_studio`, `orcaslicer`, `qidi_studio`), `folder` (the slicer's data folder, `slicer_presets`' `folder`), `presets` (`[{path, same_name}]`, `same_name` `copy` or `override`), `into` (`design` the default, `user`, `project`), `project` | as `import_print_profile`'s (into the design `printers`, `processes`, `materials`, each `id` and `name`; into a library `items`), the overridden items among them, with `overridden` (`kind`, `id`, `name`; in a library `version`, `path`), `copied` (`kind`, `name`, `from`: the preset's name), `dialect`, `into`, `report` |

## Import reports: row statuses and the verdict

Every import command's result (`import_f3d`, `import_fcstd`, `import_ipt`,
`import_iam`, `import_ifc`, `import_rvt`, `import_solidcraft`,
`import_dwg`, `import_3dm`) says of each row of its report whether it is
fine, and of the whole import in one line
(`mitcad_import::report_status::annotate`, `core/import-base`):

- each design (an `.f3d` file's `report.designs[]`, every other import's
  `report`) gets `verdict`, and the result gets the `verdict` of all its
  designs: `{"status": "ok"|"warning"|"error", "message", "rows": {"ok",
  "warning", "error"}, "warnings"}`, `warnings` the count of the report's
  warnings. The status is `error` when a row is, else `warning` when a
  row is or the report has a warning, else `ok`. The message: "Everything
  came in: all 11 features parametric, the body matches the file.", "Came
  in with 2 warnings.", "1 feature could not be imported; 1 warning."
