{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "add_gear_drive",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/add_gear_drive.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/add_gear_drive.json)

Gear Drive

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/add_gear_drive.json)

## Native command JSON Schema

Adds a gear drive in one undo step: a component of its own holding each moving member (gears, a planetary set's carrier) as a component on a revolute joint (a rack on a slider, the fixed member on a rigid joint), with motion links that keep the teeth in mesh. Result: component, occurrence, name, members, joints, links, input (the joint to drive), contact\_set, made, values. Its reference: model\_reference \{"command": "add\_gear\_drive"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_gear_drive" ` | Yes |  |  |
| ` drive ` | ` object ` | Yes | The drive: type (planetary, gear\_train, rack\_pinion, bevel\_pair), module (mm), face\_width (mm), optional pressure\_angle and helix\_angle (radians) and backlash (mm), contact\_set; a planetary set's sun\_teeth, planet\_teeth, planets, fixed (ring, sun or carrier), sun\_bore, planet\_bore, rim, carrier\_thickness; a gear train's teeth (in order) with compound, stage\_gap and bore; a rack and pinion's pinion\_teeth, rack\_teeth, rack\_height and bore; a bevel pair's teeth (two) and shaft\_angle. model\_reference \{"section": "Gear Drive"\} |  |
| ` name ` | ` string ` | No | The drive's component; default after its type |  |
| ` transform ` | ` object ` | No | Where the drive goes in the active component, as create\_component takes it |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_gear_drive",
    "drive": {
      "face_width": 8,
      "module": 1,
      "planet_teeth": 30,
      "planets": 3,
      "sun_teeth": 18,
      "type": "planetary"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a gear drive in one undo step: a component of its own holding each moving member (gears, a planetary set's carrier) as a component on a revolute joint (a rack on a slider, the fixed member on a rigid joint), with motion links that keep the teeth in mesh. Result: component, occurrence, name, members, joints, links, input (the joint to drive), contact_set, made, values. Its reference: model_reference {\"command\": \"add_gear_drive\"}.",
  "examples": [
    {
      "cmd": "add_gear_drive",
      "drive": {
        "face_width": 8,
        "module": 1,
        "planet_teeth": 30,
        "planets": 3,
        "sun_teeth": 18,
        "type": "planetary"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_gear_drive"
    },
    "drive": {
      "description": "The drive: type (planetary, gear_train, rack_pinion, bevel_pair), module (mm), face_width (mm), optional pressure_angle and helix_angle (radians) and backlash (mm), contact_set; a planetary set's sun_teeth, planet_teeth, planets, fixed (ring, sun or carrier), sun_bore, planet_bore, rim, carrier_thickness; a gear train's teeth (in order) with compound, stage_gap and bore; a rack and pinion's pinion_teeth, rack_teeth, rack_height and bore; a bevel pair's teeth (two) and shaft_angle. model_reference {\"section\": \"Gear Drive\"}",
      "type": "object"
    },
    "name": {
      "description": "The drive's component; default after its type",
      "type": "string"
    },
    "transform": {
      "description": "Where the drive goes in the active component, as create_component takes it",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "drive"
  ],
  "title": "add_gear_drive",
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

Gear Drive

| Command | Fields | Result |
|---|---|---|
| `add_gear_drive` | `drive` (above), `name` (the drive's component; after its type without it, `Planetary Drive`, `Gear Train`, `Rack and Pinion`, `Bevel Pair`, `Worm Drive`, `Crown Drive`), `transform` (its placement in the active component, as `create_component`'s) | `component`, `occurrence`, `name`, `feature` (the first gear), `members` (`name`, `component`, `occurrence`, `feature`), `joints` and `links` (`name`, `uid`), `input` (the joint to drive: the sun's with the ring fixed or the carrier fixed, the ring's with the sun fixed, the first shaft's, the pinion's, the first bevel gear's, the worm's, a crown drive's pinion's), `contact_set`, `made`, `values` (as `gear_drive_values`); one undo step `Add Gear Drive` |

## Gear Drive

```json
{"cmd": "add_gear_drive", "drive": {"type": "planetary", "module": 1, "face_width": 8,
 "sun_teeth": 18, "planet_teeth": 30, "planets": 3, "fixed": "ring", "planet_bore": 6}}
{"cmd": "add_gear_drive", "drive": {"type": "gear_train", "module": 2, "face_width": 10,
 "teeth": [20, 40, 15, 45], "compound": true, "bore": 8}, "name": "Reducer"}
{"cmd": "add_gear_drive", "drive": {"type": "rack_pinion", "module": 2, "face_width": 10,
 "pinion_teeth": 20, "rack_teeth": 30}}
{"cmd": "add_gear_drive", "drive": {"type": "bevel_pair", "module": 2, "face_width": 8, "teeth": [20, 30]}}
```

The definition (`drive`): lengths in mm, angles in radians, tooth
counts whole numbers.

## Gear Drive: housing, lists, edit in place and the worm drive

```json
{"cmd": "add_gear_drive", "drive": {"type": "worm_drive", "module": 2, "face_width": 10,
 "wheel_teeth": 30, "housing": true}}
{"cmd": "add_gear_drive", "drive": {"type": "gear_train", "module": 2, "face_width": 10,
 "teeth": [20, 40, 30], "housing": true, "housing_wall": 5, "housing_clearance": 2}}
```

**Worm drive** (`"type": "worm_drive"`): a worm and its wheel at 90
degrees, both [`gear`](commands-2.md#gears) features (`worm` and
`worm_wheel`, mitcad#2607) made as components of their own. Its fields:

## Gear Drive: the crown drive and driven values kept by an edit

```json
{"cmd": "add_gear_drive", "drive": {"type": "crown_drive", "module": 2, "face_width": 4,
 "pinion_teeth": 20, "crown_teeth": 40, "housing": true}}
```

**Crown drive** (`"type": "crown_drive"`): a straight spur pinion and a
crown gear whose axes cross at 90 degrees, both
[`gear`](commands-2.md#gears) features (`spur` and `crown`, mitcad#2607)
made as components of their own. Its fields:
