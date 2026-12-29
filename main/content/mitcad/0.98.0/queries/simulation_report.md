{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "simulation_report",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/simulation_report.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/simulation_report.json)

Simulation studies: Show Mesh, markers and the report

## Native reference text

Simulation studies: Show Mesh, markers and the report

| Query | Fields | Result |
|---|---|---|
| `simulation_report` | `study`, `units` (`metric` or `inch`), `probes` (points, mm), `pictures` (`{title, src}`) | `study`, `solved`, `current`, `title`, `html` |

## Simulation studies: the report's chosen views and a re-solve

The report (`core/model-api/src/simulation_report.rs`;
the app's side in `app/COMMANDS-2.md`, "The Simulate workspace: the report's
views"):

- **Pictures of the views chosen:** `simulation_report`'s `pictures` are the
  views the caller chose for the report, in their order (the app's Add View
  to Report: the result shown, its deformation scale, the camera and the
  section planes as the view shows them), or the current view when none was
  chosen. Each picture takes `legend` (optional): its legend in words, the
  shown range with its unit, the bands and the deformation's scale, written
  under its caption. More than one picture are numbered (`Picture 2:
  Displacement, Service`). `values` (optional) is a table under the picture,
  a row each, in the caller's words: `[{"name": "Highest", "value":
  "61.8 MPa"}]`.

- **A re-solve after a change:** a solved study
  whose design changes keeps its results readable with `current` false in
  `simulation_results`, `simulation_mesh` and `simulation_report`; the
  supports and loads on faces the change keeps stay on them, and
  `simulation_check` names the ones whose faces are gone. Solved again (no
  file in between), the results are the changed design's and current again.

| Extends | Fields | Result |
|---|---|---|
| `simulation_report` | `pictures`: also `legend` (text) and `values` (`{name, value}`, texts) per picture | as before |

## Simulation studies: Show Mesh, markers and the report

```json
{"query": "simulation_report", "study": "Bracket", "units": "inch",
 "probes": [[50, 5, 5]], "pictures": [{"title": "Von Mises stress", "src": "data:image/png;base64,..."}]}
```

- **The report** (`simulation_report`): one HTML page with its style
  inside (`html`) and its `title` (`Bracket: simulation report`): the
  analysis and the units; the set-up (each body's material with its
  Young's modulus, Poisson's ratio, yield strength, density, a thermal
  study's conductivity and expansion and the values' source, `not given`
  for a value the material lacks; the supports, loads and thermal
  conditions with their type, what they are applied to as counts — `2
  faces`, `every body` for gravity, never the entities' names — and their
  values with units; a thermal stress study's temperatures and strain-free
  temperature; the bodies counted as beams and shells, with the thickness;
  the bolts with their preload; a nonlinear study's displacements (large or
  small) and plastic bodies with their law; a print strength study's print
  settings with where each comes from; the load cases with their factors and
  the one a modal, buckling or nonlinear study is of; the contacts with their
  friction or conductance and the contact tolerance; the mesh and solver settings with the local sizes
  and the mesh convergence); with results the mesh (nodes, elements, the
  solver's unknowns, per body its element size, volume against the body's,
  node distance, dihedral angles, radius ratios, slivers and faces left
  out), the results (per load case the largest displacement and von Mises
  stress with their places, the lowest safety factor and each support's
  reaction force and moment; a modal or buckling study's modes with their
  frequencies or load multipliers; a thermal study's temperatures, heat
  flux and heat per condition; a nonlinear study's steps), the mesh
  convergence history, the `probes` (points in mm: per load case the
  displacement's size and the von Mises stress there, or `outside the
  bodies`) and the `pictures` (each `title` and `src`, an image URL the
  caller gives: a data URL, or a name its viewer resolves) at the end.
  `units`: `metric` (mm, N, MPa, N·mm, mm/s², g/cm³; the default) or
  `inch` (in, lbf, psi, lbf·in, in/s², lb/in³); temperatures in °C and the
  heat results in the model's units in both; a thermal condition's flux,
  heat generation and coefficient in BTU, h, ft and °F in an inch report, as
  its panel takes them. A study without results in
  the session gets its set-up alone and says it has not been solved; one
  whose results are of another design says they are out of date.

## Simulation studies: bodies where their occurrences place them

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

## Simulation studies: pump performance

`simulation_studies` gives a solved study's `pump_results` (`flow`,
`head`, `shaft_power`, `efficiency`, `current`). `simulation_report`
holds the settings, the best point, the impeller, the losses, the curves
and the limits. A pump study has no load cases, no VTK file, no
`simulation_field` and nothing to probe; each is refused in words. The
results folder keeps its results as `<key>.pump.json`; the key follows
the `pump` object and the bodies' shapes and places, not the study's
name or materials.

## Simulation studies: fatigue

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

## Simulation studies: vibration

`simulation_studies` gives a solved study's `vibration_results` (`verdict`,
`safety_factor`, `random`, `current`). `simulation_report` holds what shakes the
bodies, the damping, the largest values, the peaks, the modes, the probes and
the limits. The results are kept in the results folder like a static study's.
Cancel Solve works in every stage.
