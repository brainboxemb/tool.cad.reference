{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_flight",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_flight.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_flight.json)

Simulation: test flight

## Upstream example (not replay-verified)

```json
{
  "controls": [
    {
      "elevator": 0,
      "t": 0
    },
    {
      "elevator": 0.3,
      "t": 2
    },
    {
      "elevator": 0,
      "t": 3
    }
  ],
  "every": 0.5,
  "query": "simulation_flight",
  "seconds": 20,
  "study": "Aircraft1"
}
```

## Native reference text

Simulation: test flight

| Query | Fields | Result |
|---|---|---|
| `simulation_flight` | `study`, `seconds` (at most 600), `controls` (rows `{t, elevator, ailerons, rudder, throttle}` with growing `t`, straight between two rows; none: hands off), `every` (seconds between the states given, 0.1; at most 20,000 states), `start` (a `flight` object in place of the study's) | `trim` (null when the aircraft cannot be balanced, then `no_trim` says why), `states`, `events` (`stall`, `stall_end`, `ground` with its `speed`; each with its `time`), `end` (`reason`: `time`, `ground` or `broken`; `text`), `notes` |

## Simulation: test flight

A study keeps how its flight starts in `flight`, given to
`add_simulation_study` and `edit_simulation_study` (the whole object
replaces the study's; changing it keeps the results current; a study of
another kind refuses it: `Bracket: only an aircraft study takes flight
settings`):

```json
{"query": "simulation_flight", "study": "Aircraft1", "seconds": 20, "every": 0.5,
 "controls": [{"t": 0}, {"t": 2, "elevator": 0.3}, {"t": 3}],
 "start": {"height": 50, "wind_speed": 3}}
```

Limits, also in `notes`: rigid fixed-wing models at low speed; stall is
quasi-steady, so stall and spin are indicative only and spins are not
validated; the downwash is good to about 15 to 20 degrees of angle of attack;
the air that moves with the wing is left out (told when it is above 10 % of
the aircraft's mass); the air is the study's at every height (at 1000 m its
speeds are about 5 % too low, by the standard atmosphere of ISO 2533); no ground effect, take-off, landing roll, propeller
wash, gusts or thermals. The method and what it is held against are in
`core/flight/README.md`.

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
