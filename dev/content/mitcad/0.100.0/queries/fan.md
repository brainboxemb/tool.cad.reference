{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "fan",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/fan.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/fan.json)

Fan: axial, ducted and blower \> A fan in numbers

## Native reference text

### A fan in numbers

```json
{"query": "fan", "uid": "F1"}
```

With `"preview": true` instead of `uid` it is of the previewed definition,
whose preview report has the same as `fan`. The blades' sections come from
[`propeller_blade`](#the-blade-in-numbers), and the [station
commands](#station-commands) work on an axial and a ducted fan too.

| Field | Meaning |
|---|---|
| `kind`, `rotation`, `parts`, `diameter`, `blades`, `hub_diameter`, `hub_length`, `tip_ring`, `stator_blades` | as defined (mm), and the bodies it makes |
| `blade_angles_deg`, `evenly_spaced` | where each blade stands from the first one. Uneven ones are balanced: the blades' center of mass lies on the shaft |
| `opening_diameter`, `tip_gap` | the opening the rotor turns in |
| `swept_area`, `outlet_area` | mm²: between the hub and the diameter, and the free area at the end of a duct or a spiral's outlet |
| `wheel`, `scroll` | a blower's sizes; `scroll.start_radius` and `end_radius` are the spiral's inside at the tongue and after its turn, `outlet` the middle of the outlet's end |
| `center`, `axis`, `blade_direction`, `motion`, `back`, `front` | the middle of the hub, the way to where the air comes from, along the first blade, the way it moves, and the rotor's ends on the shaft, a spinner's as its whole tip even where the bore cuts it off |
| `flow` | the way the air leaves; not there of a wheel without a housing |
| `notes` | what is worth knowing and no error: rotor and stator blade counts with a common factor, which makes the tone louder |
| `uid`, `name`, `status`, `error` | the feature |


## Simulation: fan performance

A study of the kind `fan` gives the pressure a modelled fan makes over its flow
at a rotation speed, with its shaft power and efficiency, and the thrust with
which a rotor in a duct stands. It takes axial rotors in a duct or a frame,
ducted fans and blowers, made by [Fan](solid-features.md#fan-axial-ducted-and-blower)
or in any other way. Add the rotor and its housing: a blower's lid too.

`fan` is the operating point and what may be set right about the fan found; the
whole object replaces the study's in `edit_simulation_study`. A study of another
kind refuses it.

`simulation_fan` tells the fan found before any solve, as `fan`; with `fan` in
the query it tells it for those values in place of the study's own:
`{"query": "simulation_fan", "study": "Fan1", "fan": {"gap": 0.5}}`.

`simulation_results` gives:

- `fan` as above, `rotation_speed`, `air`, `tip_mach`, `units`, `warnings` and
  `limits`.
