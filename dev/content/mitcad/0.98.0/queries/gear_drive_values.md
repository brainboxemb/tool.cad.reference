{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "gear_drive_values",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/gear_drive_values.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/gear_drive_values.json)

Gear Drive

## Upstream example (not replay-verified)

```json
{
  "drive": {
    "face_width": 8,
    "fixed": "ring",
    "module": 1,
    "planet_bore": 6,
    "planet_teeth": 30,
    "planets": 3,
    "sun_teeth": 18,
    "type": "planetary"
  },
  "query": "gear_drive_values"
}
```

## Native reference text

Gear Drive

| Query | Fields | Result |
|---|---|---|
| `gear_drive_values` | `drive` | `type`; a planetary set's `ring_teeth`, `centre_distance`, `ratios` (`ring_fixed`: sun turns per carrier turn `1 + zr/zs`; `sun_fixed`: ring turns per carrier turn `1 + zs/zr`; `carrier_fixed`: sun turns per ring turn `-zr/zs`, negative as they turn opposite ways), `fixed`, `input`, `output`, `ratio` (the fixed member's), `pitch_diameters` (`sun`, `planet`, `ring`), `outside_diameter` (the ring's); a gear train's `ratio` (input turns per output turn, negative when the output turns the other way), `centre_distances`, `shafts`, `pitch_diameters`; a rack and pinion's `pitch_diameter`, `travel_per_turn`, `rack_teeth`, `rack_length`; a bevel pair's `ratio`, `pitch_angles`, `shaft_angle`, `cone_distance`, `pitch_diameters`; a worm drive's `ratio` (`z2/z1`, worm turns per wheel turn), `centre_distance`, `lead_angle`, `pitch_diameters` (`worm`, `wheel`), `worm_outside_diameter` and `worm_length`; a crown drive's `ratio` (`z2/z1`, pinion turns per crown gear turn), `pitch_diameters` (`pinion`, `crown`), `crown_inside_diameter` and `crown_outside_diameter` (where its teeth begin and end), `max_face_width`, `pinion_axis_height` (above the crown gear's back: rim, dedendum and the pinion's pitch radius) and `pinion_face_width`; with a housing `housing` (`wall`, `clearance`); or `error` with the refusal in words |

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

## Gear Drive

**Refused in words** (the command, and `error` of `gear_drive_values`):
a planetary set whose planets cannot be spaced evenly (`the planets
cannot be spaced evenly: the sun's and the ring's teeth together must
divide by the number of planets`), whose planets touch each other (the
distance of neighbouring planets' axes not more than a planet's tip
diameter), a bore reaching its gear's tooth roots, tooth counts that are
not whole numbers of at least 5 (a rack's 1), a compound train of an odd
number of gears, a bevel pair's face width of half its cone distance or
more, and the worm and crown drives' refusals below. A gear, joint or
link that fails refuses the drive with its failure; nothing of the drive
stays then, and the undo and redo steps are as they were.

| Command | Fields | Result |
|---|---|---|
| `add_gear_drive` | `drive` (above), `name` (the drive's component; after its type without it, `Planetary Drive`, `Gear Train`, `Rack and Pinion`, `Bevel Pair`, `Worm Drive`, `Crown Drive`), `transform` (its placement in the active component, as `create_component`'s) | `component`, `occurrence`, `name`, `feature` (the first gear), `members` (`name`, `component`, `occurrence`, `feature`), `joints` and `links` (`name`, `uid`), `input` (the joint to drive: the sun's with the ring fixed or the carrier fixed, the ring's with the sun fixed, the first shaft's, the pinion's, the first bevel gear's, the worm's, a crown drive's pinion's), `contact_set`, `made`, `values` (as `gear_drive_values`), `housing` with a housing ([Housing](#housing)); one undo step `Add Gear Drive` |
| `edit_gear_drive` | `component` (the drive's component or one of its members, uid or name), `drive` | as `add_gear_drive`; one undo step `Edit Gear Drive` ([Edit in place](#edit-in-place)) |

### Gear Drive > Housing

The result's `housing`: `name`, `component`, `occurrence`, `feature`,
`inside` and `outside` (`min`, `max`, in the drive's coordinates) and
`bores` (`point`, `axis`, `diameter`, `through`); `gear_drive_values`
gives `housing` (`wall`, `clearance`). `housing_wall` or
`housing_clearance` without `housing` is refused.
