{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "belt_drive",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/belt_drive.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/belt_drive.json)

Placement by picked geometry \> Belt Drive

## Upstream example (not replay-verified)

```json
{
  "first": {
    "axis": "F5"
  },
  "profile": "gt2_2mm",
  "query": "belt_drive",
  "ratio": 2,
  "second": {
    "axis": "F6"
  }
}
```

## Native reference text

Placement by picked geometry > Belt Drive

| Query | Fields | Result |
|---|---|---|
| `belt_drive` | `first`, `second` (`at` placements, or seats with their link as `gear_pair`'s), `ratio` (z2 / z1), `profile` (`gt2_2mm`, `gt2_3mm`, `htd_3m`, `htd_5m`, `t5`, `xl`); optional `belt_lengths` (catalogue pitch lengths, mm), `whole_teeth` (false), `min_teeth` (the table above), `max_teeth` (150; at most 1000: a larger one, meant as "no limit", is refused with `max_teeth must be at most 1000 teeth, got …`; the search stops anyway at the first tooth count whose pulleys no longer fit between the axes), `min_teeth_in_mesh` (6), `ratio_tolerance` (0.02), `belts` (the nearest belts per candidate, 3), `limit` (20) | `center_distance` (`C`), `axial_offset`, `warning` (as `gear_pair`'s: the axes pointing opposite ways, else `… put the pulleys in one plane so that they run in one belt's plane`), `catalogue` (`given`, `library` or `whole_teeth`), `candidates`: `teeth` (`[z1, z2]`), `ratio`, `ratio_deviation`, `pitch_diameters`, `belt_length` (the pitch length at `C`), `teeth_in_mesh` (on the smaller pulley), `belts` (`length`, `teeth`, `center_distance`, `travel`, `fit`, and for a library belt `library`, `name`, `width`; the smallest travel first), `travel` and `fit` (the first belt's), `first` and `second` (`kind`: `toothed`, `profile`, `teeth`); an error when the axes are not parallel |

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

### Pulleys > pulley

| Query | Fields | Result |
|---|---|---|
| `pulley_values` | `uid` (a pulley feature) or `def` (a definition as `add_feature` takes it, without `type`; [printed fit parameters](printing.md#printed-fit-parameters) named in it are evaluated at their defaults); `belt_lengths` (optional: catalogue belt lengths in mm) | `kind`, `tooth_width` (the toothed width), `length` (along the axis); `bore_diameter` (given, or a seated or placed pulley's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `flange_diameter` and `hub_diameter` (given or worked out, with flanges and a hub) and `computed` (those worked out, so that a panel shows them as computed until one is typed); with a profile `profile`, `pitch`, `pitch_line_offset`, `min_teeth`; the toothed kinds' `teeth`, `pitch_diameter`, `outside_diameter`, `root_diameter`; an idler's `diameter` (and `outside_diameter`); `section_area` (the toothed or running section's, without bore and flanges); with `belt_with` `center_distance`, `mate` (the other pulley's uid), `belt_length` (the belt's pitch length), `wrap_angles` (on the smaller and the larger pulley), `belt_teeth` (belt_length / pitch, with a profile), `teeth_in_mesh` (whole teeth on the smaller toothed pulley), `catalogue_length` (the nearest of `belt_lengths`, only when given); with a kept `belt_check` (by `uid`, as built) `belt_check`: `belt_check`'s answer for the two pulleys with `pulley`, or `{"pulley", "error"}` when the check cannot be made (not built, other components, not parallel, no shared belt), its catalogue `belt_lengths` of the query, else the library's or whole teeth as `belt_drive`'s; `error` when the values make no pulley or no belt |

### Placement by picked geometry > Belt Drive

The `belt_drive` query takes two placements (the pulleys' axes), a ratio
and a belt profile and lists the tooth counts that fit, each with the
catalogue belts that go round them and the tension travel each needs:
the change of the centre distance from the axes' distance `C` to the
distance at which that belt fits (positive: the axes must move apart).
The belt's pitch length at a centre distance is the open belt's of
[pulley](#pulley); the distance for a belt length is found from it.
The catalogue (`catalogue` in the answer):

- `given`: the pitch lengths of `belt_lengths`;

- `library` (without `belt_lengths`): the closed belts of the parts
  library (`tools/libraries/profiles/linear-belts.json`, each with its
  supplier's page there; the answer's belts name their part as
  `library`, with its `name` and the belt's `width` in mm): GT2 2 mm 200,
  280, 400 and 852 mm; HTD 3M 225, 255 and 351 mm; HTD 5M 255, 355 and
  575 mm. No other belt data is assumed;

- `whole_teeth` (the profiles the library has no closed belts of, GT2
  3 mm, T5 and XL, or with `whole_teeth`): every whole number of belt
  teeth, lengths `n * pitch`. The nearest is then at most one pitch of
  travel away (a pitch of belt length is about half a pitch of centre
  distance), so the travel says little: the size of the pulleys decides.
