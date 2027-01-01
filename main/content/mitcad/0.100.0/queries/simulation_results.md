{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_results",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_results.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_results.json)

Simulation studies

## Upstream example (not replay-verified)

```json
{
  "at": [
    100,
    5,
    10
  ],
  "load_case": "Service",
  "query": "simulation_results",
  "study": "Bracket"
}
```

## Native reference text

Simulation studies

| Query | Fields | Result |
|---|---|---|
| `simulation_results` | `study`, `load_case` (one; all when left out), `at` (a point to probe, mm) | `solved` (false when the session has no results of the study), `current` (whether they are of the design as it is now), `key`, `bodies`, `mesh` (`nodes`, `elements`, and `bodies`: per meshed body the checks after meshing: `body`, `nodes`, `elements`, `size` (the largest element, mm), `volume` and `body_volume` (mm³) with `volume_difference` (the mesh's over the body's, minus 1), `node_distance` (the largest distance of a boundary node from its face's surface, mm), `missing_faces` (faces left without a boundary triangle), `straightened` (curved edges kept straight, or curved part of the way, to keep their elements valid and not nearly flat), `unsnapped` (boundary nodes left short of their surface for the same reason), `quality` (`min_dihedral`, `max_dihedral` in degrees, `min_radius_ratio`, `mean_radius_ratio`, `min_scaled_jacobian`, `min_jacobian_ratio` (the curved elements' smallest Jacobian over their straight-sided shape's: 1 when all are straight, near 0 for one folded nearly flat; the mesher keeps at least 0.1), `slivers`, `radius_ratios`: the elements counted by radius ratio in tenths, 0 to 1), `coarse_curves` (rounded faces with fewer elements than the `curvature` asks for, the smallest element being too large for them), `notes` (the mesher's stages that stopped early); and `warnings`: what the mesh makes less sure in the results, in words: elements too large for how a thermal stress study's temperature curves through them, a volume more than 1 % off, faces left out, a mesh that ran out of elements, too few elements on small rounded faces, a nearly flat element at a body's largest stress, which may then read too high, and in a modal or buckling study elements more than 8 times as long as a body's walls are thick, which make its frequencies or multipliers read too high; and, only when there is such an element, `flat_at_peak`: per load case and body its most stressed node's place `at` (mm), `body`, `load_case` and its `jacobian_ratio`), `solver` (`method`, `dofs`, `memory` in bytes, `device`: what the solves ran on), `units`, `cases` (each `name`, `max_displacement` and `max_von_mises` with their `value` and the node's place `at`, `min_safety_factor` (yield strength over von Mises, bodies with a yield strength only), `reactions` per support (`force`, `moment` about the origin), `iterations`), `probe` (with `at`: the `body` and per case the `displacement`, `von_mises`, `principal`, `stress` and `strain` there, as the colors show them, or `outside`; both lists are xx, yy, zz, xy, yz, zx, and a shear strain in it is the tensor's component, half of the engineering shear strain `simulation_field` gives: G is the shear stress over twice it) |

## Simulation: the solving device

- **The device in the results:** `simulation_results` and
  `simulation_mesh` answer `solver` with `device` beside `method`, `dofs`
  and `memory`: `"CPU"`, or the GPU's adapter with the graphics interface
  it ran through, such as `"NVIDIA GeForce RTX 3060 (Vulkan)"`, `"… (Metal)"`
  or `"… (DX12)"` (a software adapter: `"llvmpipe (…) (Vulkan, emulated on
  the CPU)"`). The direct solver, modal and buckling analyses and
  topology optimisation's voxel solves run on the CPU; a topology study
  with its shape checked names the check's device. The results file
  keeps it (format version 10); results of an older version are solved
  again.

Tests: `core.fea` (`solver::gpu_backend`: each solution names its device;
`thermal::conduction`: the direct solver's `CPU`; the results file round
trip with a device), `core.model_api` (the report's mesh paragraph),
`cli.simulation_glyphs_sections` (the bracket's `solver.device` in
`simulation_results` and `simulation_mesh`), `cli.simulation_gpu_full`
(`fallback`, and the refusals).

## Simulation: copies, contours and views side by side

- **Meshing time:** the mesh information's bodies give `seconds` (each
  body's meshing, a converging study's last meshing), in
  `simulation_results`' and `simulation_mesh`'s `mesh.bodies`, Show Mesh's
  note and the report's mesh table ("Meshing time").

Tests: `core.fea` (`solver::results_io`: the components, strains, the
equivalent strain, an iso-surface across a bar of the right area, the
block's outline; `iso`'s unit tests), `core.model` (the meshing time in
the mesh information), `core.model_api` (the report's meshing time),
`cli.simulation_study` (Copy Study, a load in a coordinate system and its
glyph's direction, the refusals), `cli.simulation_glyphs_sections` (the
new quantities, iso-surfaces, the outline, a study beside another, the
refusals), `app.unit` (`simulation_results`: bands, a fixed range,
iso-surfaces, the outline and the results beside read, the legend and the
log line), `ui-simulate-test.sh` (Copy Study from the ribbon).

## Simulation: report views and a re-solve

The report (`core/model-api/src/simulation_report.rs`;
the app's side in `app/COMMANDS-2.md`, "The Simulate workspace: the report's
views"):

- **A re-solve after a change:** a solved study
  whose design changes keeps its results readable with `current` false in
  `simulation_results`, `simulation_mesh` and `simulation_report`; the
  supports and loads on faces the change keeps stay on them, and
  `simulation_check` names the ones whose faces are gone. Solved again (no
  file in between), the results are the changed design's and current again.

Tests: `core.model.api` (`simulation_report.rs`: two chosen views numbered
in their order with their legends, an empty legend left out),
`cli.simulation_resolve` (`tools/cli/tests/simulation_resolve.json`: a
cantilever solved, made twice as long, its results, report and mesh out of
date with the support and load kept, solved again: current, its largest
displacement the longer beam's, within 5 % of beam theory and of the short
one's plus the difference), `app.unit` (`simulation_results`: a chosen
view's legend words), `ui-simulate-test.sh` (Add View to Report, the report
saved with it, Clear Report Views).

## Modal and buckling studies

The results: each mode is one of the results' cases, named `Mode 1`,
`Mode 2`, ... in ascending frequency (or size of the multiplier), so
`simulation_field` (`load_case: "Mode 2"`), probes and the VTK file show a
mode shape like a load case: its displacement scaled to a largest value of
1 mm (its largest component positive), its strains and stresses those of
that shape (relative values; no safety factor, no reactions). The answers
of `solve_simulation_study` and `simulation_results` add:

```json
{"analysis": "modal", "load_case": null,
 "total_mass": [3.14e-4, 3.14e-4, 3.14e-4, 5.2e-3, 4.19, 4.19],
 "centre_of_mass": [200, 5, 5],
 "units": {"length": "mm", "force": "N", "stress": "MPa", "frequency": "Hz", "mass": "t"},
 "modes": [{"name": "Mode 1", "frequency": 52.2, "eigenvalue": 107573.0, "rigid": false,
            "participation": [0.0, 0.0139, 0.0, 0.0, 0.0, 0.0],
            "effective_mass": [0.0, 1.93e-4, 0.0, 0.0, 0.0, 0.0],
            "mass_fraction": [0.0, 0.613, 0.0, 0.0, 0.0, 0.0]}]}
{"analysis": "buckling", "load_case": "Load case 1",
 "modes": [{"name": "Mode 1", "multiplier": 2.6987, "reversed": false}]}
```

## Simulation: mesh convergence, mortar tie

- **In the solve** the bodies are meshed and solved, meshed again finer
  from their surfaces and solved again until the watched value of every
  load case settles or the solves run out; a thermal stress study's
  temperatures are solved again on each mesh. With `global` a stress counts
  as settled only when the elements round its place did become smaller. The
  results are the last solve's; `simulation_results` (and the solve's
  answer) adds `convergence`: `refinement`, `watch`, `probe`, `tolerance`,
  `load_case` (the one that changed the most, whose values `steps` gives;
  null when the study has one), `converged`, `left` (about how much more
  still finer meshes would change the value, a share, by its last two
  changes; null when they do not tell), `stopped` (why no finer mesh could
  be made or solved, the results then being the last mesh's that was; else
  null), `rising` (the watched value kept rising in the last two refinements
  without its change shrinking: a stress singularity, a re-entrant corner
  or a point load, whose peak does not converge; read the results away
  from it) and `steps`, each solve's `nodes`, `elements`, `dofs`, `value`
  (MPa or mm), `change` (the share it changed from the solve before; null
  for the first), `refined` (the size of the elements round the value's
  place against theirs in the solve before; null for the first, a
  displacement and `local`) and `error` (the estimated relative error in
  the energy norm: of the energy of the whole mesh, not of a stress, and
  often a third to two thirds too low). The mesh's checks in `mesh` are the last mesh's. A study of
  bodies given already meshed cannot converge (`Bracket: mesh convergence
  needs the geometry of body Bracket to mesh it again`).

| Extends | Fields | Result |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | also `convergence` (the settings above, `true` or `false`) | as above |
| `simulation_results`, `solve_simulation_study` | as before | also `convergence` when the study was solved with it |

## Nonlinear simulation studies

Large displacements and plasticity
(the study's part in `core/model/src/simulation/nonlinear.rs`,
the solver in `mitcad-fea`'s `nonlinear.rs` and `plasticity.rs`). One more
`kind` of the studies above, `nonlinear`, with the same commands, queries,
results folder and undo: supports, loads, load cases, contacts, mesh and
solver as a static study's, and its `nonlinear` part:

- **Results** (not in the design file; results format 4): each kept step
  is a case named `Step 1`, `Step 2`, … (the end of each of the `steps`
  equal steps, and the last state reached when the study stopped early)
  with the displacements, the total strain (Green–Lagrange with large
  displacements), the Cauchy stress and the reactions (their moments about
  the origin from the deformed places with large displacements), and the
  equivalent plastic strain of each step. On the surface of a body that has
  yielded the stresses, carried there from inside the elements, can read up to
  18 % over what its law allows. `simulation_results` answers
  `"analysis": "nonlinear"` and `nonlinear`: `large_displacements`,
  `load_case`, `plastic` (whether a body yields), `completed`, `stopped`
  (null or the text above), `steps` (`name`, `factor` 0 to 1, `iterations`,
  `max_plastic_strain` or null) and `history`, the convergence history:
  every load increment tried with `from`, `to`, `converged` and
  `residuals` (the relative out-of-balance force before each iteration's
  correction, the first before any; null where it grew without bound).
  With `at`, the `probe` also has `curve`: the load–displacement curve
  there, per step its `step`, `factor`, `displacement`, `magnitude` and
  `plastic_strain`. `simulation_field` takes `quantity`
  `plastic_strain` (no unit) and shows the last step unless `load_case`
  names another; with large displacements its automatic scale is 1 (the
  deformation as it is). The VTK file of `solve_simulation_study` is of
  the last step unless `load_case` names another.

## Simulation: sliding contacts, bolt preload

- **Results** (`simulation_results`, `solve_simulation_study`): each case
  of a study with contacts that open and slide or bolts adds `contacts`
  (per contact that is not bonded: `normal_force` and `friction_force` in
  N, `max_pressure` in MPa, `max_penetration` in mm, `touching_area` and
  `sliding_area` in mm²), `bolts` (per bolt: `force`, its tension in N,
  `shortening` in mm, and of a connector `length`, the free length in mm its
  stiffness `E A / L` was calculated with, and `material` by name), `load_steps` and `contact_iterations`.
  `simulation_field` takes `contact_pressure` (MPa), `contact_gap` (mm,
  negative: overlap), `contact_sliding` (mm, how far the sides moved along
  each other) and `contact_status` (0 open, 1 sticking, 2 sliding) at the
  contact sides' nodes (0 elsewhere), on the deformed shape. The results
  file (`mitcad-fea`'s, version 5) keeps them; the results key follows the
  bolts' sections found and their moduli.

| Extends | Fields | Result |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | also `bolts` (the rows in the form above; each given replaces the study's), a contact's `type` and `friction`, `solver.load_steps` | as above |
| `simulation_results` | as before | each case also `contacts`, `bolts`, `load_steps`, `contact_iterations` |
| `simulation_field` | `quantity` also `contact_pressure`, `contact_gap`, `contact_sliding`, `contact_status` | as before, `unit` MPa, mm or none |

## Simulation: plasticity and tensile strength

- **Tensile strength with the results:** `simulation_results` and
  `solve_simulation_study` answer per case (not for a modal or buckling
  study's mode shapes, whose stresses are relative) `max_von_mises`'s
  `tensile_strength` (MPa: that of the material of the body the largest
  von Mises stress is in; null when it gives none) and
  `min_tensile_factor` (`value` and `at`: the lowest tensile strength over
  the averaged von Mises stress, over the bodies whose material gives a
  tensile strength, as `min_safety_factor` is the yield strength's; null
  when none does).

## Simulation: Show Mesh and the report

- **Show Mesh** (`simulation_mesh`): the outside of the session's mesh of
  the study, each boundary face of an element as four flat triangles of
  its own valued by the element's **radius ratio** (three times the
  inscribed sphere's radius over the circumscribed one's: 1 for a regular
  tetrahedron, near 0 for a flat one), undeformed, in the form
  `simulation_field` answers (`points`, `values`, `triangles`, `min`,
  `max`; `quantity` `element_quality`, no unit), with `edges` (the element
  edges on the outside, corner to mid-edge node to corner, two point
  indices each, every edge once), `worst` (the `worst` elements of the
  lowest radius ratio, 10 when left out, at most 100, worst first: `body`,
  `radius_ratio`, `min_dihedral` and `max_dihedral`, the interior angles
  between its faces in degrees, and `at`, its corners' middle in mm) and
  `mesh` (as `simulation_results` gives it, each body's checks after
  meshing). `solved: false` without results in the session; `current` as
  `simulation_results`'.

## Topology studies

- **Results** (not in the design file; results format 8):
  `simulation_results` answers `"analysis": "topology"` and `topology`:
  `status` (`converged`, `iteration_limit`, `stopped`), `update`
  (`optimality_criteria`, or `mma` with a minimum safety factor),
  `penalty`, `iterations`, `compliance` (N·mm), `volume_fraction`,
  `target`, `design_volume` (mm³, of the voxels, obstacles taken out),
  `design_space` (`volume`: the bodies' mm³, `voxel_volume`: their voxels';
  the app warns, as of the rest here and with every target, `lightest` too,
  when they are more than 2 % apart, since the shape is then thicker or
  thinner than the bodies; `filled_faces`: how many of the bodies'
  faces are walls of holes or gaps thinner than a voxel, which the shape
  fills, and the app says so; `wall`: the flat wall across an axis whose
  thickness the voxels round the most, `thickness` and `on_voxels` (mm; 0: no
  voxel is in it), when that is more than 5 % off, else null; the app names
  it; null in results of an earlier
  version), `overhang` (`asked` and `held`, degrees: the flattest overhang
  the voxels allow for the angle asked; the app warns when they differ;
  null without the constraint), `grid` (`origin`, `size`, `cells`),
  `voxels` (`design`, `kept`, `empty`), `history` (per iteration
  `compliance`, `volume_fraction`, `change`, `beta`, `solver_iterations`,
  `stress`: the design voxels' largest von Mises stress, MPa),
  `check` (null without the check; else `compliance`, `voxel_compliance`,
  `difference` (body over voxels, minus 1) and `volume`, or `error` in
  words), `min_safety_factor` (the lowest yield strength of the study's
  bodies over the checked shape's largest von Mises stress; null without the
  check or when a body's material gives none), `stress_limit`
  (the stress the optimisation held the design under, MPa; null without a
  minimum safety factor). Its `cases`
  are the check's static results on the shape's mesh (body `Arm shape`),
  so `simulation_field`, probes and the VTK file show the shape's stresses.
  The results key also follows the obstacles' shapes.

## Simulation: beams, shells and mixed models

- **Results** (the results file's version 6 adds the beams' and shells'
  section): the solid bodies' results as before (`mesh`, cases, reactions
  added up per support over solids, beams and shells). `simulation_results`
  and the solve's answer add `members` (each `name`, `length` and per case
  `load_case`, `max_equivalent`, `max_displacement` and `stations` from
  its start: `at` (mm), `axial`, `shear` (along the section's principal
  axes 1 and 2), `torsion`, `bending` (about axes 1 and 2), `normal_max`,
  `normal_min`, `shear_stress` (the torsion's and both shear forces'
  largest, added), `equivalent` (√(σ² + 3τ²) of them, an upper bound of
  the von Mises stress), `displacement` and `rotation`), `shells` (each
  `name`, `thickness` and per case `max_von_mises_bottom`,
  `max_von_mises_top`, `max_displacement`), per case `beams_and_shells`
  (`max_displacement` of their bodies' surfaces with the point, and
  `max_von_mises`, the members' largest `equivalent` or the shells' largest
  face stress, with its `body` and the body's `tensile_strength`; a shell's
  has no `at`), and `beams_and_shells` (the model's `members`,
  `beam_elements`, `shells`, `shell_elements`, `couplings` and
  `stays_solid`, the bodies that stayed solid with why). A case's own
  `max_displacement`, `max_von_mises`, `min_safety_factor` and
  `min_tensile_factor` are over every body, solid, beam or shell.

| Extends | Fields | Answer |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | also `idealisations` | as before |
| `simulation_results`, `solve_simulation_study` | as before | also `members`, `shells`, `beams_and_shells`, per case `beams_and_shells` |
| `simulation_field` | as before | also the beam and shell bodies' surfaces |

## Simulation: bodies in their occurrences

A study takes each body
where the design places it, not in its component's own coordinates: the
body's shape is moved by its occurrence's placement (nested placements and
a flexible occurrence's joints included, `Document::path_transform`)
before it is meshed, searched for contacts (`find_simulation_contacts`,
automatic contacts) and for bolts (`find_simulation_bolts`, a body bolt's
section found on its shank), so every study input and result is in the
design's coordinates: loads' and supports' axes, remote load points,
bolt sections, probes (`simulation_results` `at`, `simulation_report`
`probes`) and the results views (`simulation_field`, `simulation_mesh`).

## Simulation: BUILD joints, shells and members

BUILD joints, sheet metal shells and member diagrams (after
[beams, shells and mixed models](#simulation-beams-shells-and-mixed-models);
`core/model/src/simulation/structural.rs`,
`core/model/src/document/simulation_joints.rs`, the solver's `structure`
and `structural_results` modules). What changes from that section:

- **Results:** `simulation_results`' `members` add `start`, `end` (the
  member's line) and `axes` (its section's principal axes 1 and 2);
  `beams_and_shells` adds `contacts` (the bonded contacts tied) and
  `joints` (`joint`, `member`, `other`, `connection`: each joint applied).
  The results file's version 8 stores each member's line, axes and the
  range of its body's surface points (a file of an older version is not
  read: the study is solved again).

| Extends | Fields | Answer |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | a shell idealisation's `thickness` may be left out on a sheet metal body | as before |
| `simulation_field` | `quantity` also `axial_force`, `shear_force_1`, `shear_force_2`, `torque`, `bending_moment_1`, `bending_moment_2`; `size` | also `diagrams` |
| `simulation_results`, `solve_simulation_study` | as before | `members` also `start`, `end`, `axes`; `beams_and_shells` also `contacts`, `joints` |
| `simulation_studies` | as before | also `idealised_bodies` |
| `simulation_glyphs` | as before | also `member` glyphs |

## Simulation studies

| Command | Fields | Result |
|---|---|---|
| `add_simulation_study` | `name` (when left out, the next free name of its `kind`: `Static1`, `Modal1`, `Buckling1`, `Thermal1`, `ThermalStress1`, `Nonlinear1`, `Topology1`, `Aircraft1` for `aerodynamics`, `DropTest1` for `drop`; `Thermal2` when `Thermal1` exists), `kind`, `bodies` (uids or names, or `{body, occurrence}`: the body in a placement, [a component placed more than once](#simulation-a-component-placed-repeatedly)), `materials` (`{body, material}`, the body by uid or name), `supports`, `loads`, `load_cases`, `mesh`, `solver`, `contact_tolerance` (each in the file form above) | `name`; undo step `Add Bracket` |
| `edit_simulation_study` | `name`, `new_name`, and any of the parts of `add_simulation_study`: each one given replaces the study's | `name`, and `settings_off` when [bodies taken off](#simulation-bodies-taken-off-a-study) had settings; undo step `Edit Bracket` (none when nothing changes) |
| `delete_simulation_study` | `name` | undo step `Delete Bracket` |
| `copy_simulation_study` | `name`, `new_name` (`<name> Copy`, numbered when taken, when left out) | `name`; the study's type, bodies, settings, materials, supports, loads, contacts and probes, without its mesh and results; undo step `Add Bracket Copy` |
| `solve_simulation_study` | `name`, `cache` (a results folder: current results are taken from it, new ones written to it), `vtk` (a `.vtu` file of one load case: the mesh with the displacement, von Mises, stress and strain averaged at the nodes, the shear strains the tensor's components, half of the engineering ones, the body per cell), `load_case` (the VTK file's; the first when left out) | `study`, `from_cache`, `file` (the results file written), `vtk`, and the results in brief as `simulation_results` gives them; refused in words while the check finds problems |
| `clear_simulation_cache` | `cache` (the folder) | `removed`: the results files removed |

## Thermal simulation studies

Heat conduction and thermal stress (the data in
`core/model/src/simulation/thermal.rs`, the
solver in `mitcad-fea`'s `thermal.rs` and `analysis.rs`). A thermal study is
steady unless it has `over_time`
([below](#thermal-studies-over-time)). Two more `kind`s
of the studies above, with the same commands, queries, results folder and
undo:

- **Results** (`simulation_results`, the solve's answer): `units` adds
  `temperature` (°C), `heat_flux` (W/m²) and `heat` (W); `thermal` (null
  for a static study and a thermal stress study at one temperature) holds
  `min_temperature` and `max_temperature` (each `value`, `at`),
  `max_heat_flux` (`value` W/m², `at`), `heat` (per condition its
  `condition` and the `heat` W flowing into the bodies through it; a fixed
  temperature's is the balance at its nodes, and the heats sum to zero)
  and `iterations` (Newton's, 1 without radiation). A thermal study has no
  `cases`; a thermal stress study's cases are static results whose
  stresses are those of the strain less the thermal strain (the strains
  are the total ones). A probe (`at`) adds `temperature` and `heat_flux`.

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

```json
{"query": "simulation_results", "study": "Bracket", "cache": "results/simulation"}
```

## Simulation: print strength

`simulation_field` shows them as `material_safety`, `layer_safety` and
`print_safety` (no unit). `simulation_results` has `analysis`
`print_strength` and `printed`: `min_material_safety`,
`min_layer_safety` and `min_safety` (each `{value, at, load_case}`),
`mass` (g: each element's volume times its solid share, the shell full
and the rest at the infill density, times the density), the
`build_direction`, the `infill_density` and whether the
pattern has laws of its own (`infill_pattern_calibrated`; else it is
counted as grid), and `coarse_mesh`, true when less than half of the
shell's volume is in elements that lie wholly in it: the deflection and the
stresses beside the shell are then rough. `notes` says in words what the
numbers assume: a short load at room temperature, an infill as stiff and
strong as the literature's laws say, layers as strong as one maker's good
prints, and the coarse mesh.
`simulation_studies` gives a solved study's `printed_results` (the same
minima, `current`). The results cache keeps the printed part (formats
11, 12 and 15).

## Simulation: an optimized infill

**Results.** `simulation_results` has them in `printed.optimised`
(densities in %, shares 0 to 1), and `printed.zoned` says whether the
infill changes by place:

```json
{"wall_loops": 3, "stopped": false, "mean_density": 16.2,
 "zones": [{"density": 10, "share": 0.61}, {"density": 24.1, "share": 0.27},
           {"density": 58.3, "share": 0.12}],
 "budget": 12.4, "mass": 12.4, "compliance": 3.1, "stiffness_gain": 0.18,
 "tried": [{"wall_loops": 2, "outcome": "solved", "chosen": false, "mean_density": 20,
            "mass": 12.4, "compliance": 3.3, "stiffness": 1.11, "iterations": 41,
            "min_material_safety": 2.0, "min_layer_safety": 1.5},
           {"wall_loops": 6, "outcome": "too_heavy", "mass": 13.1}],
 "uniform": {"wall_loops": 2, "density": 20, "mass": 12.4, "compliance": 3.66,
             "min_material_safety": 1.9, "min_layer_safety": 1.6},
 "lower_safety": ["layer"], "notes": ["…"],
 "estimate": {"zones": {"mass": 12.9, "filament_length": 4.2}, "uniform": {"mass": 12.9}}}
```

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

## Simulation: airflow

**Results.** `simulation_results` has `analysis` `airflow` and `airflow`:

- `drag`, `lift`, `side` (N; along the flow, up and to its side), `force` (N)
  and `moment` (N·mm, about `moment_at`) in the design's axes, `axes` (the
  flow's, the side's and up), all means over time;

- `largest_across` (N): the largest force across the flow at a moment of the same
  time. A wake that sheds vortices swings it about a mean that can be zero;

- `drag_coefficient`, `lift_coefficient`, `side_coefficient` on `frontal_area`,
  `reynolds` on `reference_length`, `mach`, `speed`, `density`, `viscosity`;

- `checked`: whether the drag lies where the solver is held to published
  values, within about 10 % (a Reynolds number from 20 to 100 and at most the
  square of `cells_across`) and the cells resolve every body (at least 8 across each, and
  no more than a twentieth of its surface on walls under 5); else `warning`:
  "Not checked at this speed and size. The real drag can be very different.", or
  that the named body is only a few cells thick;

- `spread` (the difference between the drag of the windows that agree, or of
  the last two, over the mean), `settled`, `ended`
  (`settled`, `longest`, `stopped`, `running`), `travel`;

- `shedding_frequency` (Hz) and `strouhal` when the wake sheds vortices;
  `swings` when the force across the flow swings and the solve could not tell
  how often (then a warning says so);

- `history` (`time` in s, `drag`, `side`, `lift`), `cells`, `cell_size`,
  `device`, `seconds`, and `limits`, what every such study leaves out, in words.

## Simulation: pump performance

`solve_simulation_study` and `simulation_results` give `analysis`
`pump` with:

- `best`: `flow` with its range `flow_low` to `flow_high` (m³/h), `head`
  (m), `pressure_rise` (bar), `shaft_power` (W), `efficiency` (%),
  `torque` (N·m) and `specific_speed` (rpm, m³/s and m);

- `npsh`: `low` and `high`, the suction head at which the head has
  dropped by 3 % (m);

- `losses` at the best point: `blade_head`, the head the blades give,
  and what it loses in `impeller_friction`, `incidence`, `mixing`,
  `volute` and `nozzle` (m); `leakage` through the wear ring (m³/h) and
  `disk_friction` with the seals and bearings (W);

- `inlet` and `outlet`: the liquid at a blade's ends, for arrows in the
  view: the point `at` (mm), `blade_speed` and `blade_angle`, and the
  liquid's speed (m/s), angle and vector relative to the blade
  (`relative_speed`, `relative_angle`, `relative`) and seen from the
  casing (`absolute_speed`, `absolute_angle`, `absolute`); vectors in the
  design's axes; and the `slip_factor`;

- `casing`: `from` `assumed` or `given`, and its `throat_area` (mm²);

- `curve`: 31 rows of `flow`, `head`, `shaft_power`, `efficiency`,
  `npsh_low` and `npsh_high` from half to 1.25 times the best flow;

- `impeller`, `rotation_speed`, `density` and `viscosity` as they were
  used, `units`, `warnings` (what makes these numbers less sure: an
  assumed casing, no shroud, a thick liquid, an efficiency that still
  grows at the curve's end) and `limits`, the method's own, in words.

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

## Simulation: air forces in any flight

- `load_factor` is the lift in weights (null without a mass). `strips` are as
  in `simulation_results`; `stall_margin` is the least of theirs, below 0 when
  a part is past its stall, which `warnings` says too.

## Simulation: load cases, forces and reactions

- **Reactions beside the loads:** each case of `simulation_results` (and of the
  solve's answer) has `reactions_sum` and `applied`, the supports' sum and the
  loads' sum, each a `force` (N) and its `moment` about the origin (N·mm). The
  two are equal and opposite. `applied` is what the mesh carries of the loads,
  a rotation's and a gravity's share among them; contact and bolt forces are
  inside the assembly and are left out. A nonlinear study's is the load at the
  step. A mode's shape has neither.

## Thermal studies over time

```json
{"cmd": "add_simulation_study", "name": "Cooling", "kind": "thermal", "bodies": ["Body1"],
 "thermal": [
   {"name": "Air", "bodies": ["F1.b0"], "type": "convection", "coefficient": 25, "ambient": 20},
   {"name": "Coil", "type": "heat_generation", "power": 50000,
    "time_table": [[0, 1], [600, 1], [600, 0]]}],
 "over_time": {"end": 3600, "start": 20}}
{"cmd": "edit_simulation_study", "name": "Cooling", "over_time": false}
{"query": "simulation_results", "study": "Cooling", "time": 600}
{"query": "simulation_field", "study": "Cooling", "quantity": "time_to_reach", "reach": 60}
```

- **Results** (`simulation_results`, the solve's answer): `thermal` is of the
  last time solved, or of the query's `time` (between the solved ones, linear
  between the kept times), with `time` and `over_time`: `end`, `completed`
  (false when it was cancelled on the way), `automatic`, `steps`,
  `first_order_steps`, `step_range`, `factorisations`, the kept `times`, the
  `highest` and the `lowest` temperature of the whole time (`value`, `time`,
  `at`), `stored` (J, what the bodies hold more than at the start), `brought`
  (J by condition, their sum is `stored`) and `probes` (the study's, each with
  its `temperatures` at the kept times, null outside the bodies) and
  `warnings` (typed steps too long, in words). A probe
  (`at`) adds `over_time`, rows of `time` and `temperature`.

## Simulation: fatigue

`solve_simulation_study` and `simulation_results` give `analysis` `fatigue`
with:

- `verdict` in words (`Lasts the 10 000 cycles 3.2 times: a crack starts after
  about 32 000`, `Cracks after about 84 000 cycles, before the 100 000 asked
  for`), and of the body that cracks first (`worst_body`, an index): `life` in
  cycles, in the events' proportions, and `repeats`, how many times it lasts the
  `cycles` asked for (both null without end), `damage` (1: used up) and its
  place `at`;

- `safety_factor`, what the loads can be multiplied by for those cycles (at most
  100): the lowest over every body's surface, with its place `safety_factor_at`
  and its body `safety_factor_body` (an index). The place that cracks first and
  the one whose loads can grow the least are not always the same;

- `bodies`: the same for each with its `name`, `curve` as above,
  `largest_stress` (von Mises, MPa) with its place, `yield_strength`,
  `yield_safety_factor` (the yield strength over that stress: what the loads can
  grow to before the first of them makes the material yield; null without a
  yield strength; `warnings` says when it is the lower one) and `events`: each
  one's `damage` (with its part of the cycles it makes with another), and of
  its own most damaging cycle there the `amplitude` and `mean`, the fully
  reversed stress that does as much (`reversed`; null when the mean stress
  alone breaks the part) and the `life` of it alone; and `together`, the
  cycle two of them make when they take turns (`names`, `amplitude`, `mean`,
  `reversed`), null where it does no more harm than each one's own;

- `source`, `units`, `warnings` (an estimated curve, a stress over the yield
  strength, a life under a thousand cycles, a load that hardly matters, load
  cycles that do more harm in turn than alone) and
  `limits`, the method's own, in words.

The results are kept in the session, not in the results folder: they follow from
the static study's stored results in a moment, and `simulation_results` works
them out again when it finds those (for a study added in this session from its
first solve on). A solve's progress gives the static study's
stages, then `fatigue`.

## Simulation: experimental

- **Answers with results** have `experimental` (`true`) and
  `experimental_notice`, the text for the user: "MitCad Simulate is
  experimental: its results can be wrong. Do not size a real part, wing or
  machine by them alone. Check them by hand or with another program." They are
  the answers of `solve_simulation_study` and `solve_simulation_range`, and of
  the queries `simulation_results`, `simulation_report`,
  `simulation_comparison`, `simulation_range`, `simulation_air_forces`,
  `simulation_flight` and `simulation_flight_modes`. An answer with `solved`
  false has no numbers and neither field.

## Simulation: wood

A study calculates a material as equally stiff in every direction, and a
wood's Young's modulus and thermal expansion are those along its grain. A
study with a body whose material is of the class Wood says so in words:

- **The results:** `material_notes` (an array of texts, empty for none) in
  the answers of `solve_simulation_study` and `simulation_results`, in the
  Results panel and in the report before the numbers. A fatigue study has
  them, those of its static study, among its `warnings`.

## Simulation: strengths and warnings

What a study's stresses are measured against, and what its answers say of
themselves:

- **`warnings`** of `simulation_results` and `solve_simulation_study` is a
  list of sentences, empty when there is nothing to say: the bodies the safety
  factor does not cover; a plastic body stretched past its material's
  `elongation` or past the end of its stress–strain curve, or by more than 2 %
  when it gives neither; a body hotter than
  its material's `max_service_temperature`, or hotter than 100 °C (the
  strengths are those at room temperature). The Results panel and the report
  show them. The report also says at which share of the load a nonlinear study
  stopped.

## Simulation: vibration

`solve_simulation_study` and `simulation_results` give `analysis` `vibration`
and no `cases`; `vibration` holds:

- `verdict` in words (`The stress is the largest at 209 Hz, a natural frequency
  (mode 1): 34 % of the yield strength`), `safety_factor` (the yield strength
  over the largest stress; null without a yield strength), `shaking`, `from`,
  `to`, and `limits`, the method's own, in words;

- `modes`: every mode up to twice the highest frequency, each with its number
  `mode`, `name`, `frequency`, `damping`, `mass_fraction` (the share of the mass
  that a shaking along X, Y and Z moves) and `in_range`;

- `largest_stress` (von Mises, MPa), `largest_displacement` (mm) and
  `largest_acceleration` (g), each with its `value`, `at`, `body`, `frequency`
  and `mode` (null away from a natural frequency);

- `peaks`: where the largest stress of the bodies has a peak over the
  frequencies, with the `mode` and `name` of the mode that moves them the most
  there, `stress`, `displacement` and `acceleration`;

- `curve`: the lists `frequency`, `stress`, `displacement` and `acceleration`,
  the largest of the bodies at each frequency. The points gather around the
  natural frequencies by themselves;

- `bodies`: each one's `name`, largest `stress` with its place `at` and
  `frequency`, `yield_strength` and `safety_factor`;

- of a random shaking, in the place of the last four, `rms` and `three_sigma`
  (three times it, which is passed for 0.3 % of the time): `stress`,
  `displacement` and `acceleration`, each with its `value` and `at`. The bodies'
  `stress` and `safety_factor` are then of three times the RMS.

## Rubber in nonlinear studies

A material's `rubber` gives the law a nonlinear study calculates a body of
rubber or TPU by; with it, or without, a nonlinear study with large
displacements takes contacts that open and slide:

- **Results** (`simulation_results`): each of `nonlinear.steps` has
  `max_stretch` (`value`, `at`, `body`: the largest principal stretch of the
  bodies of rubber); `nonlinear.squeeze` lists each `displacement` support that
  moves its faces with its `direction` and `points` per step: `distance` (mm)
  and `force` (N, how hard it pushes that way), empty when the study has
  changed since; each case has its `contacts` as a static study's. `warnings`
  names a body stretched past its material's curve or `max_stretch`.
  `simulation_field` takes `stretch` (no unit; large displacements only) and
  the contact quantities. The report has the law, the fitted curve over its
  points, the stretch, the contacts and the force over the movement as a
  chart, in either unit system.

## Simulation: drop

**The results** (`solve_simulation_study`, `simulation_results`) have
`"analysis": "drop"` and `drop`:

- `end`, `planned` (the time that would have been solved; the solve ends
  earlier when the impact is over), `automatic`, `touched` (the first moment
  of contact, null for none), `touching_at_end`, `steps`, `shortest_step`,
  `seconds` and `estimated_seconds`;

- `highest_stress`: the highest von Mises stress of the whole time with `value`,
  `at`, `body` and `time`: at each place that of the most stressed element
  around it. A chosen moment shows the mean of those elements, which is lower;

- `bodies`: for each `name`, `mass` (kg), `highest_stress`, `yield_strength`,
  `tensile_strength`, `passes_yield_strength`, `passes_tensile_strength`,
  `plastic_strain`, `yielded_by` (the first moment kept at which it has
  yielded, null for one that has not), `permanent_displacement`,
  `deceleration` (g, of its center of mass), `broken_elements`, and how it was
  calculated (`elastic`, `breaks`, `follows_strain_rate`);

- `largest_displacement`: the largest of the moments kept, `value` (mm) and
  `time`, null when nothing moves;

- `floor_force`, `ball_force` (N): the highest with its `time`, null for none;

- `curves`: `times` with `floor_force`, `ball_force`, `support_force`,
  `decelerations` (by body) and `energies`;

- `energies` at the end (J): `motion`, `elastic`, `plastic`, `wave_damping`,
  `floor`, `friction`, `contact`, `gravity` and `missing`. `energy_error` is the
  largest share that was missing at any time: the solve's check of itself;

- `mass` and `added_mass` (kg); `times`, the moments kept.

The load cases are `Highest stress` (each place's own highest over the time)
and `End`. `simulation_field` and `simulation_results` take `time` (s) for the
nearest kept moment; the field then has `time` and `end`, its deformation drawn
at its true size, and the elements broken by then are gone from the surface.
The quantity `permanent_displacement` is the shape the bodies are left with.
A probe (`at`) has `over_time`: `displacement`, `von_mises` and
`plastic_strain` at each moment kept. `solve_simulation_study` writes the
moment `time` to its `vtk` file. The report has the fall, the bodies, the
energies and the forces over time.

**What the two queries give by the kind of study.** `simulation_results` gives
the load cases' numbers of a static study; flow, propeller, wind turbine, pump, aircraft and
vibration studies give their own numbers instead, a thermal study over time its
probes' curves, and a drop study its forces, decelerations and energies over
time. `simulation_field` colors the bodies by a result; for an airflow study by
the pressure or the air's speed, also in a plane, for a thermal study over time
at a chosen time or by when a temperature is reached, for a vibration study at
a frequency and a phase, and for a drop study at a chosen time or by the shape
it leaves.

## Simulation: what the numbers leave out

`method_notes` (an array of texts, empty for none) in the answers of
`solve_simulation_study` and `simulation_results` says what a study's
supports, bolts and thermal conditions leave out of its numbers, where the
numbers are read: the Results panel and the report show it with
`material_notes`, and a fatigue study has its static study's among its
`warnings`.

## Simulation: cooling

**Results.** `simulation_results` has `analysis` `cooling` and `cooling`:

- `highest` (°C), `thermal_resistance` (K/W: the highest warmth over all the heat
  given), `power`, `to_air`, `radiated` (W), `balance` (heat given over heat made,
  less 1), `change` (between the last two windows, over the warmth), `ambient`;

- `bodies`: `body`, `heated` (`power`, `temperature`, `no`), `highest`, `mean`
  (°C), `power` (W made, or what keeps it at its temperature), `to_air`,
  `radiated`, `to_bodies` (W passed on to bodies it touches), `thermal_resistance`;

- `faces`: `body`, `face` (null when the design changed since), `area` (mm²),
  `mean` (°C), `to_air`, `radiated` (W), `coefficient` and
  `coefficient_with_radiation` (W/(m²·K), over the surrounding air; null where the
  face takes heat from air it is warmer than);

- `fans` and `vents`: `name`, `flow` (m³/h; a fan's the way it blows, a vent's out
  of its face) and `pressure` (Pa). A fan's two numbers are its operating point;

- `checked`, `settled`, `ended`, `travel`, `rayleigh`, `wind`, `reference_speed`,
  `cells`, `cell_size`, `cells_across`, `device`, `seconds`, `history` (`travel`,
  `highest`, `to_air`, `radiated`).

## Simulation: the load steps kept so far

While a nonlinear study is solved, `simulation_results` and
`simulation_field` answer with the load steps it has kept so far when they
are asked for them with `so_far`:

```json
{"query": "simulation_results", "study": "Pull", "so_far": true}
{"query": "simulation_field", "study": "Pull", "quantity": "von_mises", "so_far": true}
```

- **`so_far`** (default false) changes the answer only while a nonlinear study
  is being solved and has kept a load step. Otherwise, and without it, the
  queries answer as ever: from the study's last results, or `solved` false.

- The answer is as a solved study's, with the steps so far as its `cases` and
  `nonlinear.steps`, and has `so_far` itself: `steps`, how many were kept, and
  `load`, the load factor of the last one. `nonlinear.completed` is false and
  `nonlinear.stopped` null.

- `simulation_field` shows the last kept step unless `load_case` names another
  one, and its `so_far` has `shown` too, the load factor of the shown step.

- When the solve ends its results take the steps' place, without `so_far`; a
  solve that is canceled or fails leaves none.

```json
{"solved": true, "so_far": {"steps": 3, "load": 0.3},
 "nonlinear": {"completed": false, "stopped": null, "steps": [{"name": "Step 1", "factor": 0.1}]}}
```

## Simulation: the lightest shape and print

**Results.** `simulation_results` has `lightest` in `topology`, and in
`printed.optimised` for a print; it is null for the other targets:

```json
{"holds": true, "end": "found", "mass": 0.042,
 "safety_factor": 2.04, "material_safety": null, "layer_safety": null,
 "kept_safety_factor": 1.6, "displacement": 0.11,
 "wanted": {"safety_factor": 2, "max_displacement": 0.5},
 "rounds": [{"round": 1, "iterations": 96, "settled": true, "share": 0.23, "even": false,
             "chosen": false, "holds": false, "mass": 0.04, "safety_factor": 1.9, "…": "…"}],
 "buckling": [{"load_case": "Load case 1", "multiplier": 14.2, "no_multiplier_up_to": null,
               "at": [30, 4, 12], "below_wanted": false, "error": null}],
 "messages": [{"id": "end", "level": "success", "text": "the shape holds: …"}]}
```

## Simulation: wind turbine performance

`simulation_results` gives:

- `power` (W, at the rotor's shaft; negative: it has to be driven), `torque`
  (N·m), `thrust` (N, down the wind), `power_coefficient` = P/(½ ρ V³ A),
  `thrust_coefficient` = T/(½ ρ V² A), `tip_speed_ratio` = Ω R/V, `stalled`
  (the share of the blades' length), `tip_mach` and `reynolds`;

- `starting_torque`: of the rotor standing still in this wind (N·m); negative:
  the wind turns it the wrong way;

- `best`: the rotation speed with the most power in this wind, a row as below;
  null when the rotor gives no power. `runaway_speed` (rpm): what it reaches
  when nothing holds it; null when the blade tips reach the method's limit
  first;

- `over_tip_speed_ratio` (this wind, from standing still on; `best` is a row of
  it), `over_wind` (this rotation speed) and `over_wind_at_best` (each wind's
  best rotation speed): rows of `wind_speed`, `rotation_speed`,
  `tip_speed_ratio`, `power`, `torque`, `thrust`, `power_coefficient` and
  `thrust_coefficient`;

- `stations`: rings of a blade with `from`, `to` and `radius` (mm),
  `power_per_length` (W/m of one blade), `thrust_per_length` and
  `drive_per_length` (N/m, down the wind and with the rotation),
  `angle_of_attack`, `reynolds` and `stalled`;

- `wind_speed`, `rotation_speed`, `air`, `blades`, `diameter`, `blade_start`,
  `rotation`, `axis`, `wind_direction`, `notes`, `warnings` and `limits`.

## Simulation: fan performance

`simulation_results` gives:

- `curve`: 25 rows by rising flow, from a tenth of the largest to the one at which
  the pressure ends: `flow` (m³/h), `pressure` (Pa, static, at the outlet over the
  air's own), `total_pressure` (with the energy of the speed through the outlet),
  `shaft_power` (W), `torque` (N·m) and `efficiency` (%, by the static pressure);

- `best`: the row with the highest efficiency; `free_flow` and
  `highest_pressure`: the curve's ends;

- `standing`, null for a blower: the fan blowing into free air with nothing before
  it: `thrust` (N), `flow`, `speed` (of the jet, m/s), `shaft_power`, `torque` and
  `figure_of_merit`;

- `cooling_curve`: rows of flow and pressure as a cooling study's fan takes them
  (below);

- `fan` as above, `rotation_speed`, `air`, `tip_mach`, `units`, `warnings` and
  `limits`.

## Simulation: curves around a section and along a path

- `origin` and `normal` are the plane's, `current` says whether the results are
  of the study as it is, `checked` and `warning` what the numbers are worth, as
  in `simulation_results`.

## Simulation: aircraft loads

- **Each strip's whole force and moment** act near the strip's place on the
  bodies, and their sums are kept on any mesh. In the strips of
  `simulation_results` and `simulation_air_forces` they are `force` (N, at the
  strip's `at`) and `turning` (N·m), both in the design's axes.

`simulation_results` of the strength study has `air_loads`, one for each load:
`load`, `speed`, `angle`, the whole aircraft's `lift` and `drag` (N),
`lift_coefficient`, `drag_coefficient`, `load_factor` (null without a mass), the
`surfaces` whose strips act, the `force` (N) and its `moment` about the design's
origin (N·mm) that act on the study's bodies, and the aircraft study's `warnings`
about this flight and these surfaces. They stand among the results' `warnings`
too, with the load's name before them. The study's notes say what is left out:
the fuselage's own air load, and that the lift stays the same while the wing
bends. Weight is a load of its own (`gravity`).
