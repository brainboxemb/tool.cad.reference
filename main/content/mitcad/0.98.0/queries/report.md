{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "report",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/report.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/report.json)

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
in [docs/architecture.md](../../../../docs/architecture.md).

## Queries

- `report` as text is `Document::report(false)` (what `mitcad-cli`
  prints).

## Scripts

A step `{"query": {"query": "report"}}` (any query; a step with no `cmd`)
asks the query of the document after the steps before it. Its answer is the
step's: one of `run_script`'s `results`, and in `mitcad-cli run --answers`'s
file. A refused query fails the script. So one opening of a design answers
for several changes in turn:

```json
[{"cmd": "set_parameter", "name": "width", "value": "24 mm"}, {"query": {"query": "report"}}, {"cmd": "undo"},
 {"cmd": "set_parameter", "name": "height", "value": "6 mm"}, {"query": {"query": "report"}}, {"cmd": "undo"}]
```

Tests: `core/model-tests/api/src/script_query_6052_tests.rs`.

### Import and export > .f3d import with the timeline

The result: `file`, `design`, `items` (timeline items), `counts` (items
per outcome: `parametric`, `partial`, `fallback`, `skipped`), the
`verdict` of all its designs ([Import reports](#import-reports)) and
`report`, per design (`report.designs[]`):

- `parameters` (imported, as values, renamed, skipped, mismatched);

- `items`: `index`, `name`, `type`, `outcome`, `features`, `verified`,
  `note` (the agents' text, with the sketch's ids) and `note_message`
  (the same in plain words, which the import report shows; [Notes in
  plain words](#notes-in-plain-words)), `component` when not the root,
  `geometric_deviation` (the largest distance in mm beyond 0.001 mm at
  which a lookup of its decoded inputs took the replay's geometry for the
  file's, when one did), `exact_retry` when it was tried again on the
  file's stored state before it (`state`, `bodies` (`keep` or
  `replace`), the replayed bodies `kept` and `replaced` and whether it
  `matched` there), `seconds` and `evaluated_seconds` ([The time of each
  item](#the-time-of-each-item)), `deviation` or `accepted_deviation`
  ([Deviating results kept at import](#deviating-results-kept-at-import));

- `retry_question` (`item`, `answer`: where the import asked about those
  bodies, and the answer), `geometric_tolerance` (the option used);

- `history` (`states`, `built`, `matched`, `reached_end`; `not_used`:
  true when `no_verify` turned the history off);

- `bodies`: each of the file's stored solids with `file_volume`, the
  replayed body it matched, `volume_difference`, `max_deviation`,
  `relative_difference` (missing when the boolean differences did not
  finish in time, were left out because every sample lay within 0.01 mm,
  or gave more than the deviations allow), `file_faces` and
  `mitcad_faces` (the faces of both), `file_split_faces` (where the
  replayed body has fewer faces: how many of the file's are its splits
  and slivers that the replay need not make, faces narrower than the
  geometric tolerance and all but one of the pieces of a face the replay
  has whole);

- `extra_bodies`;

- `warnings`, among them one that names the final bodies that are not
  those stored in the file (`the final bodies differ from those stored in
  the file: …`): a stored body the replay has none for, a volume more
  than 0.01 % (1e-4 relative) from the file's or a number of faces other
  than the file's (fewer by no more than `file_split_faces` counting as
  the file's), a replayed body the file does not store;

- `components` (`components` made, `occurrences` placed, `external`
  occurrences of other documents placed as occurrences of empty
  components, `linked` those of them filled from their documents' files,
  `placed_inside` the captured positions inside them that placed copied
  occurrences, `items` per component);

- `joints` (`joints` that came in as joints, their `fixed_sides` and
  `inserted_sides` (on components of other documents), joints
  `kept_as_built`, `as_built` joints, joint `origins`, `grounded`
  occurrences, captured `positions`, `skipped` items, `ungrounded`:
  unground items);

- `references` (the documents the design refers to), `appearances`,
  `upright` for a design modelled with another up direction (all three
  below), `stopped` when the import was stopped, `low_memory` when it ran
  low on memory;

- `replay_result`, `replay_message` and `replaced` ([The replay's
  result](#the-replays-result-matching-replaced-differing-or-not-replayed)),
  the rows' `row_status` and the design's `verdict` ([Import
  reports](#import-reports)).

#### Import and export > Import reports > Row statuses and the verdict

- Each design (an `.f3d` file's `report.designs[]`, every other import's
  `report`) gets `verdict`, and the result gets the `verdict` of all its
  designs: `{"status": "ok"|"warning"|"error", "message", "rows": {"ok",
  "warning", "error"}, "warnings"}`, `warnings` the count of the report's
  warnings. The status is `error` when a row is, else `warning` when a
  row is or the report has a warning, else `ok`. The message: "Everything
  came in: all 11 features parametric, the body matches the file.",
  "Came in with 2 warnings.", "1 feature could not be imported; 1
  warning." A design whose replay the stored bodies replace has a verdict
  that says so first ([The replay's
  result](#the-replays-result-matching-replaced-differing-or-not-replayed)).

#### Import and export > Import reports > The time of each item

Each item of an `import_f3d` report (`report`'s `items`) that the replay
takes one by one has `seconds`: how long the replay spent on it, to the
hundredth, on the import's clock, which leaves the machine's load out;
missing for an item not replayed one by one. An item whose definitions
were evaluated also has `evaluated_seconds`: the part of its `seconds`
spent evaluating them on the item's own document or waiting for a worker
that evaluates one ahead, to the hundredth, on the same clock (missing
when there was none, or all in under 0.005 s). The rest of the item's
time is its translation (the profile's regions, the regions by the
stored bodies, a cut's walls), its checks and a fallback, so a slow item
shows which took its time. Being measured, both may differ between two
imports of one file that otherwise give the same report; tests comparing
whole reports leave them out. The ctests `f3d.corpus_designs.*` print
each design's three slowest items by their places on the timeline
(`slowest items: #88 30.61 s, …`).

The `.sldprt` part report (`import_sldprt`'s `report`) gives the times
in its history's `replay.items` (`index`, `type`, `outcome`, `seconds`,
`evaluated_seconds`), and the part's `step_seconds` on the import's
clock: `stored_bodies` (the stored bodies built), `history` (the feature
history read, replayed, compared and, when not kept, undone) and `rest`
(the stored bodies taken in, the checks, the report). The ctests
`sldprt.corpus.*` print both for every part of 30 s or more, by its
content's id. Each of its `bodies` has `build_steps` too: where that
body's build went, in words (each step in seconds, the build before
healing split into curves, surfaces, rolling-ball blends walked and
faces' loops walked, and the edges healing projected by surface kind);
the corpus ctests print it for a slow part's bodies of 100 stored faces
or more. A part that took 30 s or more, or ran over its time
limit, in the run before is imported with the trace
(`MITCAD_IMPORT_TRACE`, kept in the test's work folder as `<content
id>.trace.log`); the test prints the trace's gaps of 2 s or more (at
most 40, the line before and after each) and its last line, with the
part's file name and stem replaced by `<part>`. A slow part's slow step
so is named in the next run of the test, with no run of its own; the
trace changes no result.

#### Import and export > FreeCAD import (.FCStd) > The FreeCAD import's result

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
  component, `color`, `visible` (and `appearance`, `face_appearances`);

- `appearances` (the colours made);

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
  back) and a fallback's `fallback_group`: `missing` (a translation
  MitCad does not have yet: the reason says "not translated"),
  `no_counterpart` (a scripted object, a plain shape, or one FreeCAD
  failed itself), `other` (translated, but it did not build or give
  FreeCAD's shape); the readable report counts them (`fallbacks by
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
  by B-splines of many spans more exactly).

#### Import and export > .ipt import > Options and result of the .ipt import

The command's result: `file`, `design` (the part number), `bodies` (the
number imported) and `report`: `format` (`ipt`), `part_number`,
`material`, `mitcad_material` (the material set, or null), `release` (the
release that saved the file, as it says), `units` (the document's new
length unit, or null) and `unit_code`; `records` (each B-rep record:
`source`, `asm_version`, `bodies`, `history_states` (the states of the
ASM history the record carries), `truncated`); `imported` (each body:
`source` `<segment>#<record>/<body>`, `solid`, `valid` (OCCT's checker),
`volume`, `raw_volume` (before the solids were oriented), `area`,
`faces`, `issues`, `messages` (the builder's, with what the checker
finds wrong), `feature` (its uid; with the history the feature that made
the body), `feature_name` (its name for a person, the one the import
report dialog shows), `bodies` with `uid`, `name`, `kind`; with the
history it lists the document's bodies after the replay); `skipped`
(bodies not built: `source`, `error`); `geometry` (the import of the
stored bodies only: `bodies`, or why there are none: `none` in the file,
or listed bodies `not found`); `warnings`; `seconds` {`read`, `build`};
and with `reference`, `reference`: `file`, `step_solids`, `solids`
(pairs: `step_body`, `step_volume`, `step_area`, `body`, `name`,
`volume`, `area`, `volume_difference`, `area_difference`),
`unmatched_step`, `unmatched_bodies`, `max_difference`, `max_relative`,
`valid`, with `deviation` `max_deviation`, and `pass` (every STEP solid
and every imported solid matched, all within `max_relative`, every
imported solid valid).

### Import and export > .iam import

The command's result: `file`, `occurrences` (placed) and `report`:
`format` (`iam`), `release`, `units`, `unit_code`; `occurrences` (counts:
`placed`, `suppressed`, `hidden`, `of_missing_files`, `not_placed`,
`without_file`, `without_placement`, `copied`, `not_rigid`: a placement
that is not finite or flattens space, placed at the origin); `parts`
(part files: `files`, `imported`, `missing`, `failed`,
`identity_confirmed`, `identity_differs`, `replayed`, `as_bodies`,
`copied_after_replay` (members of `as_bodies` whose only placements are
copies of replayed bodies); `without_geometry`: parts whose files hold
no bodies, `without_geometry_reported`: of them those an assembly's
translation report says something of, `bodies_not_found`: parts whose
result lists bodies not found); `history` (the option); `light_bulbs`
(totals over the replayed part definitions, each counted once regardless
of the number of occurrences; `sketches_shown` / `sketches_shown_in_file`
and `construction_shown` / `construction_shown_in_file`: of the items
whose light bulb the file tells, those shown after the import and those
the file shows, `differ_from_file`: those that differ; `copied` and
`copies_differ`: the parts' sketches and construction features copied
into the assembly's components, and of them those shown or hidden
otherwise than in the part); `assemblies` (sub-assembly files);
`resolution` (files per way they were found); `files` (each: `saved`,
`path`, `found` (`as saved`, `relative to the assembly`, `by the saved
path's tail`, `by name`, `as chosen`, `in a searched folder`,
`missing`), `found_by` (the same as a key: `saved`, `relative`, `tail`,
`folder_tree`, `chosen`, `searched`, `missing`), `search_path` (the
folder of `search_paths` it was found in), `kind`, `status`,
`identity`, `occurrences`, `component`, `translation` (what the
translation report of an assembly converted from another format says of
a part without geometry), and for parts `part`: the part import's
`bodies`, `solids`, `valid`, `not_built`, `history` (the part's design
was read), `outcome` (`replayed`: its design replayed and copied into
the component; `bodies`: placed without its design history),
`copied_after_replay` (true when only mirrored or scaled copies of
replayed geometry were placed, omitted otherwise), `reason` (why
`bodies`: the placements mirror or scale the part, `the stored bodies
chosen` without `history`, `the part has no design history`, `the replay
failed: <error>`, `the replay hung: <notes>`; null when replayed),
`items` (the replay's timeline items), `verified` (of them, those
checked against the part's history), `parameters` (made), `counts`
(items per outcome), `features`, `hangs` (the watchdog's notes),
`warnings` (how many), `units`, `material`, `geometry` (as
`import_ipt`'s), `light_bulbs` (as `import_ipt`'s, for replayed part
definitions), `seconds`); `display`, `boxes`, `centers` (each
`compared`, `agree`, `worst` in mm, `failures`); `pass` (every display
and range box check agrees); `occurrence_list` (each placed or
suppressed occurrence with its path name, `file` index, `occurrence`
uid, `grounded`, `hidden`, `copied`, `checks`); `warnings`; `seconds`.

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

The result has `file`, `design`, `format` (`solidcraft`), `items`,
`bodies`, `counts` (features `parametric`, `partial`, `unmapped`,
`failed`, `skipped`) and `report`: per feature its id, name, kind,
outcome, the MitCad features it became and notes; the parameters (the
design's expression and MitCad's, a renamed one's MitCad name); the
sketches with their points, curves and constraint and dimension counts
(the file's and those that came in) and what was left out; the joints;
the motion links (`links`: per link its number, name, coupling, outcome,
feature and notes); the bodies measured (volume, area, world box per
placed body; `valid` when `expected` asks for it; `appearance`, the name
of its own appearance); the appearances the file's colours made
(`appearances`: per appearance its `name`, `color` bytes, `opacity`,
`bodies` and number of `faces`); the kinds without a MitCad counterpart
with their counts; notes; and `check` with `expected`.

### Import and export > .dwg import

- **Report** (`report`): `version`, `units`, `drawing_units`, `unit_mm`,
  `units_assumed`, `extents` (`$EXTMIN`/`$EXTMAX`, mm), `bounds` (every
  placed body's box), `entities` and `taken` (by type), `left_out` (`type`,
  `count`, `why`: 2D entities, wires, entities without B-rep data, ...),
  `paper_space`, `objects`, `objects_failed`, `components` (`name`,
  `bodies`, `occurrences`, `placed` in all), `copied_inserts`, `bodies`,
  `solids`, `meshes`, `valid`, `hidden_bodies` and
  `hidden_occurrences` (hidden on their own, not by what they are in),
  `solid_volume` (mm³, every placement),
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

### Import and export > .sldprt and .sldasm import

- **Report** (`report`): a part: `container` (compound file or record
  container), `version`, `configurations` (`name`, `id`, `active`),
  `configuration`, `source` (`partition`, `imported features`, `none`),
  `transmits` (each XT transmit read: `stream`, `modeller_version`,
  `schema`, `nodes`, `bodies`), `bodies` (`name`, `kind`, `built`,
  `solid`, `valid`, `volume`, `faces`, `stored_faces`, `skipped_faces`,
  `unknown_edges`, `issues`, `bounds`, `geometry_bounds`,
  `box_holds_geometry`, `error`), `bounds`, `history`. An assembly:
  `container`, `version`, `occurrences` (`placed`, `hidden`, `suppressed`,
  `virtual`, `not_placed`, `not_rigid`), `files` (as `list_files`, with
  `outcome`: `bodies`, `assembly`, `missing`, `failed`; `error`; each
  configuration's part report with `built_bounds`, `stored_bounds`,
  `within_stored_bounds`), `parts` (`files`, `imported`, `missing`,
  `failed`), `assemblies`, `boxes`, `mates`. Both: `warnings`, `notices`,
  `seconds`. The command's result: `file`, `format`, `notices`, `report`.

## XT import

- **Report** (`report`): `file`, `format` (`xt`), `form` (`text`,
  `binary`), `modeller_version`, `schema`, `transmit` (`part`,
  `partition`), `assembly`, `nodes`, `bodies` (as the `.sldprt` part's,
  with `colour`, `coloured_faces` and, in an assembly, `component`),
  `components` (`name`, `kind`: `part` or `assembly`, `component`,
  `occurrences`), `occurrences` (`name`, `component`, `parent`,
  `instance_name`, `rows`: the placement in mm), `sub_assemblies`,
  `bounds`, `checks`, `pass`, `warnings` (each body's geometry not read
  as `<body>: not read: <what>`, a body not built or not valid, an
  instance not placed), `items`, `outcomes`, `notices`, `seconds`. The
  command's result: `file`, `format`, `notices`, `report`.

## .par, .psm and .asm import

- **Report** (`report`), a component's: `file`, `format` (`par`, `psm`),
  `release`, `modeller_version`, `material`, `flat_pattern`, `bodies` (as
  the XT import's), `hidden_bodies`, `built_bounds`, `bounds`, `checks`,
  `pass`, `items`, `notices`, `warnings`, `seconds`. An assembly's:
  `file`, `format` (`asm`), `release`, `occurrences` (counts: `placed`,
  `hidden`, `suppressed` and those left out), `placements`, `files` (each
  linked file: how it was found, its outcome and its `report`), `parts`
  (`files`, `imported`, `missing`, `failed`), `assemblies`, `bodies`
  (`stored`, `built`, `solids`, `valid`), `boxes`, `pass`, `notices`,
  `warnings`, `seconds`. The command's result: `file`, `format`,
  `notices`, `report`.

### Print profiles > Import from a slicer

| Command | Fields | Result |
|---|---|---|
| `import_print_profile` | `path`, `dialect`, `into` (`design` the default, `user`, `project`), `project`, `choose` (into the design: the root chooses the printer and process read; true by default) | into the design (one undo step `Import Print Settings plate.3mf`): `printers`, `processes` (`id`, `name`), `materials` (`id`, `name`: a name the design already holds is numbered, `PLA (2)`, `PLA (3)`, ...; `colour`: its appearance's `#RRGGBB`, or `#RRGGBBAA` for one kept with its alpha; `source`: the file it came from), `chosen`, `nozzle_assignments` (a project whose plates assign nozzles by hand: [Nozzle assignments of print plates](#nozzle-assignments-of-print-plates)); into a library: `items` (`kind`, `id`, `name`, `version`, `path`); both `dialect` and `report`: `mapped`, `mapped_keys`, `kept`, `kept_keys`, `left_out`, `problems`, `log` |
| `import_slicer_presets` | `dialect` (`bambu_studio`, `orcaslicer`, `qidi_studio`), `folder` (the slicer's data folder, `slicer_presets`' `folder`), `presets` (`[{path, same_name, review}]`, `same_name` `copy`, `override` or `update_print_settings` with its `review`; may be empty with `merge_separate`), `into` (`design` the default, `user`, `project`), `project`, `printers` (`[{"printer", "nozzle"}]`, a nozzle null or left out for any: only the presets and variants of those printers and nozzles come in, a preset for any printer always; all when left out), `merge_separate` (merge the target's [materials kept apart](#a-filaments-variants-per-printer-and-nozzle) first, in the same undo step) | as `import_print_profile`'s (into the design `printers`, `processes`, `materials`, each `id` and `name`; into a library `items`), the overridden items among them, with `overridden` (`kind`, `id`, `name`; in a library `version`, `path`), `copied` (`kind`, `name`, `from`: the preset's name), `updated` (with `update_print_settings`), `merged` (`[{"id", "name", "from"}]`, `from` the ids merged; with `merge_separate`), `dialect`, `into`, `report` |

## Simulation studies: Show Mesh, markers and the report

- **`solve_simulation_study` with `report`** writes the report of the
  results it answers (metric) to that HTML file after the solve and
  answers `report`; `mitcad-cli simulate <design> <study> --report
  <file.html>` does it headless.

| Extends | Fields | Result |
|---|---|---|
| `solve_simulation_study` | also `report` (an HTML file) | also `report`: the file written |

## Simulation studies: propeller performance

`solve_simulation_study` calculates it (with `cache` and `report`; it has no
mesh to write with `vtk`), `simulation_check` names a rotation speed not set
and bodies that are gone, and `simulation_results` gives:

- `thrust` (N), `torque` (N·m) and `power` (W); in flight `efficiency` (0 to
  1), standing still `figure_of_merit` (the other is null); the coefficients
  `ct` = T/(ρ n² D⁴) and `cp` = P/(ρ n³ D⁵) and the `advance_ratio` V/(n D);

- `tip_mach`, `reynolds` (at 75 % of the radius) and `stalled` (the share of
  the blades' length whose air has separated);

- `rotation_speed`, `flight_speed` and `air` (`density` kg/m³, `viscosity`
  Pa·s, `speed_of_sound` m/s);

- `blades`, `diameter`, `blade_start`, `rotation`, `axis`,
  `thrust_direction` and `notes`, as `simulation_blade` gives them;

- `stations`: 50 rings of a blade, each with its `from`, `to` and `radius`
  (mm), `thrust_per_length` and `drag_per_length` (N/m of one blade, along
  the axis and against the rotation), `angle_of_attack` (degrees),
  `reynolds` and `stalled`;

- `curve`: 40 rows from standing still to the speed where the thrust ends,
  each `flight_speed`, `advance_ratio`, `thrust`, `torque`, `power`, `ct`,
  `cp`, `efficiency`; `end_speed` is that speed, null when the blade tips
  reach the method's limit first;

- `warnings`, what makes these numbers less sure (much of the blade stalled,
  a low Reynolds number, a propeller that brakes), and `limits`, what the
  method leaves out, in words.

## Simulation studies: aerodynamics of an aircraft

`solve_simulation_study` calculates it (with `cache` and `report`; it has no
mesh to write with `vtk`), `simulation_check` names a missing wing and
bodies that are gone, and `simulation_results` gives:

- `mass`, `center_of_gravity`, `inertia`, `density` (of the air), `speed`
  (the speed the stability, the curves by angle and the strips belong to),
  `reference` (the wing's `area`, `span` and mean `chord`) and `axes`;

- `stall`: `speed`, `lift` (the highest lift coefficient of the balanced
  aircraft), `angle`, `first` (where the wing stalls first, in words) and
  `elevator_ends` (the elevator's largest deflection, 25°, ends slow flight
  before the wing stalls);

- `level` (at `speed`) and `best_glide` (with the highest lift-to-drag
  ratio), and `speeds`, a row for each of up to 16 speeds: `speed`, `angle`,
  `elevator` (degrees, trailing edge down positive), `drag` (N: the thrust
  level flight needs), `lift_to_drag`, `sink_rate` and `glide_angle` without
  thrust, and `used`, the most any section uses of its highest lift;

- `neutral_point` (in the design), `ahead_of_neutral_point` (mm the center
  of gravity lies in front of it), `stability_margin` (the same by the mean
  chord), `stable`, `fuselage_margin` (what the fuselage takes from it) and
  `usual_center`, the foremost and the rearmost center of gravity that model
  aircraft usually fly well with (a margin of 15 and 5 %);

- `section_data`, for each `surface` the `source` of its sections'
  coefficients: `model`, `estimate` or `table`;

- `neutral_spread`, how far the neutral point is uncertain: the same flight
  with every section by the trained model (`by_model`) and with every one by
  the estimate (`by_estimate`), the `front` and the `rear` one of these and of
  `neutral_point` (all in the design), and how far these are `apart` (mm). Null
  when they lie within 3 % of the mean chord. Else `warnings` say so, and
  `usual_center` and `balance_advice` are counted from the `front` one, the
  safe side;

- `balance_advice`, what gives the study's `target_margin`:
  `center_of_gravity`, where it must be (in the design), and `aft`, how far
  toward the tail that is (mm; toward the nose negative); `move_mass`, the
  added mass to move, with its `name`, `mass`, `aft` (mm) and its place then,
  `to`: the one named battery, else the heaviest that stays between the
  fuselage's ends; `enough` (false when no single added mass is enough, null
  when nobody can tell: no added mass, or no fuselage); and all of it in
  words in `text`, with a `note` when it is counted from the front one of
  several neutral points. Null without a mass and when the results are not
  current;

- `angles`: by `angle` of attack until past the stall, the coefficients
  `lift`, `induced_drag`, `profile_drag`, `body_drag`, `drag` and `moment`
  (about the center of gravity, nose up), and `lift_to_drag`;

- `derivatives` (per radian) and `controls` (each one's `lift`, `side`,
  `roll`, `pitch` and `yaw` for a degree; roll to the right and yaw with the
  nose to the right are positive);

- `flight` and `at_stall`: their `speed`, `angle` and `strips`, each with its
  `surface`, `at` (in the design), `width`, `chord`, `lift_per_span` (N/m),
  `lift`, `drag`, `moment`, `angle`, `reynolds`, `stall_margin` (the part of
  its highest lift it has left) and `trusted`;

- `notes`, `warnings` (what makes these numbers less sure, or an aircraft
  that is not stable or cannot be balanced) and `limits`, what the method
  leaves out, in words.

### 2D drafting > Measure, inquiry and the clipboard

The command line's response carries, besides "The command line"'s
fields, `report` when a measure or List reports: `kind` (`distance`,
`radius`, `angle`, `area`, `list`), `rows` (each `key`, `name`, `shown`
in the drawing's formats, `value`: a number in the space's unit, an angle
in radians, an area in square units, or a point or a text, and `main` for
the main one) and for List `groups` (`title`, `handle`, `rows`); and
`clipboard`, the clip, when CopyClip or CopyBase ends. The clipboard is
the design's command line's: a copy in one drawing pastes in another of
the same design; another design's command line is given a clip with
`drafting_command_line`'s `clipboard`. A clip's `source` is `drafting`,
or `sketch` for a sketch's curves made into entities, which paste alike
("2D drafting: sketch interop").
