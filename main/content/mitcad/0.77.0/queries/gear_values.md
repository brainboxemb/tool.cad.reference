{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "gear_values",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/gear_values.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/gear_values.json)

Gears

## Native reference text

Gears

| Query | Fields | Result |
|---|---|---|
| `gear_values` | `uid` (a gear feature) or `def` (a definition as `add_feature` takes it, without `type`) | `kind`, `module`, `teeth`, `transverse_module`, `pressure_angle`, `circular_pitch`; `bore_diameter` (given, or a seated gear's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `hub_diameter` (given or worked out) and `computed` (`["hub_diameter"]` when worked out); `pitch_diameter`, `base_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `undercut`, `form_diameter` (where the involute starts), `helix_angle`, `lead` (external gears); a ring's `inside_diameter`, `space_width`; a rack's `pitch_line_length`, `length`; a bevel gear's `pitch_angle`, `cone_distance`, `virtual_teeth`, `mate_teeth`, `mate_pitch_angle`, `shaft_angle`; cycloidal teeth's `tooth_form`, `addendum_rolling_diameter` and `dedendum_rolling_diameter` (listed in `computed` when worked out), without `pressure_angle`, `base_diameter`, `undercut` and `form_diameter`; `section_area` (the transverse section's, without bore and hub); with `mesh_with` `centre_distance`, `mate`, `ratio`, `pitch_radii`; `error` when the values make no gear |

## Seats on shafts

`pulley_values` and `gear_values` resolve a definition's seat the same way
(`bore_diameter`, `shaft_diameter`, `seat`). Tests: `features::seat`
(the frame), `features::seat_tests` (pulleys and gears on the mock
kernel), `tools/cli/tests/pulleys.json`, `tools/cli/tests/gears.json`,
`tools/ui-pulley-test.sh`, `tools/ui-windows-pulley-test.ps1`,
`tools/ui-gear-test.sh`, `tools/ui-windows-gear-test.ps1`.

## Printed fit parameters

`{"query":"printed_fit_parameters"}` returns the table as an array of
`name`, `field`, `features`, `value` (millimetres), `unit` and `comment`.
The panel's `evaluate` query can pass `"printed_fits":true` to evaluate
not-yet-created fit names against a temporary parameter copy. Without
that opt-in, unknown names remain errors. Definition-based `gear_values`,
`pulley_values` and `bearing_values` also understand these prospective
defaults; none of these queries changes the document.

### Placement by picked geometry > Belt Drive

`gear_values` and `pulley_values` give a placed part's bore from its
`at` as from a seat (`shaft_diameter`, `seat` for an axis form), and
`bearing_values` its fitting size.
