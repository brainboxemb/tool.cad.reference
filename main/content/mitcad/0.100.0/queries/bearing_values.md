{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "bearing_values",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/bearing_values.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/bearing_values.json)

Printable bearings

## Upstream example (not replay-verified)

```json
{
  "query": "bearing_values",
  "uid": "F6"
}
```

## Native reference text

Printable bearings

| Query | Fields | Result |
|---|---|---|
| `bearing_values` | `uid` (a bearing feature) or `def` (a definition as `add_feature` takes it, without `type`; a [printed fit](#printed-fit-parameters) name the design does not have yet is read as its default) | `element`, `designation`, `bore`, `outside_diameter`, `width`, `flange`, `element_diameter`, `element_count`, `max_elements`, `pitch_diameter`, `radial_clearance`, `axial_clearance`, `element_gap`, `chamfer`, `min_wall`, `flank_angle`, `min_gap` (the least normal gap between an element and a race), `inner_wall`, `outer_wall` (null for a body's own race), `element_wall` (an element's thinnest), `hold` (how far an element reaches past its ridge, lips or lands), `max_overhang`, `raceway_depth`; a dumbbell's `waist_diameter`; airsoft `cage` (`ring`, `width`, `pocket_diameter`) and `purchased` (`designation`, `quantity`); with `groove` `groove` (`diameter`, `race`: `outer` or `inner`); with `seat` `seat` (as the `seat_frame` query gives it), `shaft_diameter` (the shaft's or the hole's) and `fits` (the designations within `fit_clearance`, the nearest first); `component_name` with `new_component`; `error` when the values make no printable bearing (then only `element` beside it). It changes nothing in the document |

### Placement by picked geometry > The `at` placement

- `gear_values` and `pulley_values` give a placed part's bore from its
  `at` as from a seat (`shaft_diameter`, `seat` for an axis form), and
  `bearing_values` its fitting size.

## Printed fit parameters

The panel's `evaluate` query can pass `"printed_fits":true` to evaluate
not-yet-created fit names against a temporary parameter copy. Without
that opt-in, unknown names remain errors. Definition-based `gear_values`,
`pulley_values` and `bearing_values` also understand these prospective
defaults; none of these queries changes the document.
