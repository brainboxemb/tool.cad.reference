{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_motion_link",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_motion_link.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_motion_link.json)

Motion links \> Motion link commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_motion_link.json)

## Native command JSON Schema

Adds a motion link: one joint's motion follows another's. Result: uid, name, parameters, state, solved. Its reference: model\_reference \{"command": "add\_motion\_link"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` object ` | Yes | The leading motion |  |
| ` b ` | ` object ` | Yes | The following motion |  |
| ` cmd ` | ` "add_motion_link" ` | Yes |  |  |
| ` coupling ` | ` object ` | Yes | How b follows a, by its type: ratio \{ratio\}, gear \{ra, rb, internal\}, rack\_pinion \{radius\}, screw \{lead\} (a size is a value or round geometry \{occurrence, geometry\}), cam \{profile, follower, tip\}; model\_reference \{"section": "Motion links"\} |  |
| ` as_built ` | ` boolean ` | No | Without an offset: keep the joints where they are (the default for every coupling but a cam) |  |
| ` component ` | ` string ` | No | The component (uid or name) it goes into; the active component when left out |  |
| ` name ` | ` string ` | No | Its name |  |
| ` name_by_kind ` | ` boolean ` | No | Without a name: named after its type (Gears1, RackPinion1, Screw1, Ratio1, Cam1) instead of MotionLink\<n\> | default: ` false ` |
| ` offset ` | ` number \| string ` | No | b's value where a's is zero: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` reverse ` | ` boolean ` | No | Reverses the following motion | default: ` false ` |


### Structure: ` a `

- ` joint ` — ` string ` (required in this object): A joint by its uid or name
- ` motion ` — ` string ` (required in this object): The joint's motion; enum: ` ["tx", "ty", "tz", "rx", "ry", "rz"] `
- ` occurrence ` — ` string `: A joint of a flexible occurrence's component: that occurrence (uid or name), placed in the link's component

### Structure: ` b `

- ` joint ` — ` string ` (required in this object): A joint by its uid or name
- ` motion ` — ` string ` (required in this object): The joint's motion; enum: ` ["tx", "ty", "tz", "rx", "ry", "rz"] `
- ` occurrence ` — ` string `: A joint of a flexible occurrence's component: that occurrence (uid or name), placed in the link's component

### Structure: ` coupling `

- ` type ` — ` string ` (required in this object): enum: ` ["ratio", "gear", "rack_pinion", "screw", "cam"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "a": {
      "joint": "Revolute1",
      "motion": "rz"
    },
    "b": {
      "joint": "Slider1",
      "motion": "tz"
    },
    "cmd": "add_motion_link",
    "coupling": {
      "ratio": 2,
      "type": "ratio"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a motion link: one joint's motion follows another's. Result: uid, name, parameters, state, solved. Its reference: model_reference {\"command\": \"add_motion_link\"}.",
  "examples": [
    {
      "a": {
        "joint": "Revolute1",
        "motion": "rz"
      },
      "b": {
        "joint": "Slider1",
        "motion": "tz"
      },
      "cmd": "add_motion_link",
      "coupling": {
        "ratio": 2,
        "type": "ratio"
      }
    }
  ],
  "properties": {
    "a": {
      "additionalProperties": false,
      "description": "The leading motion",
      "properties": {
        "joint": {
          "description": "A joint by its uid or name",
          "type": "string"
        },
        "motion": {
          "description": "The joint's motion",
          "enum": [
            "tx",
            "ty",
            "tz",
            "rx",
            "ry",
            "rz"
          ],
          "type": "string"
        },
        "occurrence": {
          "description": "A joint of a flexible occurrence's component: that occurrence (uid or name), placed in the link's component",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "motion"
      ],
      "type": "object"
    },
    "as_built": {
      "description": "Without an offset: keep the joints where they are (the default for every coupling but a cam)",
      "type": "boolean"
    },
    "b": {
      "additionalProperties": false,
      "description": "The following motion",
      "properties": {
        "joint": {
          "description": "A joint by its uid or name",
          "type": "string"
        },
        "motion": {
          "description": "The joint's motion",
          "enum": [
            "tx",
            "ty",
            "tz",
            "rx",
            "ry",
            "rz"
          ],
          "type": "string"
        },
        "occurrence": {
          "description": "A joint of a flexible occurrence's component: that occurrence (uid or name), placed in the link's component",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "motion"
      ],
      "type": "object"
    },
    "cmd": {
      "const": "add_motion_link"
    },
    "component": {
      "description": "The component (uid or name) it goes into; the active component when left out",
      "type": "string"
    },
    "coupling": {
      "description": "How b follows a, by its type: ratio {ratio}, gear {ra, rb, internal}, rack_pinion {radius}, screw {lead} (a size is a value or round geometry {occurrence, geometry}), cam {profile, follower, tip}; model_reference {\"section\": \"Motion links\"}",
      "properties": {
        "type": {
          "enum": [
            "ratio",
            "gear",
            "rack_pinion",
            "screw",
            "cam"
          ],
          "type": "string"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    },
    "name": {
      "description": "Its name",
      "type": "string"
    },
    "name_by_kind": {
      "default": false,
      "description": "Without a name: named after its type (Gears1, RackPinion1, Screw1, Ratio1, Cam1) instead of MotionLink<n>",
      "type": "boolean"
    },
    "offset": {
      "description": "b's value where a's is zero: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "reverse": {
      "default": false,
      "description": "Reverses the following motion",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "a",
    "b",
    "coupling"
  ],
  "title": "add_motion_link",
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

Motion links > Motion link commands and queries

| Command | Fields | Result |
|---|---|---|
| `add_motion_link` | `a`, `b` (required; each `joint` by uid or name, `motion`, `occurrence`: a flexible occurrence placed in the link's component, uid or name), `coupling` (required; occurrences of picked geometry by uids or names), `reverse` (default false), `offset` (b's value where a's is zero), `as_built` (default: true but for a cam), `name`, `component` (the active one when left out) | `uid`, `name`, `parameters`, `state`, `solved`; without `offset` and with `as_built`, the offset that keeps the joints where they are at the marker (b's value less what the relation gives for a's); undo step `Add MotionLink1` |

#### Commands > Timeline and parameters > Feature names are not unique

A field that takes a feature by uid or name (a script's `feature` and
`sketch` expectations, `export_sketch`'s `sketch`, the `joint` of
`drive_joint` (also previewed), `add_motion_link`, `add_motion_study`,
`edit_motion_study`, `set_study_key` and `remove_study_key`, the
`profiles` query's `sketch`) reads it so:

- the uid of an existing feature is that feature;

- a name one feature has is that feature (a field of one kind then says
  when it is not of that kind: `Holder is not a joint`);

- a name several features have is refused with their uids and kinds,
  `Holder names several features: F1 (sketch), F2 (extrude); give the
  uid`, unless the field takes only one kind and exactly one of them is
  of that kind: a `sketch` field and one sketch named Holder find that
  sketch.

### Gears > gear

| Query | Fields | Result |
|---|---|---|
| `gear_values` | `uid` (a gear feature) or `def` (a definition as `add_feature` takes it, without `type`; [printed fit parameters](printing.md#printed-fit-parameters) named in it are evaluated at their defaults) | `kind`, `module`, `teeth`, `transverse_module`, `pressure_angle`, `circular_pitch`; `bore_diameter` (given, or a seated or placed gear's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `hub_diameter` (given or worked out) and `computed` (`["hub_diameter"]` when worked out); `pitch_diameter`, `base_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `undercut`, `form_diameter` (where the involute starts), `helix_angle`, `lead` (external gears); a ring's `inside_diameter`, `space_width`; a rack's `pitch_line_length`, `length`; a bevel gear's `pitch_angle`, `cone_distance`, `virtual_teeth`, `mate_teeth`, `mate_pitch_angle`, `shaft_angle`, `ratio` (its mate's teeth to its own), `mean_cone_distance`, `tooth_form` (`spherical_involute` for such teeth and a spiral bevel gear's), a spiral bevel gear's `spiral_angle` and `hand` (`left` or `right`), `outside_diameter` where its tips meet the back cone; cycloidal teeth's `tooth_form`, `addendum_rolling_diameter` and `dedendum_rolling_diameter` (listed in `computed` when worked out), without `pressure_angle`, `base_diameter`, `undercut` and `form_diameter`; a worm's `module` (axial), `normal_module`, `axial_pitch` (also `circular_pitch`), `starts`, `lead`, `lead_angle`, `diameter_factor`, `thread_thickness` (axial, at the pitch circle), with its pair `mate_teeth`, `mate_pitch_diameter`, `mate_outside_diameter`, `mate_face_width` (in `computed` when worked out), `centre_distance` and `ratio`; a worm wheel's `module` (transverse), `normal_module`, `lead_angle` and `helix_angle` (both the lead angle); a throated one's `throated`, `worm_starts`, `throat_diameter` (its tips in the middle plane), `outside_diameter` (at its faces), `root_diameter` (in the middle plane), `throat_radius` and `centre_distance` (its worm's), without `base_diameter`, `undercut` and `form_diameter`; a crown gear's `pitch_diameter`, `tooth_thickness`, `inside_diameter` and `outside_diameter` (the teeth's ends), `max_face_width` (the longest its pinion allows), `height` (its back to its tips), `mate_teeth`, `mate_pitch_diameter`, `mate_outside_diameter`, `mate_axis_height` (the pinion's axis above its back), `ratio`, with its pair `mate_face_width` (in `computed` when worked out), without `transverse_module`; a lantern gear's `pins`, `pitch_diameter` (the pins' circle), `pin_diameter`, `inside_diameter` (inside the pins), `outside_diameter` (the discs'), `rim` (the discs' thickness), `length` (its pins and discs along the axis), `pin_diameter` and `rim` in `computed` when worked out, without `transverse_module` and `pressure_angle`; a lantern gear's driver's `tooth_form`, `pitch_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `mate_teeth` (the pins), `mate_pitch_diameter`, `pin_diameter` (in `computed` when worked out), `contact_ratio` (in pitches), without `transverse_module` and `pressure_angle`; a hypocycloid disc's `lobes` (also `teeth`), `pins`, `pin_circle_diameter`, `pin_diameter`, `eccentricity`, `outside_diameter` (its tips'), `root_diameter` (its valleys'), `ratio` (its lobes), with output holes `output_holes`, `output_circle_diameter`, `output_pin_diameter` and `output_hole_diameter`, with its pair `centre_distance` (the eccentricity), `rim` (the ring's wall), `mate_outside_diameter` and `mate_inside_diameter` (the pin ring's), `pin_diameter`, `eccentricity`, `output_circle_diameter`, `output_pin_diameter` and `rim` in `computed` when worked out, without `transverse_module` and `pressure_angle`; `section_area` (the transverse section's, without bore and hub); with `mesh_with` `centre_distance` (a crown gear's mesh: `pitch_plane_distance`, the pinion's axis from the crown's pitch plane), `mate`, `ratio`, `pitch_radii`; `error` when the values make no gear |
| `gear_link` | `gear` | `command`: the `add_motion_link` `link_gears` would run, or `reason` why it cannot |

| Command | Fields | Result |
|---|---|---|
| `link_gears` | `gear` (a gear with `mesh_with`), `name` (optional) | as `add_motion_link`: a motion link between the joints the two gears' components' occurrences turn on (a rack's slides on), the mate's joint driving: `gear` (`internal` with a ring) by their pitch radii, or `rack_pinion` by the pinion's; `reverse` when a joint's axis runs against its gear's. Refused when a gear has no such joint, a joint's axis is not along its gear's, or the two are linked already, and for a hypocycloid disc and its pin ring (the disc's centre circles the ring's axis, which no joint's turn follows) |

### Motion links > Motion link commands and queries

| Query | Fields | Result |
|---|---|---|
| `motion_link_offset` | `a`, `b`, `coupling`, `reverse`, `component` (as `add_motion_link`; the active component when left out) | `offset`: what `as_built` would give (Motion Link's panel) |

## Joints named after their type

A new Joint is named `Joint<n>` and a new Motion Link `MotionLink<n>`
unless the command asks for a name by type. `add_feature`, `add_joint` and `add_motion_link`
take **`name_by_kind`** (default false): without a `name`, a Joint is
named after its kind and a Motion Link after its coupling, with a number:

| Feature | Type | Word |
|---|---|---|
| Joint | `rigid`, `revolute`, `slider`, `cylindrical`, `pin_slot`, `planar`, `ball` | `Rigid`, `Revolute`, `Slider`, `Cylindrical`, `PinSlot`, `Planar`, `Ball` |
| Motion Link | `gear`, `rack_pinion`, `screw`, `ratio`, `cam` | `Gears`, `RackPinion`, `Screw`, `Ratio`, `Cam` |
