{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_glyphs",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_glyphs.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_glyphs.json)

Simulation: what is drawn over results

## Native reference text

## Simulation: what is drawn over results

- **Places of the glyphs** (`simulation_glyphs`): the places on a support's or
  a load's faces are spread evenly by area, four to twelve on its faces in each
  body together, a larger face more of them and a small one at least one. A load's
  arrows each stand for an equal piece of the face, so a rectangle has them in
  rows; a held face has its symbols at its corners (where its border turns by
  more than 30 degrees) and at its middle first, then between them. Of more
  than 16 held faces each has its middle alone, and of more than 48 faces the
  largest 48 have places.
- **A support or a load that is not in the study yet**: `simulation_glyphs`
  takes `support` or `load`, one of either in its file form, and draws it as if the
  study had it, its arrows as long as its value makes them among the study's
  others. `replaces` names the support or load it stands in for; left out, it
  is one more. Nothing changes. Refused: both at once, and a `replaces` the
  study does not have.

  ```json
  {"query": "simulation_glyphs", "study": "Bracket", "replaces": "Force1",
   "load": {"name": "Force1", "faces": ["F1:top"], "type": "force", "force": [0, 0, -400]}}
  ```

- **Over the results**: `simulation_field` takes three more, each answered
  only when asked for:

| Field | Takes | Answers |
|---|---|---|
| `mesh_edges` | true: the edges of the solid elements' outside faces | `mesh_edges`, two vertex numbers a line |
| `grid` | a size in mm, above zero: lines where the planes x, y and z = every whole multiple of it cross the undeformed bodies' surfaces | `grid`, two vertex numbers a line |
| `glyphs` | true: the study's supports and loads (of the load case shown), where the drawn shape has their places | `glyphs`, as `simulation_glyphs` gives them |

  The lines' own vertices come after the surface's in `points` and `values`, in the same
  order at every `scale`, so that a view that moves the vertices moves the
  lines. `min` and `max` stay those of the surface. Behind a `section` the lines
  are cut with the bodies, and the cut face has none. A result `beside` has
  its own lines and glyphs. A place more than 2 % of the bodies' box off the
  mesh (a remote load's point) stays where it is. A grid of more than 600
  planes is refused: "the grid size is too small for these bodies: give a
  larger one". Diagrams of members have no `mesh_edges`, and their `grid` is on
  the bodies. Flow studies (propeller, wind turbine, pump, airflow, aerodynamics) take none of
  the three and leave them out. Where a drop study's elements broke, the lines
  are on the surface that is left.

  ```json
  {"query": "simulation_field", "study": "Bracket", "quantity": "von_mises",
   "mesh_edges": true, "grid": 10, "glyphs": true}
  ```

Code: `core/model/src/simulation/glyph_places.rs`,
`core/fea/src/surface_lines.rs`, `simulation_overlays.rs`. Tests: the
modules' own, and `cli.simulation_glyphs_sections`.


## Simulation: glyphs, probes, sections and mesh sizes

- **`simulation_glyphs`** `{"query": "simulation_glyphs", "study": "Bracket"}`:
  where a study's supports, loads and contacts are drawn on its bodies,
  each body triangulated where its occurrence places it. Answers `study`
  and `glyphs`: the supports, then the loads, then each contact's two
  sides (a suppressed contact has none), each with `kind` (`support`,
  `load` or `contact`), `name`, `type` (as the file names it: `fixed`,
  `pressure`, `bonded`, …), a contact side's `side` (0 or 1), its faces'
  `triangles` (nine numbers each), its edges' `segments` (six each: the
  triangulation's sides between the edge's two faces), its vertices'
  `points` (three each), a support's `anchors` (up to twelve per face and
  body, spread by the faces' area:
  `at` on the surface and the outward unit `normal`) and a load's `arrows`
  (`at`, the tip on the body; unit `direction`; `length` in mm; `double`
  for a moment). A force or bearing load points along its force, a
  pressure along its faces' normals pushing in (out for a negative one), a
  moment is one double arrow on its axis beside the middle of what it
  names, gravity one arrow at each body's middle, a remote load one at its
  point (and a double one for its moment). Arrows are scaled to their
  load's value among the study's loads of the same kind (forces, pressures,
  moments, gravity): the largest is 12 % of the bodies' box diagonal, none
  shorter than 35 % of that. Nothing changes.
  Only the bodies that a support, a load or a contact names are
  triangulated: of the others the box counts, for the
  diagonal and gravity's middles, and a study that names nothing answers
  at once. A body's triangulation is kept while its shape and its place
  stay, whatever else changes. In a job a cancel ends the query at once
  while the triangulation goes on for the next one
  (`Kernel::continued_triangle_mesh_faces`), and one that runs for the
  kernel's time limit (300 s) is given up: the body has no glyphs then, as
  one that cannot be triangulated.

## Simulation: BUILD joints, shells and members

BUILD joints, sheet metal shells and member diagrams (after
[beams, shells and mixed models](#simulation-beams-shells-and-mixed-models);
`core/model/src/simulation/structural.rs`,
`core/model/src/document/simulation_joints.rs`, the solver's `structure`
and `structural_results` modules). What changes from that section:

- **`simulation_glyphs`** adds a glyph of kind `member` per beam (`type`
  `beam`: its line) and per shell (`type` `shell`: the edges of its
  mid-surface) in `segments`.

| Extends | Fields | Answer |
|---|---|---|
| `add_simulation_study`, `edit_simulation_study` | a shell idealisation's `thickness` may be left out on a sheet metal body | as before |
| `simulation_field` | `quantity` also `axial_force`, `shear_force_1`, `shear_force_2`, `torque`, `bending_moment_1`, `bending_moment_2`; `size` | also `diagrams` |
| `simulation_results`, `solve_simulation_study` | as before | `members` also `start`, `end`, `axes`; `beams_and_shells` also `contacts`, `joints` |
| `simulation_studies` | as before | also `idealised_bodies` |
| `simulation_glyphs` | as before | also `member` glyphs |

## Simulation: supports, point masses and liquids

- **`simulation_glyphs`**: a glyph the view hatches has `hatched` true (a
  pressure's faces, a load's area: its `triangles` are the area's own). A
  point mass has its center in `points`, lines to the faces that carry it in
  `segments`, and an arrow for its weight when the study has gravity.
