{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "gravity",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/gravity.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/gravity.json)

Gravity \> Gravity commands and query

## Native reference text

Gravity > Gravity commands and query

| Query | Fields | Result |
|---|---|---|
| `gravity` | | `direction` (null without one), `source` (null for a direction given as a vector), `source_direction` (what the source gives at the marker; null without a source or when it cannot be resolved there), `hanging` (the uid of the Flex item that hangs, null when none does) |

### Gravity > The direction of gravity

Stored in the design file (`gravity`, left out without one) and undone
as any change: a unit vector in the design's coordinates and what it was
taken from.

- Recompute reads the vector only: what it was taken from may change
  later without the design changing; the `gravity` query says what that
  gives at the marker (`source_direction`), and `gravity.set` with it
  again takes it.

### Gravity > Gravity commands and query

| Command | Fields | Result |
|---|---|---|
| `gravity.set` | `direction` [x, y, z] (any length, finite and not zero), or `geometry` (a [reference](core.md#references-to-geometry): a planar face, a plane or an axis) with `occurrence` (optional, the path it was picked at, from the root) and `reverse` (default false) | the `gravity` query's answer; undo step `Set Gravity`. Refused: both or neither of `direction` and `geometry` (`gravity.set takes a direction or a geometry`), `occurrence` or `reverse` with a `direction` (`occurrence and reverse go with a geometry, not a direction`), a zero or not finite vector (`the direction of gravity must be a finite vector that is not zero`) |
| `gravity.clear` | | the same; undo step `Clear Gravity` |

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

## Simulation studies

- **Loads** (`name`, the entities, `type`): `force` (`force` [N]: the total,
  over faces by area, edges by length or vertices equally, one kind),
  `pressure` (faces, MPa, positive pushing in), `moment` (faces, `axis`,
  `moment` N·mm), `gravity` (no entities, `acceleration` mm/s², default
  `[0, 0, -9806.65]`), `remote` (faces, `point`, `force`, `moment`: carried
  onto the faces by a distributing coupling), `bearing` (faces, `axis`,
  `force` perpendicular to it: a cosine pressure over the loaded half, on a
  part of a bore turned so that it adds up to the force alone; a part that
  cannot carry it is refused).

## Simulation: supports, point masses and liquids

- **`point_mass`** (a load; faces only): `mass` (kg) at `point` (mm, in the
  design or in its `frame`, a coordinate system), carried onto the faces as
  a `remote` load is; `inertia` (kg·mm² about the three axes through the
  point, left out: none). Every `gravity` and `rotation` load pulls it, and
  it counts in a modal study's mass. It adds no stiffness. It belongs to
  every load case: a load case that lists it is refused. As a study's only
  load it is a problem of the check; with other loads but no gravity and no
  rotation, a note.

- **`liquid`** of a `pressure`: `density` (g/cm³, default 1) and either
  `surface` (a planar face or a plane, with `occurrence` when its component
  is placed more than once) or `height` (mm above the design's origin,
  against gravity). The liquid's pressure is ρ g times the depth below the
  surface, nothing above it; `pressure` (MPa) is that of the gas on it in a
  closed tank and acts on the whole faces, above the surface too. Gravity is the study's first `gravity` load's, standard gravity
  along -Z without one. A surface that is not square to gravity is refused. Other gravity loads and
  the load cases' factors for gravity do not change the liquid, which is a
  note.

## Simulation: drop

**The results** (`solve_simulation_study`, `simulation_results`) have
`"analysis": "drop"` and `drop`:

- `energies` at the end (J): `motion`, `elastic`, `plastic`, `wave_damping`,
  `floor`, `friction`, `contact`, `gravity` and `missing`. `energy_error` is the
  largest share that was missing at any time: the solve's check of itself;

## Simulation: aircraft loads

`simulation_results` of the strength study has `air_loads`, one for each load:
`load`, `speed`, `angle`, the whole aircraft's `lift` and `drag` (N),
`lift_coefficient`, `drag_coefficient`, `load_factor` (null without a mass), the
`surfaces` whose strips act, the `force` (N) and its `moment` about the design's
origin (N·mm) that act on the study's bodies, and the aircraft study's `warnings`
about this flight and these surfaces. They stand among the results' `warnings`
too, with the load's name before them. The study's notes say what is left out:
the fuselage's own air load, and that the lift stays the same while the wing
bends. Weight is a load of its own (`gravity`).
