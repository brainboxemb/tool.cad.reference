{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "propeller_blade",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/propeller_blade.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/propeller_blade.json)

Propeller: a hub and equal blades \> The blade in numbers

## Upstream example (not replay-verified)

```json
{
  "query": "propeller_blade",
  "radii": [
    60,
    90
  ],
  "uid": "F1"
}
```

## Native reference text

### The blade in numbers

The `propeller_blade` query gives a propeller's sizes, directions, stations
and the section at any radius between the hub and the start of the tip:

```json
{"query": "propeller_blade", "uid": "F1", "radii": [60, 100]}
```

With `"preview": true` instead of `uid` it is of the previewed definition,
whose preview report has the same as `propeller`.

| Field | Meaning |
|---|---|
| `blades`, `rotation`, `diameter`, `hub_diameter`, `hub_length`, `bore_diameter`, `spacing_deg` | as defined (mm), the angle between two blades |
| `used_as`, `wind_direction` | only of a wind turbine: that it is one, and where the wind blows to |
| `center`, `axis`, `blade_direction`, `motion` | the middle of the hub, the way it pulls (of a wind turbine: where the wind comes from), along the first blade, and the way that blade moves |
| `root`, `tip`, `tip_start_radius` | where the first blade's axis leaves the hub and ends, and where its tip starts |
| `widest`, `sections` | a section: `radius`, `radius_ratio`, `chord`, `thickness`, `blade_angle_deg`, and `sweep` and `lean` where they are not 0; the longest chord's, and those at `radii` |
| `stations` | the same of each station with its `id`, `name`, `center`, `leading_edge`, `trailing_edge` and `outline`, points in the component's coordinates |
| `uid`, `name`, `status`, `error` | the feature |


### Propeller: a hub and equal blades > A propeller in a propeller study

The bodies go into a [propeller
study](simulation.md#simulation-propeller-performance) as any
modeled propeller's do. The study reads the blades off the solids again, by
cuts with cylinders about the axis, and does not take this definition: its
`simulation_blade` agrees with `propeller_blade` in the blade count, the
rotation and the way it pulls, in the diameter within 0.2 mm on 300 mm, and
with the cylinder's own cut of the blade in chord within 3 % and in twist
within 1°. Against the flat sections here a broad blade reads up to 5 % and
2° apart, as a cylinder cuts it aslant. The round root is left out of the
study's blade. The study's `axis`, `reverse` and `blade_start` stay what the
user sets.

### Fan: axial, ducted and blower > A fan in numbers

With `"preview": true` instead of `uid` it is of the previewed definition,
whose preview report has the same as `fan`. The blades' sections come from
[`propeller_blade`](#the-blade-in-numbers), and the [station
commands](#station-commands) work on an axial and a ducted fan too.
