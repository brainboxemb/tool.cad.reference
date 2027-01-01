{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cache",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cache.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cache.json)

Caches \> Memory cache and diagnostics

## Upstream example (not replay-verified)

```json
{
  "disk": true,
  "query": "cache"
}
```

## Native reference text

Caches > Memory cache and diagnostics

| Command / query | Fields | Result |
|---|---|---|
| `cache` query | `disk` (default false: also read what the store's files hold) | `memory`: `bytes`, `budget` (null for none), `used` (bytes / budget), `results`, `features`, `lookups`, `hits`, `misses`, `restored` (from the store), `evicted`, `evicted_bytes`, `by_feature` (`uid`, `name`, `type`, `results`, `bytes`; the largest first), `by_type` (`type`, `features`, `results`, `bytes`); `store` (null without one): `dir`, `build_id` and what the stores of this process did: `lookups`, `hits`, `misses`, `damaged`, `other_build`, `read_bytes`, `read_ms`, `writes`, `write_bytes`, `write_ms`, `write_errors`, and with `disk` its `disk`: `files`, `bytes`, `other_builds` {`files`, `bytes`}, `damaged`, `by_document` (`document`, `features`, `results`, `bytes`), `by_feature` (`document`, `uid`, `name`, `type`, `results`, `bytes`), `by_type`, the largest first; `last_recompute`: `evaluated`, `restored`, `cached`, `evaluate_ms`, `restore_ms`, `features` in timeline order (`uid`, `name`, `type`, `source`: `evaluated`, `store`, `cache`, `suppressed` or `rolled_back`; `ms`: how long it took now; `evaluated_ms`: how long its evaluation took) |

## Queries

Other queries: `sketch` ([Sketch queries](sketch-geometry.md#sketch-queries)),
[analysis](construction-measure.md), [components](assemblies.md#component-commands-and-queries),
`dxf_info` ([DXF](import-export.md#dxf-into-sketches)), `cache` ([Caches](#caches)),
`tangent_chains` ([Tangent chains](#tangent-chains)), `placement_features`
([Features that insert, move or
join](#features-that-insert-move-or-join)), `discard_history`
([Discard History](#discard-history)), `feature_inputs` ([Feature
inputs](#feature-inputs)), `policy`, `policies`, `sketch_supports`
([Design policy](#design-policy)), `project_policy` ([A project's policy
and presets](#a-projects-policy-and-presets)), `measurements` and
`annotations`
([Measurement objects](construction-measure.md#measurement-objects), [Annotations](drawing-annotations.md#annotations)).

### Caches > Memory cache and diagnostics

The bridge's `query` adds to the `cache` answer `process`: `resident`,
`peak_resident` and `heap` bytes (`geometry::process_memory`, OCCT's
`OSD_MemInfo`). `mitcad-cli info <file> --diagnostics` prints it
(`Cache: {...}`, with `disk`). Tests: `core/model-tests/api/src/cache_tests.rs`,
ctest `cli.store_diagnostics`.

## Libraries for a newer MitCad

**Where `library_info` reads it.** From the version's `min_mitcad` when the
service gives it; else from the library cache's manifest of that version,
when `cache` names the folder; else from `GET
/libraries/{ref}/versions/{version}`, whose answer has the manifest without
the files. A version is asked for once while MitCad runs, and one that could
not be read stops nothing: the download then says it.

## Pipe ends

**The piping libraries.** `library_piping` (a library command) lists the
libraries on this computer with piping components, each at the version that
this MitCad uses (one that has only versions for a newer MitCad is left out,
as in `build_piping_choices`): `libraries`, each with its `id` and `closed`
(true for one for Pro or Enterprise subscribers), and `designs_read`, how many
designs of libraries were read for their ends since the program started (an
index has them, so none is). With `offers` false it also forgets what
`piping_libraries` kept.
`piping_libraries` (a MitCad Cloud command; `service`, `cache`: the library
cache's folder) asks which of MitCad Cloud's the account may download: those
with a component in the curated group Piping and a version that it can fetch
and this MitCad can use, the newest such one. It answers `shown` (one of them
is for Pro or Enterprise) and `libraries` (each `library`, `name`, `version`,
`access`, `on_computer`), and keeps the components of those that are not on
this computer in the cache (`mitcad-piping-offers.json`), from their manifests
and indexes alone, so that `build_piping_choices` lists them
(`picked.offered`: the version to get with `community_library_fetch` before it
is placed). While `subscriber_libraries_shown` is false it answers `shown`
false and offers nothing. A library without an index is not offered.

## Simulation studies

| Command | Fields | Result |
|---|---|---|
| `add_simulation_study` | `name` (when left out, the next free name of its `kind`: `Static1`, `Modal1`, `Buckling1`, `Thermal1`, `ThermalStress1`, `Nonlinear1`, `Topology1`, `Aircraft1` for `aerodynamics`, `DropTest1` for `drop`; `Thermal2` when `Thermal1` exists), `kind`, `bodies` (uids or names, or `{body, occurrence}`: the body in a placement, [a component placed more than once](#simulation-a-component-placed-repeatedly)), `materials` (`{body, material}`, the body by uid or name), `supports`, `loads`, `load_cases`, `mesh`, `solver`, `contact_tolerance` (each in the file form above) | `name`; undo step `Add Bracket` |
| `edit_simulation_study` | `name`, `new_name`, and any of the parts of `add_simulation_study`: each one given replaces the study's | `name`, and `settings_off` when [bodies taken off](#simulation-bodies-taken-off-a-study) had settings; undo step `Edit Bracket` (none when nothing changes) |
| `delete_simulation_study` | `name` | undo step `Delete Bracket` |
| `copy_simulation_study` | `name`, `new_name` (`<name> Copy`, numbered when taken, when left out) | `name`; the study's type, bodies, settings, materials, supports, loads, contacts and probes, without its mesh and results; undo step `Add Bracket Copy` |
| `solve_simulation_study` | `name`, `cache` (a results folder: current results are taken from it, new ones written to it), `vtk` (a `.vtu` file of one load case: the mesh with the displacement, von Mises, stress and strain averaged at the nodes, the shear strains the tensor's components, half of the engineering ones, the body per cell), `load_case` (the VTK file's; the first when left out) | `study`, `from_cache`, `file` (the results file written), `vtk`, and the results in brief as `simulation_results` gives them; refused in words while the check finds problems |
| `clear_simulation_cache` | `cache` (the folder) | `removed`: the results files removed |

| Query | Fields | Result |
|---|---|---|
| `simulation_studies` | | each study in its file form, with `body_names`; a study this version of MitCad cannot open has only `name`, `identity`, `available` (false) and `why` (in words): it stays in the design as it is, and `delete_simulation_study` alone takes it |
| `simulation_check` | `study` | `study`, `ready`, `problems` (in words), `notes` (in words, not problems) |
| `simulation_results` | `study`, `load_case` (one; all when left out), `at` (a point to probe, mm) | `solved` (false when the session has no results of the study), `current` (whether they are of the design as it is now), `key`, `bodies`, `mesh` (`nodes`, `elements`, and `bodies`: per meshed body the checks after meshing: `body`, `nodes`, `elements`, `size` (the largest element, mm), `volume` and `body_volume` (mm³) with `volume_difference` (the mesh's over the body's, minus 1), `node_distance` (the largest distance of a boundary node from its face's surface, mm), `missing_faces` (faces left without a boundary triangle), `straightened` (curved edges kept straight, or curved part of the way, to keep their elements valid and not nearly flat), `unsnapped` (boundary nodes left short of their surface for the same reason), `quality` (`min_dihedral`, `max_dihedral` in degrees, `min_radius_ratio`, `mean_radius_ratio`, `min_scaled_jacobian`, `min_jacobian_ratio` (the curved elements' smallest Jacobian over their straight-sided shape's: 1 when all are straight, near 0 for one folded nearly flat; the mesher keeps at least 0.1), `slivers`, `radius_ratios`: the elements counted by radius ratio in tenths, 0 to 1), `coarse_curves` (rounded faces with fewer elements than the `curvature` asks for, the smallest element being too large for them), `notes` (the mesher's stages that stopped early); and `warnings`: what the mesh makes less sure in the results, in words: elements too large for how a thermal stress study's temperature curves through them, a volume more than 1 % off, faces left out, a mesh that ran out of elements, too few elements on small rounded faces, a nearly flat element at a body's largest stress, which may then read too high, and in a modal or buckling study elements more than 8 times as long as a body's walls are thick, which make its frequencies or multipliers read too high; and, only when there is such an element, `flat_at_peak`: per load case and body its most stressed node's place `at` (mm), `body`, `load_case` and its `jacobian_ratio`), `solver` (`method`, `dofs`, `memory` in bytes, `device`: what the solves ran on), `units`, `cases` (each `name`, `max_displacement` and `max_von_mises` with their `value` and the node's place `at`, `min_safety_factor` (yield strength over von Mises, bodies with a yield strength only), `reactions` per support (`force`, `moment` about the origin), `iterations`), `probe` (with `at`: the `body` and per case the `displacement`, `von_mises`, `principal`, `stress` and `strain` there, as the colors show them, or `outside`; both lists are xx, yy, zz, xy, yz, zx, and a shear strain in it is the tensor's component, half of the engineering shear strain `simulation_field` gives: G is the shear stress over twice it) |
| `simulation_cache` | `cache` (the folder) | `files`, `bytes` |
| `simulation_field` | `study`, `load_case` (the first when left out), `quantity` (`displacement` by default, `displacement_x`, `displacement_y`, `displacement_z`, `von_mises`, `max_principal`, `min_principal`, `tresca`), `scale` (the deformed shape's displacement scale; 0: undeformed; left out: the largest displacement a twentieth of the mesh's size) | `solved`, `current`, `load_case`, `quantity`, `unit` (`mm` or `MPa`), `scale`, `min`, `max`, and the outside of the mesh as `points` (x, y, z after each other), `values` (one per point, stresses averaged at the nodes) and `triangles` (three point indices each, counter-clockwise from outside): the results view's colour contours |

## Simulation: results read from a folder

`simulation_results` takes `cache` (a results folder, as
`solve_simulation_study` takes it): when the session has no current
results of the study, current ones the folder holds are read and kept in
the session, as Solve takes them, without solving; with neither the
answer is `solved: false` as before, and so it is for a study added in this
session [before its first solve](#simulation-whose-results-they-are).
A study's eye in the Browser reads
a design's results this way after the design is opened again. With
`cache` the query reads files (file IO, as
`simulation_cache`).

## Simulation: propeller performance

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

## Simulation: aerodynamics of an aircraft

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

## Simulation: parameters and kept results

| Command | Fields | Result |
|---|---|---|
| `set_simulation_parameters` | `name`, `parameters` (names, at most 20, in place of those listed) | `parameters` |
| `change_simulation_parameters` | `name`, `values` (`{"Pitch": "160 mm"}`: a number in mm, radians or without a unit, or a text with units) | `changed` |
| `keep_simulation_result` | `name`, `result` (its name; the next free `Result 1` when left out) | `result` |
| `rename_simulation_result` | `name`, `result`, `new_name` | `result` |
| `delete_simulation_result` | `name`, `result` | |
| `use_simulation_values` | `name`, and either `result` or `step` (of the last range, from 1) | `changed` |
| `solve_simulation_range` | `name`, `parameters` (one or two of `{parameter, first, last, steps}`), `cache`, `gpu` (true) | as `simulation_range` |

- **A range** is solved on a copy of the design: the design, its undo history
  and the study's present result stay as they are. Each parameter takes 2 to
  50 evenly spaced values, at most 200 steps in all, the first parameter the
  slower one. The steps are solved one at a time, for an airflow too. A step
  whose design fails, or that cannot be solved, is a row with its `failure`.
  A cancelled range keeps its finished steps (`ended`: `running`, `done`,
  `cancelled`). The session keeps the last range of each study; it is not
  saved. With `cache` each step's results are read from the folder when it has
  them, and written to it. A step with the design an airflow study is already
  solved for in this session takes that result and is not solved again.

## Simulation: whose results they are

The session keeps results by the study they were solved for, not by its
name: the results of every kind of study, the load steps of a nonlinear
study while it is solved, the mesh of `mesh_simulation_study` and
the range of `solve_simulation_range`. `simulation_studies` gives each study's
`identity`, a whole number:

- A study added or copied in this session is `solved: false` before its first
  solve, also with `cache` and results of the same inputs in the folder:
  `solve_simulation_study` with `cache` takes those (`from_cache: true`). The
  studies of an opened design read theirs with `cache` as above.
