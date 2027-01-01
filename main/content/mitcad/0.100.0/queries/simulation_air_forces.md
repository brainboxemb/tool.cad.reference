{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_air_forces",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_air_forces.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_air_forces.json)

Simulation: air forces in any flight

## Upstream example (not replay-verified)

```json
{
  "angle": 4,
  "controls": {
    "Elevator": -3
  },
  "query": "simulation_air_forces",
  "sideslip": 0,
  "speed": 10,
  "study": "Aircraft1"
}
```

## Native reference text

## Simulation: air forces in any flight

`simulation_air_forces` gives the aircraft of a solved aerodynamics study
("Simulation: aerodynamics of an aircraft") at any speed, angle of
attack, sideslip and deflection of its control surfaces, for numbers and a
picture that follow a slider. It needs no new solve: the study's matrix is kept
in the session, and only the strips are brought to their sections' lift again, a
million multiplications near the solved flight and at most about six million
farther off. Results that came from the results folder work their matrix out
once, with the first query.

```json
{"query": "simulation_air_forces", "study": "Aircraft1", "speed": 10, "angle": 4,
 "sideslip": 0, "controls": {"Elevator": -3}}
→ {"study": "Aircraft1", "speed": 10, "angle": 4, "sideslip": 0,
   "controls": {"Elevator": -3, "Ailerons": 0, "Rudder": 0},
   "coefficients": {"lift": 0.78, "drag": 0.047, "induced_drag": 0.023, "profile_drag": 0.024,
                    "body_drag": 0, "side": 0, "roll": 0, "pitch": 0.02, "yaw": 0},
   "forces": {"lift": 14.2, "drag": 0.86, "side": 0, "roll": 0, "pitch": 0.07, "yaw": 0},
   "lift_to_drag": 16.6, "load_factor": 2.4, "stall_margin": 0.29,
   "strips": [{"surface": "Wing", "at": [57, 0, -795], "stall_margin": 0.6, …}, …],
   "solved": {"speed": 8, "angle": 0.5, "sideslip": 0, "controls": {"Elevator": 0.7, …}},
   "range": {"angle": [-9, 13], "sideslip": [-15, 15], "speed": [1.6, 102], "deflection": [-25, 25]},
   "warnings": []}
```

- `speed` (m/s), `angle` and `sideslip` (degrees, the air from the right
  positive) and `controls`, each surface's deflection by its name (degrees: the
  trailing edge down, ailerons that roll to the right and a rudder that turns
  the nose to the right are positive). What is left out is as in the solved
  flight, `solved`; with nothing given the answer is the stored result.
- `coefficients` are by the wing's area, `roll` and `yaw` also by its span and
  `pitch` by its mean chord; `forces` are in N, their moments about the center
  of gravity in N·m. `side` points to the right, `roll` is to the right,
  `pitch` nose up, `yaw` nose to the right.
- `load_factor` is the lift in weights (null without a mass). `strips` are as
  in `simulation_results`; `stall_margin` is the least of theirs, below 0 when
  a part is past its stall, which `warnings` says too.
- `range` is where the method holds for this aircraft, for a slider's ends:
  `angle` from a little lift downward to just past the highest lift, `speed`
  from a Reynolds number of 20,000 to 0.3 times the speed of sound. Beyond it
  the query is refused in words, as before the solve (`Aircraft1: solve it
  first`) and after a change (`Aircraft1: it changed since it was solved:
  solve it again first`).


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

## Simulation: aircraft loads

- **The flight** is the one the aircraft study was solved in. `speed` (m/s) and
  `angle` (the angle of attack, degrees) take the place of the solved flight's,
  each by itself. A flight outside the range the method holds for is refused as
  `simulation_air_forces` refuses it.

- **Each strip's whole force and moment** act near the strip's place on the
  bodies, and their sums are kept on any mesh. In the strips of
  `simulation_results` and `simulation_air_forces` they are `force` (N, at the
  strip's `at`) and `turning` (N·m), both in the design's axes.
