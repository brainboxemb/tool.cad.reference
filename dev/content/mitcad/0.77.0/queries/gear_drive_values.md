{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "gear_drive_values",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/gear_drive_values.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/gear_drive_values.json)

Gear Drive

## Native reference text

Gear Drive

| Query | Fields | Result |
|---|---|---|
| `gear_drive_values` | `drive` | `type`; a planetary set's `ring_teeth`, `centre_distance`, `ratios` (`ring_fixed`: sun turns per carrier turn `1 + zr/zs`; `sun_fixed`: ring turns per carrier turn `1 + zs/zr`; `carrier_fixed`: sun turns per ring turn `-zr/zs`, negative as they turn opposite ways), `fixed`, `input`, `output`, `ratio` (the fixed member's), `pitch_diameters` (`sun`, `planet`, `ring`), `outside_diameter` (the ring's); a gear train's `ratio` (input turns per output turn, negative when the output turns the other way), `centre_distances`, `shafts`, `pitch_diameters`; a rack and pinion's `pitch_diameter`, `travel_per_turn`, `rack_teeth`, `rack_length`; a bevel pair's `ratio`, `pitch_angles`, `shaft_angle`, `cone_distance`, `pitch_diameters`; or `error` with the refusal in words |

## Gear Drive

**Refused in words** (the command, and `error` of `gear_drive_values`):
a planetary set whose planets cannot be spaced evenly (`the planets
cannot be spaced evenly: the sun's and the ring's teeth together must
divide by the number of planets`), whose planets touch each other (the
distance of neighbouring planets' axes not more than a planet's tip
diameter), a bore reaching its gear's tooth roots, tooth counts that are
not whole numbers of at least 5 (a rack's 1), a compound train of an odd
number of gears, a bevel pair's face width of half its cone distance or
more. A gear, joint or link that fails refuses the drive with its
failure; nothing of the drive stays then, and the undo and redo steps
are as they were.

| Command | Fields | Result |
|---|---|---|
| `add_gear_drive` | `drive` (above), `name` (the drive's component; after its type without it, `Planetary Drive`, `Gear Train`, `Rack and Pinion`, `Bevel Pair`), `transform` (its placement in the active component, as `create_component`'s) | `component`, `occurrence`, `name`, `feature` (the first gear), `members` (`name`, `component`, `occurrence`, `feature`), `joints` and `links` (`name`, `uid`), `input` (the joint to drive: the sun's with the ring fixed or the carrier fixed, the ring's with the sun fixed, the first shaft's, the pinion's, the first bevel gear's), `contact_set`, `made`, `values` (as `gear_drive_values`); one undo step `Add Gear Drive` |
| `edit_gear_drive` | `component` (the drive's component or one of its members, uid or name), `drive` | as `add_gear_drive`; one undo step `Edit Gear Drive` |
