{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "solve_simulation_study",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/solve_simulation_study.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/solve_simulation_study.json)

Simulation studies

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/solve_simulation_study.json)

## Native command JSON Schema

Solves a simulation study once its check finds nothing (simulation\_check): each body meshed by the analysis mesher (quadratic tetrahedra; a body that cannot be meshed is named with the reason), then solved by MitCad's solver for every load case. Result: study, from\_cache, file, vtk, report, and the results in brief as simulation\_results gives them (the mesh with each body's checks, the solver, per load case the largest displacement and von Mises stress, the lowest safety factor and the reactions). An external flow study (kind airflow) is not meshed: the fluid around its bodies is solved in cells until the drag settles, minutes on a GPU, and its result has the airflow part. Nor is a cooling study: its air is solved in cells until the temperatures settle, minutes to hours, and its result has the cooling part. Its reference: model\_reference \{"command": "solve\_simulation\_study"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "solve_simulation_study" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The study |  |
| ` cache ` | ` string ` | No | A results folder: current results are taken from it and new ones written to it (writes files) |  |
| ` gpu ` | ` boolean ` | No | Whether the solver may run on the GPU (a large model or an external flow, a GPU that computes); false: the CPU only | default: ` true ` |
| ` load_case ` | ` string ` | No | The VTK file's load case; the first when left out |  |
| ` report ` | ` string ` | No | An HTML file to write the study's report to: its set-up, mesh and results in millimeters, newtons and megapascals (writes a file) |  |
| ` time ` | ` number ` | No | The VTK file's time (s) in a thermal study over time (the last one solved when left out) or in a drop test (the highest stress of the whole time when left out) |  |
| ` vtk ` | ` string ` | No | A .vtu file to write a load case's results to (writes a file); an external flow or cooling study's .vtm file, its boxes of cells and its surface beside it |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "solve_simulation_study",
    "name": "Bracket"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Solves a simulation study once its check finds nothing (simulation_check): each body meshed by the analysis mesher (quadratic tetrahedra; a body that cannot be meshed is named with the reason), then solved by MitCad's solver for every load case. Result: study, from_cache, file, vtk, report, and the results in brief as simulation_results gives them (the mesh with each body's checks, the solver, per load case the largest displacement and von Mises stress, the lowest safety factor and the reactions). An external flow study (kind airflow) is not meshed: the fluid around its bodies is solved in cells until the drag settles, minutes on a GPU, and its result has the airflow part. Nor is a cooling study: its air is solved in cells until the temperatures settle, minutes to hours, and its result has the cooling part. Its reference: model_reference {\"command\": \"solve_simulation_study\"}.",
  "examples": [
    {
      "cmd": "solve_simulation_study",
      "name": "Bracket"
    }
  ],
  "properties": {
    "cache": {
      "description": "A results folder: current results are taken from it and new ones written to it (writes files)",
      "type": "string"
    },
    "cmd": {
      "const": "solve_simulation_study"
    },
    "gpu": {
      "default": true,
      "description": "Whether the solver may run on the GPU (a large model or an external flow, a GPU that computes); false: the CPU only",
      "type": "boolean"
    },
    "load_case": {
      "description": "The VTK file's load case; the first when left out",
      "type": "string"
    },
    "name": {
      "description": "The study",
      "type": "string"
    },
    "report": {
      "description": "An HTML file to write the study's report to: its set-up, mesh and results in millimeters, newtons and megapascals (writes a file)",
      "type": "string"
    },
    "time": {
      "description": "The VTK file's time (s) in a thermal study over time (the last one solved when left out) or in a drop test (the highest stress of the whole time when left out)",
      "type": "number"
    },
    "vtk": {
      "description": "A .vtu file to write a load case's results to (writes a file); an external flow or cooling study's .vtm file, its boxes of cells and its surface beside it",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "solve_simulation_study",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Simulation studies

| Command | Fields | Result |
|---|---|---|
| `solve_simulation_study` | `name`, `cache` (a results folder: current results are taken from it, new ones written to it), `vtk` (a `.vtu` file of one load case: the mesh with the displacement, von Mises, stress and strain averaged at the nodes, the shear strains the tensor's components, half of the engineering ones, the body per cell), `load_case` (the VTK file's; the first when left out) | `study`, `from_cache`, `file` (the results file written), `vtk`, and the results in brief as `simulation_results` gives them; refused in words while the check finds problems |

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

## Simulation studies: mesh convergence and the mortar tie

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

## Simulation studies: contacts that open and slide, bolt preload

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

## Simulation studies: plasticity from the material, tensile strength, plastic bodies

- **Tensile strength with the results:** `simulation_results` and
  `solve_simulation_study` answer per case (not for a modal or buckling
  study's mode shapes, whose stresses are relative) `max_von_mises`'s
  `tensile_strength` (MPa: that of the material of the body the largest
  von Mises stress is in; null when it gives none) and
  `min_tensile_factor` (`value` and `at`: the lowest tensile strength over
  the averaged von Mises stress, over the bodies whose material gives a
  tensile strength, as `min_safety_factor` is the yield strength's; null
  when none does).

## Simulation studies: Show Mesh, markers and the report

- **`solve_simulation_study` with `report`** writes the report of the
  results it answers (metric) to that HTML file after the solve and
  answers `report`; `mitcad-cli simulate <design> <study> --report
  <file.html>` does it headless.

| Extends | Fields | Result |
|---|---|---|
| `solve_simulation_study` | also `report` (an HTML file) | also `report`: the file written |

## Simulation studies: beams, shells and mixed models

| Extends | Fields | Answer |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | also `idealisations` | as before |
| `simulation_results`, `solve_simulation_study` | as before | also `members`, `shells`, `beams_and_shells`, per case `beams_and_shells` |
| `simulation_field` | as before | also the beam and shell bodies' surfaces |

## Simulation studies: the GPU

| Extends | Fields | Result |
|---|---|---|
| `solve_simulation_study` | also `gpu` (default true; false: the iterative solver stays on the CPU; the app passes Preferences' *Use the GPU for large simulations*) | as before; a GPU that stops while solving refuses the solve in words (`the GPU stopped while solving: turn off the GPU for simulation in Preferences to solve on the CPU`); a model that fits neither in the GPU's memory nor, solved on the CPU in its place, in the computer's is refused too (`the model fits neither in the GPU's memory nor in the computer's free memory; a larger Element Size in Mesh Settings needs less`) |

## Simulation studies: BUILD joints, sheet metal shells and member diagrams

BUILD joints, sheet metal shells and member diagrams (after
[beams, shells and mixed models](#simulation-studies-beams-shells-and-mixed-models);
`core/model/src/simulation/structural.rs`,
`core/model/src/document/simulation_joints.rs`, the solver's `structure`
and `structural_results` modules). What changes from that section:

| Extends | Fields | Answer |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | a shell idealisation's `thickness` may be left out on a sheet metal body | as before |
| `simulation_field` | `quantity` also `axial_force`, `shear_force_1`, `shear_force_2`, `torque`, `bending_moment_1`, `bending_moment_2`; `size` | also `diagrams` |
| `simulation_results`, `solve_simulation_study` | as before | `members` also `start`, `end`, `axes`; `beams_and_shells` also `contacts`, `joints` |
| `simulation_studies` | as before | also `idealised_bodies` |
| `simulation_glyphs` | as before | also `member` glyphs |

## Simulation studies

Structural analysis of the design's bodies (the data in
`core/model/src/simulation`, the commands in `document/simulation.rs` and
`api/simulation.rs`, the solver in the crate `mitcad-fea`). A study is
definition state, not a timeline feature: saved in the design file
(`simulation`, `{"studies": [...]}`, left out when there are none),
changed by undoable commands that recompute nothing. Its supports and loads
name faces, edges and vertices by their topological names, so they follow
the model; a name none of its bodies has any more stays and is reported by
`simulation_check`. Values are in millimetres, newtons, megapascals and
mm/s². Results are never saved in the design: they are kept in the session
and, when the solve names one, in a results folder (a project's
`.mitcad/cache/simulation`), each file named by the key of its inputs (a
fingerprint of the study, the bodies' shape versions, the materials'
values and the sources of the analysis mesher and the solver the build was
made of): a changed input or a changed mesher or solver gives another key,
so results of other inputs are
out of date (`current: false`) and never shown as current. What is not solved
is not in the key: the study's name, its probes, contacts and bolts that are
`suppressed`, whether the others are `automatic`, and the name of a thermal or
propeller study that it takes temperatures or loads from (that study's own key
counts). So a renamed study finds its results in the folder, and
`solve_simulation_study` of a copy takes them (`from_cache: true`). Results
that an earlier version of MitCad kept with another mesher, solver or form of
the key are not looked for: such a study is out of date once and is solved
again. Tests:
`core.model` (`core/model/src/simulation/tests.rs`), `core.fea`,
`tools/cli/tests/simulation_study.json`,
`tools/cli/tests/opened-design/simulation_study_reopened.json`,
`cli.simulate_refuses_without_mesher`.

## Simulation studies: results read from the results folder

`simulation_results` takes `cache` (a results folder, as
`solve_simulation_study` takes it): when the session has no current
results of the study, current ones the folder holds are read and kept in
the session, as Solve takes them, without solving; with neither the
answer is `solved: false` as before, and so it is for a study added in this
session [before its first solve](#simulation-studies-whose-results-they-are).
A study's eye in the Browser reads
a design's results this way after the design is opened again. With
`cache` the query reads files (file IO, as
`simulation_cache`).

## Simulation studies: an optimized infill

```json
{"cmd": "edit_simulation_study", "name": "PrintStrength1",
 "infill": {"target": 20, "levels": 3, "floor": 10, "cap": 70,
            "member_size": 0.9, "wall_loops": [2, 4]}}
{"cmd": "solve_simulation_study", "name": "PrintStrength1"}
{"cmd": "use_simulation_infill", "name": "PrintStrength1"}
```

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

## Simulation studies: airflow

**Solving.** `solve_simulation_study` as for the other kinds, without
`load_case`. `gpu` false keeps it on the CPU. The first 30 body lengths of the
flow's travel are dropped, then the force is averaged over windows of 10; the
solve ends when two windows agree within 1 %, at the latest after 60 lengths, or
90 when the wake swings too slowly to tell how often or still grows.
Stopping it keeps what there is once the flow has travelled 5 lengths; the
study is then solved again on the next Solve. While a prepared solve runs, the
queries below answer with the flow so far (`ended` `running`), and its progress
has `airflow`: `travel` (body lengths), `seconds_left` (at most) and `drag`.
`vtk` names a `.vtm` file; every box of cells (`.vti`) and the bodies' surface
(`.vtp`) are written beside it and listed in `vtk_files`. The results folder
keeps `<key>.airflow` files, which `simulation_cache` and
`clear_simulation_cache` count and remove with the others.

## Simulation studies: pump performance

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

## Simulation studies: load cases, forces by geometry, reactions and the mesh before the solve

- **Generate Mesh:** `mesh_simulation_study` meshes the study's bodies without
  solving. It needs no support and no load. The mesh is the session's, and
  `solve_simulation_study` uses it body by body as long as the body's shape, its
  place and the study's mesh sizes on it stay as they are; a load, a support or
  a material changes no mesh, except a load's `area`, which the mesh is finer
  on. A study without a mesh (a propeller's, a pump's,
  an airflow's, an aircraft's) is refused. Beams and shells are divided by the
  solve and are listed in `idealised`.

## Thermal studies over time

- **VTK file:** `solve_simulation_study` takes `time` for it, and
  `mitcad-cli simulate … --vtk <file> --time <seconds>`.

## Simulation studies: fatigue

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

## Simulation studies: experimental

- **Answers with results** have `experimental` (`true`) and
  `experimental_notice`, the text for the user: "MitCad Simulate is
  experimental: its results can be wrong. Do not size a real part, wing or
  machine by them alone. Check them by hand or with another program." They are
  the answers of `solve_simulation_study` and `solve_simulation_range`, and of
  the queries `simulation_results`, `simulation_report`,
  `simulation_comparison`, `simulation_range`, `simulation_air_forces`,
  `simulation_flight` and `simulation_flight_modes`. An answer with `solved`
  false has no numbers and neither field.

## Simulation studies: wood

A study calculates a material as equally stiff in every direction, and a
wood's Young's modulus and thermal expansion are those along its grain. A
study with a body whose material is of the class Wood says so in words:

- **The results:** `material_notes` (an array of texts, empty for none) in
  the answers of `solve_simulation_study` and `simulation_results`, in the
  Results panel and in the report before the numbers. A fatigue study has
  them, those of its static study, among its `warnings`.

## Simulation studies: strengths, warnings and values inside the bodies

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

## Simulation studies: vibration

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

## Simulation studies: drop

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

## Simulation studies: what the numbers leave out

`method_notes` (an array of texts, empty for none) in the answers of
`solve_simulation_study` and `simulation_results` says what a study's
supports, bolts and thermal conditions leave out of its numbers, where the
numbers are read: the Results panel and the report show it with
`material_notes`, and a fatigue study has its static study's among its
`warnings`.

## Simulation studies: cooling

**Solving.** `solve_simulation_study` without `load_case`; `gpu` false keeps it
on the CPU. It ends when the temperatures have settled (the last two changes under
0.5 % of the warmth, what may still come under 1 %, the heat given within 1 % of
the heat made), at the latest after the air has had time to pass the bodies 160
times. Stopped, it keeps what there is once the air has passed 8 times, and
nothing before that; a stop while the cells are laid out ends it there. A
prepared solve's progress has `cooling`: `travel`, `seconds_left` (at most) and
`highest` (°C so far). `vtk` names a `.vtm` file; the cells' boxes and the
surface, with `temperature`, are written beside it. The results folder keeps
`<key>.cooling` files. The key follows the study's values, the bodies' shapes and
places, and what they conduct and radiate.

## Simulation studies: whose results they are

The session keeps results by the study they were solved for, not by its
name: the results of every kind of study, the load steps of a nonlinear
study while it is solved, the mesh of `mesh_simulation_study` and
the range of `solve_simulation_range`. `simulation_studies` gives each study's
`identity`, a whole number:

- A study added or copied in this session is `solved: false` before its first
  solve, also with `cache` and results of the same inputs in the folder:
  `solve_simulation_study` with `cache` takes those (`from_cache: true`). The
  studies of an opened design read theirs with `cache` as above.
