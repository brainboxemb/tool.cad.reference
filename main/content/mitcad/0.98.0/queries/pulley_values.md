{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "pulley_values",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/pulley_values.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/pulley_values.json)

Pulleys \> pulley

## Upstream example (not replay-verified)

```json
{
  "belt_lengths": [
    200,
    280
  ],
  "query": "pulley_values",
  "uid": "F4"
}
```

## Native reference text

Pulleys > pulley

| Query | Fields | Result |
|---|---|---|
| `pulley_values` | `uid` (a pulley feature) or `def` (a definition as `add_feature` takes it, without `type`; [printed fit parameters](printing.md#printed-fit-parameters) named in it are evaluated at their defaults); `belt_lengths` (optional: catalogue belt lengths in mm) | `kind`, `tooth_width` (the toothed width), `length` (along the axis); `bore_diameter` (given, or a seated or placed pulley's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `flange_diameter` and `hub_diameter` (given or worked out, with flanges and a hub) and `computed` (those worked out, so that a panel shows them as computed until one is typed); with a profile `profile`, `pitch`, `pitch_line_offset`, `min_teeth`; the toothed kinds' `teeth`, `pitch_diameter`, `outside_diameter`, `root_diameter`; an idler's `diameter` (and `outside_diameter`); `section_area` (the toothed or running section's, without bore and flanges); with `belt_with` `center_distance`, `mate` (the other pulley's uid), `belt_length` (the belt's pitch length), `wrap_angles` (on the smaller and the larger pulley), `belt_teeth` (belt_length / pitch, with a profile), `teeth_in_mesh` (whole teeth on the smaller toothed pulley), `catalogue_length` (the nearest of `belt_lengths`, only when given); with a kept `belt_check` (by `uid`, as built) `belt_check`: `belt_check`'s answer for the two pulleys with `pulley`, or `{"pulley", "error"}` when the check cannot be made (not built, other components, not parallel, no shared belt), its catalogue `belt_lengths` of the query, else the library's or whole teeth as `belt_drive`'s; `error` when the values make no pulley or no belt |

# Holes, threads and machine elements

Each feature type, command and query of this topic has one entry here:

- queries: `shaft_groove_sizes` ([Shaft grooves](#shaft-grooves)),
  `hole_sizes` ([Clearance holes and recesses by screw
  size](#clearance-holes-and-recesses-by-screw-size)), `thread_undercut`
  ([Thread undercuts from public tables](#thread-undercuts-from-public-tables)),
  `gear_values` and `gear_link` ([gear](#gear)), `pulley_values`
  ([pulley](#pulley)), `seat_frame` ([Seats on shafts](#seats-on-shafts)),
  `place_frame` ([The `at` placement](#the-at-placement)), `gear_pair`
  ([Gear Pair](#gear-pair)), `belt_drive` and `belt_check` ([Belt
  Drive](#belt-drive)), `gear_drive` and `gear_drive_values` ([Gear
  Drive](#gear-drive)), `cam_thread_standard` and `cam_turn_face` ([Turn
  Threading from the thread table and the picked
  face](#turn-threading-from-the-thread-table-and-the-picked-face));

## Seats on shafts

`pulley_values` and `gear_values` resolve a definition's seat the same way
(`bore_diameter`, `shaft_diameter`, `seat`). Tests: `features::seat`
(the frame), `features::seat_tests` (pulleys and gears on the mock
kernel), `tools/cli/tests/pulleys.json`, `tools/cli/tests/gears_bore.json`,
`tools/ui-pulley-test.sh`, `tools/ui-windows-pulley-test.ps1`,
`tools/ui-gear-test.sh`, `tools/ui-windows-gear-test.ps1`.

### Placement by picked geometry > The `at` placement

- `gear_values` and `pulley_values` give a placed part's bore from its
  `at` as from a seat (`shaft_diameter`, `seat` for an axis form), and
  `bearing_values` its fitting size.

### Placement by picked geometry > Belt Drive

**A belt check kept with a pulley.** A pulley may keep its belt with an
earlier pulley feature checked: `"belt_check": {"pulley": "F3"}` in its
definition. It places nothing and changes no geometry; it is a relation
the design keeps (saved and loaded with the definition, a reference to
the other pulley by its uid as `belt_with`'s, so a rename does not break
it and the other pulley is not deleted under it). `pulley_values` of the
pulley (by `uid`, as built) then has `belt_check` ([pulley](#pulley)).

## Printed fit parameters

The panel's `evaluate` query can pass `"printed_fits":true` to evaluate
not-yet-created fit names against a temporary parameter copy. Without
that opt-in, unknown names remain errors. Definition-based `gear_values`,
`pulley_values` and `bearing_values` also understand these prospective
defaults; none of these queries changes the document.
