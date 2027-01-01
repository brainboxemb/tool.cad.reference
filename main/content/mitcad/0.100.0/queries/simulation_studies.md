{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_studies",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_studies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_studies.json)

Simulation studies

## Upstream example (not replay-verified)

```json
{
  "query": "simulation_studies"
}
```

## Native reference text

Simulation studies

| Query | Fields | Result |
|---|---|---|
| `simulation_studies` | | each study in its file form, with `body_names`; a study this version of MitCad cannot open has only `name`, `identity`, `available` (false) and `why` (in words): it stays in the design as it is, and `delete_simulation_study` alone takes it |

## Simulation: plasticity and tensile strength

- **`simulation_studies`** answers per nonlinear study with plastic bodies
  also `plastic_bodies`, the Browser's rows under the study: per plastic
  body (in the order of `plastic`; one the study does not have is left
  out) its `body`, `name`, `law` (`bilinear`, `curve`, or `none` when
  neither the study nor the material gives one), `from_material` (the
  material's curve, or a bilinear law's yield strength) and, when the law
  cannot be used, `problem` in words (the texts above, without the body's
  name).

## Simulation: a component placed repeatedly

- **Names.** A body the study has in more than one placement is named
  with its placement wherever the study names it in words: the
  `simulation_studies` query's `body_names` (`Body1 in Screw:2`), the
  check's problems, the results' bodies (the probe's `body`, the mesh's
  bodies), the report, and the refusals of a solve, `find_simulation_contacts`
  and `find_simulation_bolts`.

## Simulation: BUILD joints, shells and members

BUILD joints, sheet metal shells and member diagrams (after
[beams, shells and mixed models](#simulation-beams-shells-and-mixed-models);
`core/model/src/simulation/structural.rs`,
`core/model/src/document/simulation_joints.rs`, the solver's `structure`
and `structural_results` modules). What changes from that section:

- **`simulation_studies`** adds `idealised_bodies` to a study with
  idealisations: each idealisation with the body's `name`, `sheet_metal`
  (its shell takes the sheet metal model) and `joints` (`joint`, `other`
  (the other body's name), `connection`), for the Browser's rows.

| Extends | Fields | Answer |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | a shell idealisation's `thickness` may be left out on a sheet metal body | as before |
| `simulation_field` | `quantity` also `axial_force`, `shear_force_1`, `shear_force_2`, `torque`, `bending_moment_1`, `bending_moment_2`; `size` | also `diagrams` |
| `simulation_results`, `solve_simulation_study` | as before | `members` also `start`, `end`, `axes`; `beams_and_shells` also `contacts`, `joints` |
| `simulation_studies` | as before | also `idealised_bodies` |
| `simulation_glyphs` | as before | also `member` glyphs |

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

## Simulation: propeller performance

`simulation_field` colors the bodies by `thrust_per_length` (the default) or
`angle_of_attack`, 0 in the hub. `simulation_studies` gives a solved study's
`propeller_results` (`thrust`, `torque`, `power`, `current`). The results
folder keeps them in `<key>.propeller.json`, counted and cleared with the
other results; the key follows the shapes, their places and the operating
point, not the study's name or the materials.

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

## Simulation: vibration

`simulation_studies` gives a solved study's `vibration_results` (`verdict`,
`safety_factor`, `random`, `current`). `simulation_report` holds what shakes the
bodies, the damping, the largest values, the peaks, the modes, the probes and
the limits. The results are kept in the results folder like a static study's.
Cancel Solve works in every stage.

## Simulation: drop

**Materials.** Every body needs its density. A body yields along its material's
`stress_strain_curve` and breaks at its `elongation`; a material without a
curve is calculated as elastic, one without an elongation as never breaking,
and the effect of the speed of straining is left out unless `rate` gives it.
`simulation_check` says each of these in its `notes`, and
`simulation_studies` has them as `drop_bodies` (`name`, `law`: `elastic`,
`bilinear` or `curve`, `from_material`, `breaking_strain`,
`breaking_from_material`, `rate`, and `problem` when the law cannot be used).

## Simulation: whose results they are

The session keeps results by the study they were solved for, not by its
name: the results of every kind of study, the load steps of a nonlinear
study while it is solved, the mesh of `mesh_simulation_study` and
the range of `solve_simulation_range`. `simulation_studies` gives each study's
`identity`, a whole number:

- It is given when the study is added, copied or read from a file, stays
  through `edit_simulation_study` (`new_name` too), `undo` and `redo`, and is
  given to no other study of the session. No file has it: a design opened
  again has other numbers.

- A study added under a deleted study's name has another `identity` and none
  of the deleted one's results; `undo` brings those back with their study. A
  solve that ends after its study was deleted leaves its results to that one.

- A study added or copied in this session is `solved: false` before its first
  solve, also with `cache` and results of the same inputs in the folder:
  `solve_simulation_study` with `cache` takes those (`from_cache: true`). The
  studies of an opened design read theirs with `cache` as above.

## Simulation: wind turbine performance

`simulation_field` colors the bodies by `power_per_length` (the default) or
`angle_of_attack`. `simulation_studies` gives a solved study's
`wind_turbine_results` (`power`, `torque`, `thrust`, `current`). The results
folder keeps them in `<key>.wind-turbine.json`.

## Simulation: fan performance

There is no `simulation_field`. `simulation_studies` gives a solved study's
`fan_results` (`flow`, `pressure`, `shaft_power`, `efficiency`, `free_flow`,
`thrust`, `current`). The results folder keeps them in `<key>.fan.json`.
