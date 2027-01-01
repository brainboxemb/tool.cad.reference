{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_check",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_check.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_check.json)

Simulation studies

## Upstream example (not replay-verified)

```json
{
  "query": "simulation_check",
  "study": "Bracket"
}
```

## Native reference text

Simulation studies

| Query | Fields | Result |
|---|---|---|
| `simulation_check` | `study` | `study`, `ready`, `problems` (in words), `notes` (in words, not problems) |

## Topology studies: directions, milling and safety

- **Minimum safety factor as a constraint:** `min_safety_factor` holds the
  design's stresses under the material's yield strength over it during the
  optimisation: the design voxels' von Mises stresses (the solid's scaled
  by the square root of the density, so that a void carries none), their
  P-norm (P = 8) scaled to the largest, as a constraint beside the volume,
  with sensitivities by one more solve per load case, and the method of
  moving asymptotes as the update (`update` `mma`). The voxels kept around
  the supports and loads are left out (their held and loaded points have
  no finite stress). The results give each iteration's largest stress
  (`history[].stress`) and the limit (`stress_limit`); the checked shape's
  `min_safety_factor` says whether the body made of it reaches the
  factor. The volume and the stress are both constraints the method may
  relax (its elastic variables): when the limit cannot be met within the
  volume fraction, the design takes more material than the fraction
  rather than stopping, and the history shows both. A material without a
  yield strength is refused (`a minimum safety
  factor needs the material's yield strength`, in `simulation_check` and
  when solving).

## Simulation: copies, contours and views side by side

- **Directions in a coordinate system:** a support or load takes `frame`:
  `{"coordinate_system": "F12"}` (a Coordinate System feature, placed by its
  component's first placement) or `{"occurrence": "O1/O4"}` (a component's
  axes where the path places it). A force's, a remote load's force and
  moment, a bearing load's force, gravity's acceleration and a
  displacement support's axes are given along its axes, a remote load's
  point in its coordinates; axes picked on the geometry stay the design's.
  The study is turned into the design's axes when it is keyed, solved and
  its glyphs drawn, so moving the coordinate system makes the results out
  of date. Refused: a pressure or a moment about an axis, a fixed,
  frictionless or pin support given one; both or neither of the two; a
  coordinate system that is not there (`load Tip: its coordinate system:
  …`, also among `simulation_check`'s problems when it is deleted later).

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

## Modal and buckling studies

`simulation_check` of a modal study does not ask for supports or loads
unless it is prestressed (`a prestressed study needs supports`); a buckling
study's names them as a static study's does. Its `notes` say of a modal or
buckling study with a frictionless support that the modes that move across
it are not found (half a frame on its symmetry plane does not sway). The results key covers `kind`
and `eigen`.

## Simulation: contacts between bodies

- **A contact** (`contacts` of a study, left out when there are none):
  `name`, `type` (`bonded`, the default: the sides move together; the
  contacts that open and slide: "Simulation: sliding contacts, bolt
  preload"),
  `sides` (the faces of each side by their topological names; each side
  on one body), `automatic` (found by the detection; left out: added by
  hand), `suppressed` (kept as a row, not used in the solve), `tolerance`
  (mm; left out: the study's `contact_tolerance`). Names are unique in the
  study and both sides name faces; a face none of the study's bodies has
  is reported by `simulation_check` (`contact Glue: face F7:bottom is on
  none of the study's bodies`).

## Nonlinear simulation studies

Large displacements and plasticity
(the study's part in `core/model/src/simulation/nonlinear.rs`,
the solver in `mitcad-fea`'s `nonlinear.rs` and `plasticity.rs`). One more
`kind` of the studies above, `nonlinear`, with the same commands, queries,
results folder and undo: supports, loads, load cases, contacts, mesh and
solver as a static study's, and its `nonlinear` part:

- **Check** (`simulation_check`), besides a static study's entities: no
  supports, nothing that loads it (`the study has no loads and no
  prescribed displacement`), a plastic body whose hardening cannot be used
  (`body Body1: plasticity needs a yield strength: the material gives none
  and the study none either`, `body Body1: the tangent modulus of Steel
  must be 0 or more and below its Young's modulus`). A curve, the study's or
  the material's, whose first strain is 50 times the elastic strain of its
  stress or more is solved as it is and noted (`notes`): `body Body1: the
  strains of the stress–strain curve look like percent, as the first one is
  far beyond what its stress gives; give them as fractions (0.002 for
  0.2 %)`. `add_simulation_study`
  and `edit_simulation_study` refuse the settings out of range, a load
  case the study does not have, a plastic body that is not one of the
  study's or is listed twice, one with both a tangent modulus and a curve
  (`Bar: plastic body Body1 takes a tangent modulus or a stress–strain
  curve, not both`), a curve with a yield strength, and a yield strength
  without a tangent modulus.

## Simulation: sliding contacts, bolt preload

- **Contact types** (`type` of a contact row): `bonded` (the sides move
  together, as before), `separating` (the sides may open; while touching
  they do not slide), `frictionless` (they may open and slide freely),
  `friction` (they may open; while touching they stick until the
  tangential traction reaches `friction` times the pressure, Coulomb,
  then slide). A friction contact needs `friction` (not negative); the
  other types keep it unused. The detection (`find_simulation_contacts`,
  `auto_contacts`) finds the touching faces as before; new rows are
  bonded and a row found again keeps its type and coefficient. The
  contact's `tolerance` (the study's `contact_tolerance` when left out) is
  how far apart its faces may lie at the start and still come into
  contact. A contact that opens and slides belongs to a static, thermal
  stress or nonlinear study (`simulation_check` of another kind: `contact
  Seat: a contact that opens and slides belongs to a static, thermal stress
  or nonlinear study; make it bonded or suppress it`); a nonlinear study's
  are described in [Rubber in nonlinear
  studies](#rubber-in-nonlinear-studies).

- **A body touching itself**: a nonlinear study's contact takes
  `itself`, the uid of one of the study's bodies, in place of `sides`:
  `{"name": "Contact1", "type": "frictionless", "itself": "F1.b0"}`. Every
  outer face of the body is on both sides, as the body is when the study is
  solved, so faces that the design gets later count too; the body's every
  placement in the study. `sides` with the same faces twice is the same for a
  part of the body. Refused by the command: `itself` with faces in `sides`
  (`Press: contact Contact1 takes faces or a body that touches itself, not
  both`), a body the study does not have, and the type `bonded`.
  `find_simulation_contacts` neither finds nor changes such a contact.
  `simulation_check`: in a study of another kind `contact Contact1: a body
  touches itself only in a nonlinear study; suppress or delete the contact`,
  and without `large_displacements` `contact Contact1: a body that touches
  itself needs large displacements: turn on Large Displacements in Nonlinear
  Settings, or suppress the contact` (also for the same faces on both sides).
  `max_pressure`, `normal_force` and the areas are the whole contact's, not
  one side's half. Limit: faces that share a node with each other's element are
  never paired, so in a crease that folds shut the surface can pass into itself
  by a part of an element, without a pressure and without a part in
  `max_penetration`; smaller elements there narrow that strip.

- **Bolts** (`bolts` of a study, left out when there are none): `name`,
  `bolt` and its fields, `preload` and its value, `suppressed`.
  `bolt: "body"`: a bolt body of the study (`body`, its uid) and its
  pretension `section` (`origin` on the plane, `direction` along the
  shank); left out, the section is the middle of the body's longest outer
  cylindrical face (its shank), across its axis (a body without one:
  `bolt Bolt1: its body has no round shank to place the pretension section
  on; give the section`). The section must cross the free shank: one
  through nodes a support holds along the shank, or a bonded contact, is
  refused. `bolt: "connector"`: a bolt between two holes with no
  modelled bolt: `ends` (the faces of each end by their topological names).
  A hole's wall stands for the head or the nut over it: the force presses
  the ring of the part's flat face around the hole's outer end that a head
  1.5 diameters across covers, and the bolt reaches from the one ring to
  the other; one hole cut through every part has one name and is given at
  both ends. In a countersink the head presses on the countersink, two
  diameters across at most, and where a hole comes out on a round or
  slanted face on that face under the head; where those are too steep, the
  bolt is refused (`…; pick the face under the head or the nut instead of
  the hole's wall`). A blind hole takes the force on its wall. The
  mesh is finer round the hole's open ends (two elements across the ring), and on
  picked faces no larger than a washer, unless the study gives those faces a
  local size. Other faces are pressed evenly all over, the
  bolt reaching from their middle: `simulation_check` notes flat faces of a
  larger area than a washer three diameters across (`bolt Bolt1 presses
  evenly on a whole face much larger than its head, …; pick its hole's wall
  instead`), and two connectors with an end on the same faces are refused
  (both would act in their middle). Then
  `diameter` (the stressed diameter, mm) and `material` (a material id of
  the design, its Young's modulus needed, in a thermal stress study its
  thermal expansion too; left out: steel, 210000 MPa and 12e-6 per °C,
  whatever the bolted parts are made of). In a thermal stress study a
  connector grows by `α (T − T_ref) L` in every load case, T the mean of its
  two ends, so a joint of one material warmed evenly keeps its preload. The preload: `"preload": "force"` with `force`
  (the bolt's tension after the preload, N) or `"preload": "shortening"`
  with `shortening` (across the section, or of the connector's free
  length, mm). A study with a bolt needs no load: the preload loads it.

## Simulation: plasticity and tensile strength

- **No law:** a plastic body whose study gives no law and whose material
  has no curve is a problem of `simulation_check` (`body Body1: plasticity
  needs a stress–strain curve or a tangent modulus: the material gives no
  stress–strain curve and the study neither`), as is a material curve the
  analysis refuses (`body Body1: the stress–strain curve of Steel must
  have its points past yield in order of growing plastic strain (…)`).

## Topology studies

- **`topology`** (left out when every value is its default):
  `volume_fraction` (above 0 and below 1, default 0.3: the share of the
  design space's volume the result keeps, the kept regions included) or
  `target` `lightest` ("Simulation: the lightest shape and
  print" below), or
  `mass` (kg: the share from the first body's material's density and the
  volume of the design space's voxels, obstacles taken out; refused when it
  is not less than the design space weighs); `voxel_size` (mm; left out: the
  design space's box in about 60 000 voxels, a whole number of them across
  its thinnest side, or across the longer part of it beside a symmetry
  plane; a given size is kept, and a side that is not a whole number of
  voxels is then thicker or thinner on them, see `design_space`; bodies the
  voxels would join though no bonded contact does are refused: `Lower and
  Upper have no bonded contact, but voxels of 1.5 mm would join them into
  one piece: …`); `filter_radius` (mm; left out: 1.5 voxels: the
  thinnest members come out about as thick, some down to half of it: no
  limit on the member size is held); `keep_offset` (mm, 0 or more; left
  out: 0: the voxels the faces of the supports and loads pass through are
  kept, and those within this offset beyond them; a frictionless support's faces, most often a symmetry
  plane's, are not kept), `keep_faces` (more faces kept, by their
  topological names), `keep_bodies` (study bodies kept whole, by uid, or
  `{"body", "occurrence"}` for one placement only),
  `obstacles` (bodies of the design whose volume stays empty, by uid or
  `{"body", "occurrence"}`, each where its occurrence places it; not a
  placement the study analyses; a kept region wins over an obstacle); the
  manufacturing constraints `symmetry` (planes across `x`, `y` or `z` at
  the coordinate `at`, one per axis, cutting the design space),
  `extrusion` (`x`, `y`, `z` or any direction as a vector `[x, y, z]`:
  the result is the same along it), `milling` (`x`, `-x`, … `-z` or a
  vector: the direction a tool moves into the part; every void opens
  towards the tool, so the density only grows along it; with
  `two_sided_milling` the tool also comes from the other side) and
  `overhang` (3D printing: `build`, the build direction by name or as a
  vector, and `angle`, 0° to 90° exclusive, default 45°: the smallest
  angle from the build plate an overhang may have; every voxel rests on
  the voxels of the layer below it within that cone, so built along an axis
  36° to 45° holds 45° and over 45° only vertical walls are made, see
  `overhang` in the results; kept voxels may overhang). Constraints that
  undo each other are problems in `simulation_check` and when solving:
  `symmetry` across an axis the `milling` has a part along (but along the
  axis itself with `two_sided_milling`) or the `build` direction has a part
  along, and `milling` not along the `build` direction;
  `max_iterations` (1 to 2000, default 200), `tolerance` (default 0.01: the largest change of a density at which the
  design is done); `threshold` (above 0 and below 1, default 0.5: the
  density at which the shape's surface lies), `smoothing` (0 to 200,
  default 10 steps), `verify` (default true: the shape checked by a static
  analysis), `min_safety_factor` (a stress constraint during the
  optimisation: the design's stresses held under the
  material's yield strength over it, by the method of moving asymptotes;
  the checked shape's results say whether it holds there; see "Topology
  studies: directions, milling and safety" above).

- **Check** (`simulation_check`), besides a static study's entities and
  the kept faces: no supports, no loads, gravity (`load Weight: a topology
  optimization takes no gravity, as its weight changes with its shape`), a
  displacement other than 0, mesh convergence, bodies of different
  materials, an obstacle that is gone. `add_simulation_study` and
  `edit_simulation_study` refuse values out of range (`Arm: the volume
  fraction must be between 0 and 1`), two symmetry planes across one axis,
  a kept body that is not the study's, an obstacle that is.

## Simulation: a component placed repeatedly

- **Faces, edges and vertices.** They have the same names in every
  placement of a body, so a support, a load or a thermal condition naming
  them applies in each placement (a total force, moment or remote load is
  shared among them; a pressure acts on each). A bolt connector on such a
  body is refused (`bolt Bolt1 names faces of body Bracket, which the study
  has in more than one placement: a connector is one bolt, so model the
  bolts as bodies there`).
  The `simulation_check` query says so in its new `notes`, which do not
  keep the study from being solved: `support Head names faces of body
  Body1, which the study has in 2 placements: it applies in each of
  them` (a load other than a pressure adds `, its total shared among
  them`). It says the same of a name that two of the study's bodies have, as
  the two pieces of a split body both have the cut face's: `load Force1
  names faces that the bodies Body1 and Body2 both have, as pieces of one
  body do: it applies on both of them, its total shared among them`.
  Contacts need no note: a contact ties only the faces that come
  within its tolerance of each other, so each placement's faces are tied
  where they touch (`find_simulation_contacts` finds a row per pair of
  study bodies, each placement on its own). A local mesh size applies in
  each placement too.

The `simulation_check` query answers `notes` (an array of texts, empty
when nothing applies) beside `ready` and `problems`.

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

- **Check** (`simulation_check`): a body that is gone, a material without
  a value the analysis needs (`body Body1: Young's modulus not given for
  Steel`; the density when the study has gravity), a face, edge or vertex
  none of the study's bodies has (`support Wall: face F9:top is on none of
  the study's bodies`), a study without supports or loads. A study is
  solved only when its check finds nothing.

## Thermal simulation studies

Heat conduction and thermal stress (the data in
`core/model/src/simulation/thermal.rs`, the
solver in `mitcad-fea`'s `thermal.rs` and `analysis.rs`). A thermal study is
steady unless it has `over_time`
([below](#thermal-studies-over-time)). Two more `kind`s
of the studies above, with the same commands, queries, results folder and
undo:

- **Check** (`simulation_check`), besides the faces, edges and vertices
  the conditions name: a thermal study's body without a conductivity
  (`body Body1: thermal conductivity not given for Steel`), a study
  without conditions or without a fixed temperature, convection or
  radiation (then its temperature is not determined); a thermal stress
  study's body without its elastic values or its expansion, its
  temperatures' study gone or of another kind (`there is no thermal study
  Heat to take the temperatures from`), that study's conditions on faces
  this study's bodies do not have (`the temperatures' study Heat: Hot:
  face F9:top is on none of the study's bodies`), a study without
  supports. `add_simulation_study` and `edit_simulation_study` refuse a
  `temperatures.study` that names no thermal study, thermal conditions on
  another kind, supports or loads on a thermal study, and a thermal stress
  study without `temperatures` (`uniform` or `study`, not both).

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

## Simulation: load cases, forces and reactions

- **A load in no case** is a `note` of `simulation_check`, and so is a case
  without loads: neither keeps the study from being solved.

  The direction is worked out on the design as it is, so it turns with the
  design and the results are then out of date. Geometry that is gone is a
  problem of `simulation_check`; adding or changing the load itself is refused
  then. A load with `direction` takes no `frame`, except a `remote` load, whose
  point and moment are given in it. A load without `direction` is written and
  read as before.

## Simulation: supports, point masses and liquids

- **Refusals** of an area or a liquid come when a load is given or changed.
  When the design leaves one later (its sketch moved off the face, its
  surface tilted), `simulation_check` lists it as a problem, and the study
  can still be edited.

## Simulation: fatigue

**The S-N curve** of a body is its material's own (`sn_curve` with
`endurance_limit`, [app-and-agents.md](app-and-agents.md#material-properties)).
A steel without one (a metal with the density and Young's modulus of steels)
gets one estimated from its tensile strength, `estimated` true, with a warning
in the results. Any other material without a curve is refused in words by
`simulation_check`, and so is a plastic. The `simulation_fatigue_curve` query
gives the curves before any solve; with `fatigue` it tries values without
keeping them:

```json
{"query": "simulation_fatigue_curve", "study": "Fatigue1"}
→ {"study": "Fatigue1", "source": "Static1", "load_cases": ["Service", "Braking"],
   "bodies": [{"name": "Arm", "curve": {"material": "Steel", "estimated": true,
     "specimen": [[1, 400], [1000, 360], [1000000, 200]],
     "part": [[1, 400], [1000, 360], [1000000, 121]],
     "specimen_limit": 200, "part_limit": 121,
     "factors": {"finish": 0.83, "size": 0.9, "loading": 1, "reliability": 0.81, "notch": 1}}}],
   "units": {"stress": "MPa", "life": "cycles"}}
```

## Simulation: wood

A study calculates a material as equally stiff in every direction, and a
wood's Young's modulus and thermal expansion are those along its grain. A
study with a body whose material is of the class Wood says so in words:

- **Check:** a note among `simulation_check`'s `notes`: "wood (Shelf) is
  calculated as stiff in every direction as along its grain, but across the
  grain it is 6 to 20 times softer"; a thermal stress study has a second one
  on the expansion. A note does not keep the study from being solved.

## Simulation: axes that follow the design

A `pin` support and a `moment`, `bearing` or `rotation` load take
`axis_reference`, the geometry their axis is taken from:

- Geometry that is gone is a problem of `simulation_check` (`load Spin: its
  axis: ...`); adding or changing the axis itself is refused then. An item
  without an axis takes none.

- **An axis that is numbers only** stays where it was typed, as before. The
  `notes` of `simulation_check` say so of a rotation, and of a pin or a
  bearing load on cylindrical faces when its axis is that of none of them
  (more than 0.01 mm off).

## Simulation studies in copies and moves

A change that a study cannot take (its new names would not make a study)
leaves the study as it was, and `simulation_check` says what is gone. The results are of the names the study had, so
after such a change the study is out of date and is solved again.

## Simulation: vibration

In `edit_simulation_study` the whole object replaces the study's; a renamed load
keeps its phase. Another kind refuses it (`only a vibration study takes a
shaking`). `simulation_check` tells what is missing: supports, a load that
swings, and loads that do not swing (gravity, rotation, a liquid, a propeller's
load). Its `notes` name the loads that are not used while the supports shake.

## Simulation: drop

**Materials.** Every body needs its density. A body yields along its material's
`stress_strain_curve` and breaks at its `elongation`; a material without a
curve is calculated as elastic, one without an elongation as never breaking,
and the effect of the speed of straining is left out unless `rate` gives it.
`simulation_check` says each of these in its `notes`, and
`simulation_studies` has them as `drop_bodies` (`name`, `law`: `elastic`,
`bilinear` or `curve`, `from_material`, `breaking_strain`,
`breaking_from_material`, `rate`, and `problem` when the law cannot be used).

## Simulation: nearly incompressible materials

A static, thermal stress, nonlinear, vibration or drop study with a body
whose material has a Poisson's ratio of 0.45 or more has a note in Check
(`simulation_check`'s `notes`) and in the results' `material_notes`: its
principal stresses and stress components are not reliable. At four elements
to a quarter turn the largest principal stress reads 5 % too high at 0.45,
33 % at 0.49 and 71 % at 0.495, and with a rubber's ratio of 0.4995 and more
many times too high. The von Mises stress (within 1 %) and the displacements
(within 0.2 %) are reliable. A linear study's rubber has the note beside the
one that its stiffness is that of a small stretch: the one is about the size
of the strain, the other about which stresses to read. A beam or a shell has
no such note, and neither has a nonlinear study's rubber. Code:
`core/model/src/simulation/incompressible.rs`. Tests: its own and
`simulation_wood_tests`.

## Simulation: cooling

**Check** (`simulation_check`) names a body without a conductivity, a fan's or
vent's face that is on none of the study's bodies, a study that nothing heats,
and a wind too fast.

## Simulation: bodies taken off a study

A body the study has in several placements keeps what names the body alone until
the last placement goes; a kept body, a bolt, an aircraft's part or a heat that
names a placement goes with that placement, and its row has the `occurrence`. A
heat's placement is the one `bodies` names: a heat with an `occurrence` also goes
when `bodies` then gives its body without one. Supports, loads, contacts on faces, sizes on
faces, edges and vertices, and a cooling study's fans and vents stay, and
`simulation_check` says what they no longer find.

## Linked wings

**What follows a change.** The results are `current: false` after a change of
the wing, its structure and control surfaces, a part's material or the
placement, and current again when it is undone. `simulation_surfaces`,
`simulation_flight` and `simulation_flight_modes` always have the wing as it is;
solving again brings the results after it. A link to a wing that is deleted
stays in the study, and `simulation_check` names it (`Wing: the wing it is
linked to is gone`); a suppressed or failed one is told too. A surface that has
a Wing Structure's parts as its `bodies` cannot be read off them: the message
says to link it.

## Simulation: aircraft loads

- **It follows the aircraft study.** That study is calculated first when it is
  not current, and its key is a part of this study's: a change of it puts the
  results out of date. A rename is followed; a study that is gone is told by
  `simulation_check` (`load Level: there is no aircraft study Aircraft1`).
