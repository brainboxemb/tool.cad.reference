{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "link_gears",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/link_gears.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/link_gears.json)

Gears \> gear

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/link_gears.json)

## Native command JSON Schema

Links a gear with the gear it meshes with: the motion link of their joints worked out from the gears. Result: as add\_motion\_link. Its reference: model\_reference \{"command": "link\_gears"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "link_gears" ` | Yes |  |  |
| ` gear ` | ` string ` | Yes | The gear feature that meshes with another | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` name ` | ` string ` | No | The link's name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "link_gears",
    "gear": "F3"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Links a gear with the gear it meshes with: the motion link of their joints worked out from the gears. Result: as add_motion_link. Its reference: model_reference {\"command\": \"link_gears\"}.",
  "examples": [
    {
      "cmd": "link_gears",
      "gear": "F3"
    }
  ],
  "properties": {
    "cmd": {
      "const": "link_gears"
    },
    "gear": {
      "description": "The gear feature that meshes with another",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "name": {
      "description": "The link's name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "gear"
  ],
  "title": "link_gears",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Gears > gear

| Command | Fields | Result |
|---|---|---|
| `link_gears` | `gear` (a gear with `mesh_with`), `name` (optional) | as `add_motion_link`: a motion link between the joints the two gears' components' occurrences turn on (a rack's slides on), the mate's joint driving: `gear` (`internal` with a ring) by their pitch radii, or `rack_pinion` by the pinion's; `reverse` when a joint's axis runs against its gear's. Refused when a gear has no such joint, a joint's axis is not along its gear's, or the two are linked already, and for a hypocycloid disc and its pin ring (the disc's centre circles the ring's axis, which no joint's turn follows) |

# Holes, threads and machine elements

Each feature type, command and query of this topic has one entry here:

- commands: `link_gears` ([gear](#gear)), `add_gear_pair` ([Gear
  Pair](#gear-pair)), `add_belt_drive` ([Belt Drive](#belt-drive)),
  `add_gear_drive` and `edit_gear_drive` ([Gear Drive](#gear-drive)).

### Gears > gear

- **Meshes:** the gears must share the module, the pressure angle and the
  helix angle; external helical gears have opposite hands, a ring and its
  pinion or a rack and its pinion the same. The centre distance takes the
  profile shifts' working pressure angle; a rack's reference line lies
  r + x m from its pinion's axis. A bevel gear meshes only through `pair`;
  two rings or two racks do not mesh. Cycloidal teeth mesh only with
  cycloidal teeth, without the pressure angle, when each gear's addendum
  circle is the other's dedendum circle (the circle rolls on both pitch
  circles and traces both flanks); the centre distance is the pitch
  radii's sum (a ring's: their difference, the pitch diameters then at
  least the pinion's two circles' diameters apart, or its tips foul the
  ring's). A worm meshes only with a worm wheel of its module, pressure
  angle, lead angle and hand, at 90 degrees and r1 + r2: a worm meshing a
  wheel lies in the wheel's middle plane in the direction
  `mesh_with.angle` from its axis, its length's middle on the line of
  centres, its frame's x axis towards the wheel; a wheel meshing a worm
  lies in the direction `mesh_with.angle` from the worm's axis (from its
  plane's x axis), its middle plane through the worm's axis; each turned
  so that the wheel's tooth lies in a space between the threads. They are
  placed by their mesh alone (not by `at`), and `link_gears` couples them
  by their teeth. Gear Pair does not make them (their axes cross). A crown
  gear meshes only with a spur gear of its module, pressure angle and
  pinion teeth, without profile shift and with involute teeth: a pinion
  meshing a crown gear lies along the crown's radius in the direction
  `mesh_with.angle`, its axis its pitch radius above the crown's pitch
  plane, its face centred on the crown's teeth, its frame's x axis
  towards the crown's back; a crown gear meshing a pinion lies in the
  direction `mesh_with.angle` about the pinion's axis (from its plane's x
  axis), its axis crossing the pinion's under the middle of the pinion's
  face, its frame's x axis along the pinion's axis; each turned so that
  the crown's tooth lies in the pinion's space. They too are placed by
  their mesh alone; Gear Pair makes crown pairs by its `kind: crown`
  ([Gear Pair](#gear-pair)). A lantern gear meshes only with a spur gear
  with lantern teeth made for its module, pins and pin diameter, on
  parallel axes as external gears do, r + R apart; the driver is no wider
  than the pins are long between the discs, and its tips stay outside the
  lantern's bore (and its keyway's depth). Placed by `at` and turned by
  the mesh, a driver not between the discs along the axes warns (`the
  driver does not lie between the lantern gear's discs along their axes:
  its teeth run into a disc`). Gear Pair makes lantern pairs (`tooth_form:
  lantern`). A hypocycloid disc meshes only with a lantern gear of its
  module, its lobes and one more as pins and its pin diameter, its pins at
  least as long between the discs as the disc is wide, and not when the
  disc makes its own pin ring: a disc meshing a lantern gear lies the
  eccentricity from the lantern's centre in the direction
  `mesh_with.angle`, a lantern gear meshing a disc the eccentricity from
  the disc's centre in that direction, in the mate's plane; each turned so
  that the lobes lie between the pins (the disc turned back by the
  direction's angle from pin 1 over z, a valley facing pin 1 when its
  centre lies towards it). Their `centre_distance` is the eccentricity,
  their `ratio` the disc's lobes (the drive's reduction: the input's turns
  to one of the disc in fixed pins). They are placed by their mesh alone,
  `link_gears` does not link them (the disc's centre circles the ring's
  axis), and Gear Pair does not make them. A gear's result keeps its
  frame as the mount `gear` (x, y and the axis as columns).

- **Joints and links:** gears made as components (`new_component`) turn
  on joints of their occurrences; `link_gears` couples two meshed gears'
  joints.

| Query | Fields | Result |
|---|---|---|
| `gear_values` | `uid` (a gear feature) or `def` (a definition as `add_feature` takes it, without `type`; [printed fit parameters](printing.md#printed-fit-parameters) named in it are evaluated at their defaults) | `kind`, `module`, `teeth`, `transverse_module`, `pressure_angle`, `circular_pitch`; `bore_diameter` (given, or a seated or placed gear's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `hub_diameter` (given or worked out) and `computed` (`["hub_diameter"]` when worked out); `pitch_diameter`, `base_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `undercut`, `form_diameter` (where the involute starts), `helix_angle`, `lead` (external gears); a ring's `inside_diameter`, `space_width`; a rack's `pitch_line_length`, `length`; a bevel gear's `pitch_angle`, `cone_distance`, `virtual_teeth`, `mate_teeth`, `mate_pitch_angle`, `shaft_angle`, `ratio` (its mate's teeth to its own), `mean_cone_distance`, `tooth_form` (`spherical_involute` for such teeth and a spiral bevel gear's), a spiral bevel gear's `spiral_angle` and `hand` (`left` or `right`), `outside_diameter` where its tips meet the back cone; cycloidal teeth's `tooth_form`, `addendum_rolling_diameter` and `dedendum_rolling_diameter` (listed in `computed` when worked out), without `pressure_angle`, `base_diameter`, `undercut` and `form_diameter`; a worm's `module` (axial), `normal_module`, `axial_pitch` (also `circular_pitch`), `starts`, `lead`, `lead_angle`, `diameter_factor`, `thread_thickness` (axial, at the pitch circle), with its pair `mate_teeth`, `mate_pitch_diameter`, `mate_outside_diameter`, `mate_face_width` (in `computed` when worked out), `centre_distance` and `ratio`; a worm wheel's `module` (transverse), `normal_module`, `lead_angle` and `helix_angle` (both the lead angle); a throated one's `throated`, `worm_starts`, `throat_diameter` (its tips in the middle plane), `outside_diameter` (at its faces), `root_diameter` (in the middle plane), `throat_radius` and `centre_distance` (its worm's), without `base_diameter`, `undercut` and `form_diameter`; a crown gear's `pitch_diameter`, `tooth_thickness`, `inside_diameter` and `outside_diameter` (the teeth's ends), `max_face_width` (the longest its pinion allows), `height` (its back to its tips), `mate_teeth`, `mate_pitch_diameter`, `mate_outside_diameter`, `mate_axis_height` (the pinion's axis above its back), `ratio`, with its pair `mate_face_width` (in `computed` when worked out), without `transverse_module`; a lantern gear's `pins`, `pitch_diameter` (the pins' circle), `pin_diameter`, `inside_diameter` (inside the pins), `outside_diameter` (the discs'), `rim` (the discs' thickness), `length` (its pins and discs along the axis), `pin_diameter` and `rim` in `computed` when worked out, without `transverse_module` and `pressure_angle`; a lantern gear's driver's `tooth_form`, `pitch_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `mate_teeth` (the pins), `mate_pitch_diameter`, `pin_diameter` (in `computed` when worked out), `contact_ratio` (in pitches), without `transverse_module` and `pressure_angle`; a hypocycloid disc's `lobes` (also `teeth`), `pins`, `pin_circle_diameter`, `pin_diameter`, `eccentricity`, `outside_diameter` (its tips'), `root_diameter` (its valleys'), `ratio` (its lobes), with output holes `output_holes`, `output_circle_diameter`, `output_pin_diameter` and `output_hole_diameter`, with its pair `centre_distance` (the eccentricity), `rim` (the ring's wall), `mate_outside_diameter` and `mate_inside_diameter` (the pin ring's), `pin_diameter`, `eccentricity`, `output_circle_diameter`, `output_pin_diameter` and `rim` in `computed` when worked out, without `transverse_module` and `pressure_angle`; `section_area` (the transverse section's, without bore and hub); with `mesh_with` `centre_distance` (a crown gear's mesh: `pitch_plane_distance`, the pinion's axis from the crown's pitch plane), `mate`, `ratio`, `pitch_radii`; `error` when the values make no gear |
| `gear_link` | `gear` | `command`: the `add_motion_link` `link_gears` would run, or `reason` why it cannot |
