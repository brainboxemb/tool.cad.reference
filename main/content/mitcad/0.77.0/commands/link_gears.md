{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "link_gears",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/link_gears.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/link_gears.json)

Gears

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/link_gears.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Gears

| Command | Fields | Result |
|---|---|---|
| `link_gears` | `gear` (a gear with `mesh_with`), `name` (optional) | as `add_motion_link`: a motion link between the joints the two gears' components' occurrences turn on (a rack's slides on), the mate's joint driving: `gear` (`internal` with a ring) by their pitch radii, or `rack_pinion` by the pinion's; `reverse` when a joint's axis runs against its gear's. Refused when a gear has no such joint, a joint's axis is not along its gear's, or the two are linked already |

## Gears

- **Joints and links:** gears made as components (`new_component`) turn
  on joints of their occurrences; `link_gears` couples two meshed gears'
  joints.

| Query | Fields | Result |
|---|---|---|
| `gear_values` | `uid` (a gear feature) or `def` (a definition as `add_feature` takes it, without `type`) | `kind`, `module`, `teeth`, `transverse_module`, `pressure_angle`, `circular_pitch`; `bore_diameter` (given, or a seated gear's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `hub_diameter` (given or worked out) and `computed` (`["hub_diameter"]` when worked out); `pitch_diameter`, `base_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `undercut`, `form_diameter` (where the involute starts), `helix_angle`, `lead` (external gears); a ring's `inside_diameter`, `space_width`; a rack's `pitch_line_length`, `length`; a bevel gear's `pitch_angle`, `cone_distance`, `virtual_teeth`, `mate_teeth`, `mate_pitch_angle`, `shaft_angle`; cycloidal teeth's `tooth_form`, `addendum_rolling_diameter` and `dedendum_rolling_diameter` (listed in `computed` when worked out), without `pressure_angle`, `base_diameter`, `undercut` and `form_diameter`; `section_area` (the transverse section's, without bore and hub); with `mesh_with` `centre_distance`, `mate`, `ratio`, `pitch_radii`; `error` when the values make no gear |
| `gear_link` | `gear` | `command`: the `add_motion_link` `link_gears` would run, or `reason` why it cannot |
