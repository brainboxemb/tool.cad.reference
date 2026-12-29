{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "simulation_mesh",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/simulation_mesh.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/simulation_mesh.json)

Simulation studies: Show Mesh, markers and the report

## Upstream example (not replay-verified)

```json
{
  "query": "simulation_mesh",
  "study": "Bracket",
  "worst": 10
}
```

## Native reference text

Simulation studies: Show Mesh, markers and the report

| Query | Fields | Result |
|---|---|---|
| `simulation_mesh` | `study`, `worst` (how many of the worst elements, 10 when left out, at most 100) | `study`, `solved`, `current`, `quantity` (`element_quality`), `unit`, `scale` (0), `min`, `max`, `points`, `values`, `triangles`, `edges`, `worst`, `mesh` |

## Simulation studies: the solving device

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

## Simulation studies: copies, contours, iso-surfaces, views side by side and coordinate systems

- **Meshing time:** the mesh information's bodies give `seconds` (each
  body's meshing, a converging study's last meshing), in
  `simulation_results`' and `simulation_mesh`'s `mesh.bodies`, Show Mesh's
  note and the report's mesh table ("Meshing time").

## Simulation studies: the report's chosen views and a re-solve

The report (`core/model-api/src/simulation_report.rs`;
the app's side in `app/COMMANDS-2.md`, "The Simulate workspace: the report's
views"):

- **A re-solve after a change:** a solved study
  whose design changes keeps its results readable with `current` false in
  `simulation_results`, `simulation_mesh` and `simulation_report`; the
  supports and loads on faces the change keeps stay on them, and
  `simulation_check` names the ones whose faces are gone. Solved again (no
  file in between), the results are the changed design's and current again.

## Simulation studies: Show Mesh, markers and the report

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

## Simulation studies: load cases, forces by geometry, reactions and the mesh before the solve

- **`simulation_mesh`** answers that mesh, with `meshed` true, `solved` false and
  no `solver`, when the study has no current results; else its results' mesh,
  `meshed` and `solved` true. With `"brief": true` it answers what the mesh is
  without its surface, edges and worst elements.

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
