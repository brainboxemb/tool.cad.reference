{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_field",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_field.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_field.json)

Simulation studies

## Upstream example (not replay-verified)

```json
{
  "load_case": "Service",
  "quantity": "von_mises",
  "query": "simulation_field",
  "scale": 0,
  "study": "Bracket"
}
```

## Native reference text

Simulation studies

| Query | Fields | Result |
|---|---|---|
| `simulation_field` | `study`, `load_case` (the first when left out), `quantity` (`displacement` by default, `displacement_x`, `displacement_y`, `displacement_z`, `von_mises`, `max_principal`, `min_principal`, `tresca`), `scale` (the deformed shape's displacement scale; 0: undeformed; left out: the largest displacement a twentieth of the mesh's size) | `solved`, `current`, `load_case`, `quantity`, `unit` (`mm` or `MPa`), `scale`, `min`, `max`, and the outside of the mesh as `points` (x, y, z after each other), `values` (one per point, stresses averaged at the nodes) and `triangles` (three point indices each, counter-clockwise from outside): the results view's colour contours |

## Simulation: copies, contours and views side by side

- **More contours:** `simulation_field`'s `quantity` also takes
  `stress_xx`, `stress_yy`, `stress_zz`, `stress_xy`, `stress_yz`,
  `stress_zx` (MPa), `mid_principal` (MPa), `strain_xx` … `strain_zx`
  (no unit; the shear ones engineering shear strains γ, twice the
  tensor's), `equivalent_strain` (√(⅔ e′ᵢⱼ e′ᵢⱼ), no unit) and
  `safety_factor` (each node's body's yield strength over its averaged
  von Mises stress, at most 100, no unit, and `or_more` says so: that value
  stands for itself and everything over it, as 10 does in a print's
  `print_safety`, `material_safety` and `layer_safety`; `null` in `values` and at a probe
  on a body whose material gives no yield strength, which `min` and `max`
  leave out; refused for mode shapes and when
  no body's material gives a yield strength). Strains and the safety
  factor are refused in words on results with beams and shells, which keep
  stresses only. Probes read them as the field does.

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

- **Markers:** `simulation_field` also answers `min_at` and `max_at`, the
  places of the lowest and the highest value among its points as they are
  drawn (moved by the scale; null without points): the results view marks
  them.

| Extends | Fields | Result |
|---|---|---|
| `simulation_field` | as before | also `min_at`, `max_at` |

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

- **Field:** `simulation_field` adds the beam and shell bodies' own
  surfaces: each point moved with the member (or nearest shell node) as a
  rigid section, `scale` times; a beam's stress the axial and bending
  stress at the point with its section's largest shear stress (the
  torsion's and both shear forces'; exact on a twisted round bar, elsewhere
  not less than the stress there), a shell's the stress of
  its top or bottom face (their mean on a thin edge). The displacement
  quantities and every stress quantity work.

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

## Simulation: glyphs, probes, sections and mesh sizes

- **`simulation_field`** takes `probes` (a list as above; the study's when
  left out) and answers `probes`: each one's `name`, `at`, the `body` it
  lies in (null outside the bodies), its `value` of the shown quantity
  there (interpolated in its element: a displacement's size or component,
  a stress or a strain between the averages at the element's nodes, which
  the colors show too, a plastic strain, a temperature
  or heat flux in W/m²; null outside the bodies and for contact results)
  and `drawn`, where the view shows it (moved by its displacement times
  the field's scale).

- **Sections:** `simulation_field` takes `section`: `{"normal": [x, y,
  z]}` with either `"origin": [x, y, z]` (mm) or `"share": s` (0 to 1:
  where the plane lies across the drawn bodies along the normal; 0.5 when
  neither is given). The side the normal points to is taken away: the
  outside's triangles behind the plane are kept, those it crosses clipped
  to it, and the cut face is added where the plane crosses the elements
  (each tet10 split into its eight linear sub-tetrahedra, the values
  interpolated linearly), all at the places the shape is drawn. The
  answer's `section` gives `origin`, the unit `normal` and `cut_triangles`
  (the last triangles of `triangles` are the cut face); `min`, `max`,
  `min_at` and `max_at` are the section's. Refused in words: a zero normal
  (`the section needs a direction across it (its normal)`), a share
  outside 0 to 1, both an origin and a share, and contact results
  (`a section shows displacements, stresses, plastic strain and
  temperatures, not contact results`). `section` is null without one.

## Simulation: BUILD joints, shells and members

BUILD joints, sheet metal shells and member diagrams (after
[beams, shells and mixed models](#simulation-beams-shells-and-mixed-models);
`core/model/src/simulation/structural.rs`,
`core/model/src/document/simulation_joints.rs`, the solver's `structure`
and `structural_results` modules). What changes from that section:

- **Member diagrams:** `simulation_field` takes the quantities
  `axial_force`, `shear_force_1`, `shear_force_2`, `torque` (N) and
  `bending_moment_1`, `bending_moment_2` (N·mm), along the section's
  principal axes 1 and 2, and `size` (mm: how far the largest value
  stands off its member; a tenth of the box around the members' lines when
  left out). The answer is the usual one, undeformed (`scale` 0): the
  member bodies' surfaces valued as their member is where they lie along
  it, and each member's diagram as a band of triangles standing on its
  line (a shear force along its own axis, a bending moment along the axis
  it bends the member towards, the axial force and the torque along axis
  1), its points valued as their stations; plus `diagrams`, each `name`,
  `base` and `outline` (the line's and the diagram's points, x, y, z after
  each other, one per station) and `values`. Refused in words: a study
  without beams ("Simulation1 has no beams, so it has no member
  diagrams") and a section ("a member's diagram has no section: show a
  displacement or a stress to cut the results").

| Extends | Fields | Answer |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | a shell idealisation's `thickness` may be left out on a sheet metal body | as before |
| `simulation_field` | `quantity` also `axial_force`, `shear_force_1`, `shear_force_2`, `torque`, `bending_moment_1`, `bending_moment_2`; `size` | also `diagrams` |
| `simulation_results`, `solve_simulation_study` | as before | `members` also `start`, `end`, `axes`; `beams_and_shells` also `contacts`, `joints` |
| `simulation_studies` | as before | also `idealised_bodies` |
| `simulation_glyphs` | as before | also `member` glyphs |

## Thermal simulation studies

Heat conduction and thermal stress (the data in
`core/model/src/simulation/thermal.rs`, the
solver in `mitcad-fea`'s `thermal.rs` and `analysis.rs`). A thermal study is
steady unless it has `over_time`
([below](#thermal-studies-over-time)). Two more `kind`s
of the studies above, with the same commands, queries, results folder and
undo:

- **Field** (`simulation_field`): `quantity` `temperature` (°C, the
  default of a thermal study), `heat_flux` (its size, W/m², averaged at
  the nodes), `heat_flux_x`, `heat_flux_y`, `heat_flux_z`; undeformed,
  `load_case` null. A study without temperatures refuses them in words.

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

`simulation_field` shows the zones as `infill_zones` and the density
before the levels as `infill_density`, in %; both answers list the
`zones`. The report adds an Optimized infill part, and the results cache
keeps it all (format 12).

## Simulation: propeller performance

`simulation_field` colors the bodies by `thrust_per_length` (the default) or
`angle_of_attack`, 0 in the hub. `simulation_studies` gives a solved study's
`propeller_results` (`thrust`, `torque`, `power`, `current`). The results
folder keeps them in `<key>.propeller.json`, counted and cleared with the
other results; the key follows the shapes, their places and the operating
point, not the study's name or the materials.

## Simulation: airflow

**Pictures.** `simulation_field` takes the quantities `pressure` (Pa, the
default), `pressure_coefficient` and `air_speed` (m/s): the bodies' surface,
each point valued by the flow one cell off it (`unresolved` counts the points in
gaps the cells do not see, valued by those around them). `section` adds a plane
through the flow after the surface, from the triangle `section.from_triangle`
on. `probes` lie in the fluid. `moment` is `mean` (the default) or `last`, the
solve's last moment.

## Simulation: pump performance

`simulation_studies` gives a solved study's `pump_results` (`flow`,
`head`, `shaft_power`, `efficiency`, `current`). `simulation_report`
holds the settings, the best point, the impeller, the losses, the curves
and the limits. A pump study has no load cases, no VTK file, no
`simulation_field` and nothing to probe; each is refused in words. The
results folder keeps its results as `<key>.pump.json`; the key follows
the `pump` object and the bodies' shapes and places, not the study's
name or materials.

## Simulation: aerodynamics of an aircraft

`simulation_field` colors the wing, the tail and the fin by `stall_margin`
(the default), `section_lift` or `lift_per_span`, with `load_case` `flight`
(the default) or `stall`; the bodies without a value are apart in `plain`
(`points`, `triangles`). A surface with `mirror` has both halves here, the
one that is not modelled as the other's mirror image. Its `along` gives three numbers for each point: the
places in the results' `strips` of the two strips it lies between and the
share of the way from the first to the second, so that the strips of
`simulation_air_forces` color the same points in another flight. `simulation_studies` gives a solved study's
`aerodynamics_results` (`stall_speed`, `lift_to_drag`, `stability_margin`,
`current`). The results folder keeps them in `<key>.aero.json`, counted and
cleared with the other results; the key follows the shapes, their places,
their densities and the study's values, not its name.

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

- **Field** (`simulation_field`): `time` for a temperature or a heat flux (the
  last one when left out), given back as `time` with the study's `end`. The quantity `time_to_reach`
  with `reach` (°C) is the time (s) each place first has that temperature,
  from below or above; `not_reached` counts the nodes that never do, which
  are valued with the last time.

## Simulation: fatigue

With `at`, `probe` has `life`, `damage`, `fatigue_safety_factor` and
`equivalent_alternating_stress` at the surface nearest to the point.
`simulation_field` colors the bodies by the same four quantities (`life` when
left out), undeformed, with `scale_type` (`logarithmic` for the life), `or_more`
(the value that stands for everything over it: 1e9 cycles, a factor of 100, for
the equivalent alternating stress the tensile strength where the mean stress
alone breaks a place, else null) and `worst_at`, where the first crack starts. Only the surface is calculated: a
section and iso-surfaces are refused, as are a load case, a VTK file and
`simulation_mesh`. `simulation_studies` gives a solved study's
`fatigue_results` (`verdict`, `life`, `repeats`, `damage`, `safety_factor`,
`estimated`, `current`). `simulation_report` holds the settings, the load
cycles, the verdict, each body's curve with its factors, what each load cycle
does and the limits.

## Simulation: strengths and warnings

What a study's stresses are measured against, and what its answers say of
themselves:

- **`hidden`** of `simulation_field`: `min` and `max` are those of what is
  drawn, the bodies' surface or a section's rest. `hidden` gives the lowest and
  the highest value of all nodes where they lie beyond them, each `{"value":
  70, "at": [x, y, z], "body": "Block"}`, else null. A safety factor has only
  its lowest, a stress, a strain, a displacement and a heat flux only their
  highest, a temperature and a signed component both; an infill's density and
  `time_to_reach` neither. A contact quantity has no `hidden` (null).

## Simulation: vibration

`simulation_field` takes `quantity`, `frequency` (Hz; that of the largest stress
when left out), `phase` (degrees; that of the largest movement when left out)
and `motion`:

| Shaking | `quantity` |
|---|---|
| `loads`, `supports` | over the whole range `largest_stress` (the default), `stress_frequency`, `largest_displacement`, `largest_acceleration`; at `frequency` `stress`, `displacement`, `acceleration` |
| `random` | `rms_stress`, `three_sigma_stress` (the default), `rms_displacement`, `three_sigma_displacement`, `rms_acceleration`, `three_sigma_acceleration`; the bodies are drawn undeformed |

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

## Simulation: what is drawn over results

- **Over the results**: `simulation_field` takes three more, each answered
  only when asked for:

  ```json
  {"query": "simulation_field", "study": "Bracket", "quantity": "von_mises",
   "mesh_edges": true, "grid": 10, "glyphs": true}
  ```

Code: `core/model/src/simulation/glyph_places.rs`,
`core/fea/src/surface_lines.rs`, `simulation_overlays.rs`. Tests: the
modules' own, and `cli.simulation_glyphs_sections`.

## Simulation: cooling

**Pictures.** `simulation_field` takes `temperature` (°C, the default),
`air_speed` and `pressure`; `section` adds a plane, for the temperature through
the bodies too. `simulation_flow_lines` gives each line's `temperatures` beside
its `speeds`. Both show the mean of the last window; `moment` `last` is refused.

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

## Simulation: wind turbine performance

`simulation_field` colors the bodies by `power_per_length` (the default) or
`angle_of_attack`. `simulation_studies` gives a solved study's
`wind_turbine_results` (`power`, `torque`, `thrust`, `current`). The results
folder keeps them in `<key>.wind-turbine.json`.

## Simulation: fan performance

There is no `simulation_field`. `simulation_studies` gives a solved study's
`fan_results` (`flow`, `pressure`, `shaft_power`, `efficiency`, `free_flow`,
`thrust`, `current`). The results folder keeps them in `<key>.fan.json`.

## Simulation: curves around a section and along a path

`simulation_section_curve` `{study, section, moment}` gives the pressure
coefficient around each body that a plane cuts, of an external flow study.
`section` is the plane as `simulation_field` takes it (`normal` with `share` or
`origin`), `moment` is `mean` (the default) or `last`.

- `quantity`, `load_case` (also a mode or a load step), `time`, `reach` and
  `so_far` are what `simulation_field` takes for the study; of an external flow
  `quantity` is `pressure` (the default) or `air_speed`, with `moment` `mean` (the
  default) or `last`, and a load case is refused.

- `points` and `distance` are of the bodies at rest. `drawn` has the same places
  on the shape as `simulation_field` draws it at this `scale` (its own when left
  out); null for an external flow.

**Studies with results in their bodies** (static, nonlinear, thermal, thermal
stress, modal, buckling, topology, print strength, drop): each value is the one a
probe of `simulation_field` has at that place, with its sign. An edge reads the
body it was picked on, also where another one touches it; a sketch curve reads
whichever body it runs through. Null outside the bodies, where a body has no such
value (a safety factor without a yield strength), and everywhere for
`contact_pressure`, `contact_gap`, `contact_sliding` and a member's diagram, which
are not values inside a body.

## Simulation: averaged, unaveraged and one element's nodes

A solve keeps each element's own stress and strain at its ten nodes. Several
elements meet at a node, and there they disagree by as much as the mesh is too
coarse for the stress. `simulation_field` and `simulation_path_curve` take
`averaging`:

- `averaged` (the default): at each node the mean of the tensors of the body's
  elements there, from which the shown quantity is worked out.

- `unaveraged`: each element's own. In `points` an element has a vertex of its
  own at each of its nodes, so that `values` may jump from one triangle to the
  next. `min`, `max`, `min_at`, `max_at`, `hidden`, `probes`, `iso` and the
  `section`'s cut face are of the same values. `hidden` also tells of a value that
  only an element inside has at a node of the outside. A probe reads the element
  it lies in.
