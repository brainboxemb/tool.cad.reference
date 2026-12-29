{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "gear_pair",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/gear_pair.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/gear_pair.json)

Placement by picked geometry \> Gear Pair

## Upstream example (not replay-verified)

```json
{
  "first": {
    "axis": "F5"
  },
  "query": "gear_pair",
  "ratio": 2,
  "second": {
    "axis": "F6"
  }
}
```

## Native reference text

Placement by picked geometry > Gear Pair

| Query | Fields | Result |
|---|---|---|
| `gear_pair` | `first`, `second` (`at` placements of the two gears, or `{"seat": …}`, below), `ratio` (z2 / z1, the first gear's speed over the second's; more than 0); optional `kind` (`spur` or `helical`; both without it; `crown`, below), `pressure_angle` (radians, 20 degrees), `modules` (`[min, max]` mm; from 0.5 mm without it), `second_series` (false), `min_teeth` (12, at least 5), `max_teeth` (200), `ratio_tolerance` (relative, 0.02), `max_profile_shift` (0.5), `max_helix_angle` (radians, 30 degrees, at most 45), `limit` (20), `tooth_form` (`cycloid`: exact and helix fits only, no profile shifts, the counts the default rolling circles make; not with `pressure_angle` or `max_profile_shift`; `lantern`: exact fits only, the fewer teeth a `lantern` gear's pins of the default diameter and the other its driver, `kind: spur` with `tooth_form: lantern` and `mate_teeth`, kept where the driver's teeth can be made and its contact ratio is 1 at least; `min_teeth` 6 without it; not with `kind: helical`, `pressure_angle` or `max_profile_shift`) | `center_distance` (`a`), `axial_offset` (the second placement's origin from the first's along the first's axis: the gears' planes should overlap), `warning` (when the second axis points the opposite way from the first: `the second axis points the opposite way from the first: the gears would be built from their placements in opposite directions; flip one, or pick its shaft nearer its other end, so that both point the same way`, and then no other, since `axial_offset` is measured from the wrong end; else when `axial_offset` is 0.0005 mm or more: `the second placement lies 5 mm along the axis from the first: put the gears in one plane so that they mesh across their face width`), `candidates`: `module`, `teeth` (`[z1, z2]`), `ratio` (z2 / z1), `ratio_deviation` (relative: ratio / asked - 1), `fit`, `undercut` (`[bool, bool]`), `corrected` (shifts against undercut added to the fit's own: an `exact` pair so is "exact, corrected"), `profile_shift` (`[x1, x2]`, when either is not 0), `helix_angle` (with `helix`), `first` and `second` (the gear fields to merge into each gear's definition: `kind`, `module`, `teeth`, `pressure_angle` (`tooth_form` instead for cycloidal teeth), `profile_shift`, `helix_angle`, `left_handed` as they apply); an error when the axes are not parallel or meet. With `kind: crown` (Crown pairs above; optional `face_width`, the crown's teeth's length along its radius, 10 mm; not with `tooth_form`, `max_profile_shift`, `max_helix_angle` or a `seat` for the second): `pinion_axis_height` (h), `mesh_angle` (radians), `candidates` with `module`, `teeth` (`[crown, pinion]`), `ratio` (pinion / crown), `ratio_deviation`, `fit` (`exact`), `undercut` (`[false, pinion]`), `corrected` (false), `rim`, `max_face_width`, `mesh_angle`, `first` (`kind: crown`, `module`, `teeth`, `mate_teeth`, `rim`, `face_width`, `pressure_angle`) and `second` (`kind: spur`, `module`, `teeth`, `face_width` (the crown's and two modules), `pressure_angle`); an error when the axes are not square, do not meet, or cross behind the crown's back. `face_width` is refused without `kind: crown` |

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

### Placement by picked geometry > Gear Pair

The `gear_pair` query takes two placements (the gears' axes) and a
ratio and lists the gears that fit. The centre distance `a` is the
axes' distance (they must be parallel). It goes through the standard
modules (ISO 54 series I from 1 mm up, and below 1 mm the DIN 780 series
1 values 0.3 to 0.9; `second_series` adds ISO 54 series II) and, for
each, through the tooth counts `z1` from `min_teeth` up with `z2` the
whole numbers nearest `z1 * ratio`, within `ratio_tolerance`. Each
candidate fits in one of three ways:

- `exact`: `m (z1 + z2) / 2 = a` (within 1e-6 mm), spur teeth;

- `profile_shift`: spur teeth whose centre distance with the profile
  shifts' working pressure angle is `a`: `inv(aw) = inv(alpha) +
  2 tan(alpha) (x1 + x2) / (z1 + z2)`, `cos(aw) = m (z1 + z2) cos(alpha)
  / (2 a)`. A positive sum goes more to the gear with fewer teeth, a
  negative one more to the other (each gear's share in proportion to the
  other gear's teeth, or to its own when negative); each `x` within
  `max_profile_shift` and -1 to 0.8;

- `helix`: helical teeth whose helix angle makes `a` exact: `cos(beta) =
  m (z1 + z2) / (2 a)`, beta from 5 degrees to `max_helix_angle`; the
  first gear right-handed, the second left-handed.

### Placement by picked geometry > Belt Drive

| Query | Fields | Result |
|---|---|---|
| `belt_drive` | `first`, `second` (`at` placements, or seats with their link as `gear_pair`'s), `ratio` (z2 / z1), `profile` (`gt2_2mm`, `gt2_3mm`, `htd_3m`, `htd_5m`, `t5`, `xl`); optional `belt_lengths` (catalogue pitch lengths, mm), `whole_teeth` (false), `min_teeth` (the table above), `max_teeth` (150; at most 1000: a larger one, meant as "no limit", is refused with `max_teeth must be at most 1000 teeth, got …`; the search stops anyway at the first tooth count whose pulleys no longer fit between the axes), `min_teeth_in_mesh` (6), `ratio_tolerance` (0.02), `belts` (the nearest belts per candidate, 3), `limit` (20) | `center_distance` (`C`), `axial_offset`, `warning` (as `gear_pair`'s: the axes pointing opposite ways, else `… put the pulleys in one plane so that they run in one belt's plane`), `catalogue` (`given`, `library` or `whole_teeth`), `candidates`: `teeth` (`[z1, z2]`), `ratio`, `ratio_deviation`, `pitch_diameters`, `belt_length` (the pitch length at `C`), `teeth_in_mesh` (on the smaller pulley), `belts` (`length`, `teeth`, `center_distance`, `travel`, `fit`, and for a library belt `library`, `name`, `width`; the smallest travel first), `travel` and `fit` (the first belt's), `first` and `second` (`kind`: `toothed`, `profile`, `teeth`); an error when the axes are not parallel |
| `belt_check` | `pulleys` (two pulley features of one component, as built), optional `belt_lengths`, `whole_teeth` (false), `belts` (3) | the same check for a pair of pulleys already made, from their axes as built (their mount frames `bore`): `center_distance`, `axial_offset`, `warning` (as `belt_drive`'s, the opposite axes included), `belt_length`, `belt_teeth`, `wrap_angles`, `teeth_in_mesh`, `catalogue`, `belts` with their `travel` and `fit`, `fit` (the first belt's); an error when the pulleys share no belt (different profiles, overlapping pitch circles) or their axes are not parallel |
