{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "gear_drive_values",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/gear_drive_values.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/gear_drive_values.json)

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

## Gear Drive: housing, lists, edit in place and the worm drive

`pressure_angle` and `backlash` as for the other types; a `helix_angle`
is refused (`a worm drive takes no helix angle: …`). The worm's and the
wheel's own checks as gears refuse too (their threads, their bores),
before anything is made. In the drive's component: the wheel (`Wheel`)
on the xy plane about the z axis, the worm (`Worm`) meshing with it
towards -y at the centre distance (`mesh_with`, angle -90 degrees), its
axis along x through the wheel's middle plane, the middle of its length
across the wheel's axis; each on a revolute joint (`Wheel Joint`, `Worm
Joint`), and a `ratio` link `Worm Mesh` from the wheel's joint to the
worm's of `-z2/z1` (`z2/z1` left-handed): a right-handed worm turning
forward about its axis turns the wheel back about its own. The input is
the worm's joint. `gear_drive_values` gives `ratio` (`z2/z1`, worm turns
per wheel turn), `centre_distance`, `lead_angle`, `pitch_diameters`
(`worm`, `wheel`), `worm_outside_diameter` and `worm_length`.

The result's `housing`: `name`, `component`, `occurrence`, `feature`,
`inside` and `outside` (`min`, `max`, in the drive's coordinates) and
`bores` (`point`, `axis`, `diameter`, `through`); `gear_drive_values`
gives `housing` (`wall`, `clearance`). `housing_wall` or
`housing_clearance` without `housing` is refused.
