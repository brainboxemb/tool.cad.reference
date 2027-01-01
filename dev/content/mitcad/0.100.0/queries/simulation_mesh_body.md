{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_mesh_body",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_mesh_body.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_mesh_body.json)

Simulation: reference meshes and meshing time

## Upstream example (not replay-verified)

```json
{
  "body": "Body1",
  "mesh": {
    "max_size": 5
  },
  "query": "simulation_mesh_body"
}
```

## Native reference text

Simulation: reference meshes and meshing time

| Query | Fields | Result |
|---|---|---|
| `simulation_mesh_body` | also `reference_mesh` (a file path; with it `split_elements`, a number) or `reference_results` (the stored results) | also `seconds`; `reference_results` |

## Simulation: reference meshes and meshing time

The tools of the solver's and the mesher's checks (`core/model/src/simulation/reference_results.rs`,
`tools/mesher-reference/README.md`):

- **The finite element results on the reference meshes** (criterion 2):
  `simulation_mesh_body` takes `reference_mesh` (the path of a stored
  reference mesh, `<name>.mesh.json`: `nodes` in mm and `tets`, each four
  corners and optionally six mid-edge nodes, 0-based) and answers
  `reference_results`: the agreed study solved on that mesh with MitCad's
  solver, its elements split into eight once or twice first (into at most
  `split_elements`, 250 000 when not given) so that its own error stays out of
  the values, beside `body` alone, as the body itself is not meshed then
  (`study`: the held side's `axis`, `side`, `at`, `bed` in N/mm³ and the
  `gravity`; `max_size`, `bounds`, `nodes` and `elements` of the mesh as it
  came, `splits`, `moved`: the share the last split changed the largest
  displacement by, `max_displacement` in mm and
  `points`, each `at`, `displacement` in mm and `von_mises` in MPa), for
  the tool to store as `<name>.results.json`. Given `reference_results`
  (those stored results) instead, it solves the same study on its own mesh
  of the body and answers `reference_results` with `failures` (each value
  off by more than its tolerance, in words; none: within them),
  `max_displacement` and `points` as solved here. The agreed study names no
  faces: a steel body held on an elastic bed where it lies flat on its
  bounding box's lowest side along X, Y or Z, under gravity along the next
  axis, its displacements measured from the held side's own motion; the points lie
  inside the body, an element size from its surface and away from the held
  side. Held to: the displacements within 1 % of the reference's largest,
  the von Mises stresses within 3 % of the reference's at the point (a
  tenth of the points' largest at least). Refused in words: a mesh file
  that cannot be read, no `max_size` with `reference_mesh`, a tet that is
  flat or names no node, a body lying flat on no side of its box, a mesh with
  too many elements to split, one whose largest displacement the splits do not
  settle within the 1 %, stored results without the study's `bed`. A body
  whose box is more than an element size from the reference's is a failure
  ("not the same body or not in the same place").

- **Meshing time:** `simulation_mesh_body`'s `seconds` are the body's
  surface from the kernel and its volume mesh together: what
  `tools/mesher-reference/speed-compare.py` times against the reference
  mesher (criterion 3, on request).

## Simulation: glyphs, probes, sections and mesh sizes

- **`simulation_mesh_body`** `{"query": "simulation_mesh_body", "body":
  "Body1", "mesh": {"max_size": 5}, "reference": {…}}`: one body (by uid or
  name; the design's only body when left out, else refused: `name the body
  to mesh: the design has 2 bodies`) meshed by the analysis mesher in its
  own coordinates with the given sizes (the defaults when left out), for
  its checks alone: `body`, `nodes`, `elements`, `size`, `volume`,
  `body_volume`, `volume_difference`, `node_distance`, `faces` (the body's
  face count), `missing_faces`, `straightened`, `unsnapped` and `quality`
  (`min_dihedral`, `max_dihedral`, `min_radius_ratio`,
  `mean_radius_ratio`, `min_scaled_jacobian`, `min_jacobian_ratio`,
  `slivers`, `radius_ratios` in ten bins). With `reference` (the stored statistics of a reference mesh of the same
  body at the same size, as `tools/mesher-reference/netgen-reference.py`
  writes them) it also answers `reference`: `tool` and `failures`, each
  place this mesh is worse in words (empty: no worse): a face count other
  than the reference's, a face lost where the reference meshed every face,
  a lower worst radius ratio or smallest dihedral angle, a higher largest
  dihedral angle, a lower mean radius ratio, a larger share of elements
  under a radius ratio of 0.3, a volume farther from the body's
  (`core/model/src/simulation/reference.rs`). Nothing changes.

## Simulation: the mesher's diagnosis

`simulation_mesh_body` with `diagnose` (`{"seconds": 120}`) answers the
mesher's diagnosis of the body instead of its checks, for a body whose mesh
has far more elements than a reference mesher's at the same largest size,
or takes long (`core/tetmesh/src/diagnosis.rs`,
`tools/mesher-reference/diagnose.py`):

- `size_field`, read without meshing, with the mesh's own settings:
  `largest`, `floor` (the smallest element; less is asked only on holes and
  inside roundings it is too large for), `grading`,
  `arc_degrees`, `elements_across_walls`; the `surface` (`points`,
  `triangles`, `faces`, `free_form_faces`, and its `sizing` to the field
  before the volume: `given_points`, `given_triangles`, `points`,
  `triangles`, `splits`, `flips`, `rounds`, `passes`, and `stopped`, why
  edges were left longer than the size, or null, `given_needles` and
  `needles`, the triangles with an angle below 5° before and after, and
  the remeshing's `collapses` of short edges and `moves` of points along
  the exact surfaces, and `unrelaxed`, true when the remeshed surface
  crossed itself and the body was sized by splits and flips only, and
  `lifted`, the points on free-form faces put onto their finer reference
  triangulation, and `snapped`, the points put onto their faces' exact
  surfaces and curves after the remeshing) and its
  `constrained` Delaunay tetrahedralisation (`points`, `tets`, `volume`,
  and `refused`: null, or why the sized surface's was refused, `reason`, and
  the face nearest where it stopped, `face`, `name`, `kind`, `radius`, its
  sized `triangles` and `needles`; then the counts, the volume and the
  element counts are those of the kernel's surface before the sizing); the element counts
  (`elements`, `at_least` when counting stopped at 100 million, at 10
  million for a face) of the
  `uniform` field (the largest size everywhere), the whole `field` and each
  of its `sources` alone (`source`: the curvature of the exact surfaces,
  the curvature estimated from the free-form faces' triangles, thin walls,
  local sizes, the body's short edges, thin walls' concave faces; its `samples` below the largest size and its `smallest`);
  and the `driving_faces`, the eight adding the most elements: `face` (its
  index), `name`, `kind`, `radius`, `area`, `samples`, the `smallest` size
  asked and its `source`, and the elements its samples alone `adds`. An
  element count is the volume integral of 6√2 / h³, regular tetrahedra of
  the field's size h. `expected` is about how many elements the mesh will
  have: 0.84 of the whole field's, and what the triangles of the sized surface
  bring over that.

- `run` (left out with `"seconds": 0`): the body meshed as a study meshes
  it, stopped after `seconds` of meshing (none: no limit; the Diagnosis
  stage's own time is not counted, so a body stops where a study's mesh
  of it would): `outcome` ("meshed",
  "stopped at the time limit", or why the mesher refused, in words),
  `refused` (the volume mesher's own words when it refused the
  tetrahedralisation or the quality mesh, naming the count, facet or
  segment a limit was reached at; null otherwise),
  `meshed`, `seconds`, `limit`, the `phases` (each `stage` and its
  `seconds`: Surface, Surface sized to the field, Constrained Delaunay,
  Size field and coarsening, Refinement round 1 to 3, Improvement pass 1
  to 10, Snapping to the geometry, Diagnosis, Elements), the surface's
  `sizing` (as above), `sizing_seconds` (the stage Surface sized to the
  field by its parts: `field`, the size fields read from the surfaces;
  `split`, the splits and flips; `relax`, the remeshing rounds; `check`,
  the volume mesher's check of each sized surface), `constrained_points` and
  `constrained_tets`, and when it meshed, `mesh`: `collapsed`, the
  refinement `rounds` (`interior`, `boundary`, `skipped`, `stopped`),
  `odt_moves`, `improvement_passes`, `improvement_inserted`, `notes`,
  `elements`, the elements by their mean edge over the field's size at
  their centroid (`size_ratios` and, for those on the boundary,
  `boundary_size_ratios`, in the bins of `size_ratio_bins`: under 0.25,
  0.5, 0.75, 1, 1.5 and the rest), the `fine_faces` with the most
  boundary triangles under half the field's size (`face`, `name`,
  `triangles`, `below_half`, `smallest` ratio), and the
  `worst_elements`, the five with the lowest radius ratio, the worst
  first: `radius_ratio`, `quality` (the volume mesher's own measure, see
  `quality` below), `min_dihedral` and `max_dihedral` (degrees),
  `edge_ratio` (the shortest edge over the longest: near 0 for a needle or
  a wedge, not for a flat sliver), `size_ratio` (the mean edge over the
  field's size, or null), `boundary_faces` and `boundary_corners` (how many
  of its faces and corners are on the boundary) and the body's `faces` its
  corners lie on (`face`, `name`, `kind`). Also in `run`:
  `steiner`, the points the constrained Delaunay tetrahedralisation added
  on the sized surface's edges to make them edges of its tetrahedra
  (`total`, on edges `inside` one face and `between` two, and the eight
  `faces` with the most: `face`, `name`, `kind`, `radius`, `inside`,
  `border`), or null when it was not made; and `quality`, the elements'
  worst quality stage by stage in the volume mesher's own measure (the
  smallest sine of an element's dihedral angles, or its weighted scaled
  Jacobian when lower; 1 at best, 0 flat): `constrained` and
  `constrained_radius_ratio` (the tetrahedralisation the refinement starts
  from), `improvement` (after each improvement pass) and `meshed` and
  `meshed_radius_ratio` (the mesh made, its corners on the exact geometry;
  null when it was not made).

| With variants | Fields | Result |
|---|---|---|
| `simulation_mesh_body` | also `diagnose` (`seconds`, `surface`) | `body`, `surface_seconds`, `size_field`, `run`, `surface` |
| `simulation_mesh_body` | also `estimate` (true) | also `estimated_elements` |

## Simulation: the mesher's notes of a mesh

`simulation_mesh_body` also answers `notes`: the analysis mesher's notes
on the body's mesh, in words. A stage that stopped early is one. Another
says the remeshed surface was left out because it crossed itself, so the
surface was sized by splits and flips alone. `cli.mesher_reference`
(`tools/cli/mesher-reference-body.cmake`) prints them, with the volume
difference, node distance, straightened edges, unsnapped nodes and lost
faces, on each body's line and in its `results.tsv`.
