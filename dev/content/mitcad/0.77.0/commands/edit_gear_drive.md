{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "edit_gear_drive",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/edit_gear_drive.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/edit_gear_drive.json)

Gear Drive

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/edit_gear_drive.json)

## Native command JSON Schema

Makes a gear drive again from a changed definition, in one undo step; its component and occurrence stay. Refused while other features use its members. Result: as add\_gear\_drive. Its reference: model\_reference \{"command": "edit\_gear\_drive"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_gear_drive" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The drive's component, or one of its members, by uid or name |  |
| ` drive ` | ` object ` | Yes | The drive: type (planetary, gear\_train, rack\_pinion, bevel\_pair), module (mm), face\_width (mm), optional pressure\_angle and helix\_angle (radians) and backlash (mm), contact\_set; a planetary set's sun\_teeth, planet\_teeth, planets, fixed (ring, sun or carrier), sun\_bore, planet\_bore, rim, carrier\_thickness; a gear train's teeth (in order) with compound, stage\_gap and bore; a rack and pinion's pinion\_teeth, rack\_teeth, rack\_height and bore; a bevel pair's teeth (two) and shaft\_angle. model\_reference \{"section": "Gear Drive"\} |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_gear_drive",
    "component": "Planetary Drive",
    "drive": {
      "face_width": 8,
      "module": 1,
      "planet_teeth": 30,
      "planets": 3,
      "sun_teeth": 24,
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
  "description": "Makes a gear drive again from a changed definition, in one undo step; its component and occurrence stay. Refused while other features use its members. Result: as add_gear_drive. Its reference: model_reference {\"command\": \"edit_gear_drive\"}.",
  "examples": [
    {
      "cmd": "edit_gear_drive",
      "component": "Planetary Drive",
      "drive": {
        "face_width": 8,
        "module": 1,
        "planet_teeth": 30,
        "planets": 3,
        "sun_teeth": 24,
        "type": "planetary"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_gear_drive"
    },
    "component": {
      "description": "The drive's component, or one of its members, by uid or name",
      "type": "string"
    },
    "drive": {
      "description": "The drive: type (planetary, gear_train, rack_pinion, bevel_pair), module (mm), face_width (mm), optional pressure_angle and helix_angle (radians) and backlash (mm), contact_set; a planetary set's sun_teeth, planet_teeth, planets, fixed (ring, sun or carrier), sun_bore, planet_bore, rim, carrier_thickness; a gear train's teeth (in order) with compound, stage_gap and bore; a rack and pinion's pinion_teeth, rack_teeth, rack_height and bore; a bevel pair's teeth (two) and shaft_angle. model_reference {\"section\": \"Gear Drive\"}",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "component",
    "drive"
  ],
  "title": "edit_gear_drive",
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
| `edit_gear_drive` | `component` (the drive's component or one of its members, uid or name), `drive` | as `add_gear_drive`; one undo step `Edit Gear Drive` |

## Gear Drive

**Kept with the drive.** The drive's first gear (the sun, the first
gear of a train, the rack, the bevel pair) keeps the definition, the
features made and the contact set's name as its `drive`. `gear_drive`
gives them back for a component of the drive or of one of its members;
`edit_gear_drive` deletes what the drive made (refused while other
features use its members) and makes it again in the same component from
the new definition, one undo step. A copy of a drive keeps the
original's record and is refused by `edit_gear_drive`.

Tests: `gear_drives` (the values and refusals, `core.model-api`),
`core/model-tests/joints/src/gear_drive_tests.rs` (mock kernel: each
type's components, joints and links; a planetary set driven from its
sun keeping every mesh, the ratios at the joints; one undo step;
`gear_drive` and `edit_gear_drive`; refusals leaving nothing),
`tools/cli/tests/gear_drive.json` (OCCT: a planetary set with its
contact set driven by its carrier through more than a tooth without
contact, the sun's and planets' angles by the ratios).

## Gears

| Field | Value |
|---|---|
| `kind` | `spur`, `helical`, `herringbone`, `ring` (internal), `rack`, `bevel` (straight) |
| `plane`, `center` | where the gear's axis meets its plane (the plane's normal), in the plane's coordinates; a rack's start. Not with `mesh_with` |
| `angle` | turns the gear about its axis (tooth 1 centred on the plane's x axis without it; a rack about its start). Not with `mesh_with` |
| `module`, `teeth` | the normal module (mm) and the number of teeth (a whole number, at least 5; a rack's at least 1) |
| `pressure_angle` | the normal pressure angle, 20 degrees without it (10 to 35) |
| `face_width` | along the axis (a bevel gear's along its pitch cone, less than half its cone distance) |
| `helix_angle`, `left_handed` | helical and herringbone gears (needed), helical rings and racks (optional): up to 45 degrees, right-handed unless `left_handed` |
| `gap` | a herringbone gear's gap between its halves, a groove a quarter module below the roots |
| `rim` | a ring gear's rim outside its roots (needed) |
| `height`, `length` | a rack's height from its back to its tips (needed), its length (at least, and without it, teeth times the pitch) |
| `shaft_angle`, `mate_teeth`, `pair` | a bevel gear's shaft angle (90 degrees), its mate's teeth (its own) and whether it makes the mate too |
| `backlash` | mm at the pitch circle: a tooth is thinner (a ring's space wider) by half of it, so two gears with the same value mesh with it (at most a quarter of the pitch) |
| `profile_shift` | x in modules, away from the axis (-1 to 0.8; a ring's teeth outwards) |
| `bore` | `{"type": "plain", "diameter": d}` or `{"type": "thread", "thread": {"designation": "M8x1.25"}}` (the size's minor diameter, its tap drill; `standard` as a thread's): spur, helical, herringbone and bevel gears, through the gear and its hub |
| `keyway` | a DIN 6885-1 (form A) keyway in a plain bore of 6 to 230 mm: the hub's width and depth for the bore's diameter, at the gear's `angle` |
| `hub` | `diameter` (optional, mitcad#656: without it the bore plus a 2 mm wall all round, or half the root diameter without a bore, at least 4 mm), `length`: on the end face (a bevel gear's back) |
| `mesh_with` | `{"gear": "F3", "angle": <angle>, "position": <length>}`: in the plane of an earlier gear feature of the same component, at their mesh's centre distance in the direction `angle` from its centre (from its plane's x axis), or `position` along a rack from the middle of its teeth, turned so that the teeth engage |
| `seat` | on a shaft instead of `plane` and `center` ([Seats on shafts](#seats-on-shafts), mitcad#578): spur, helical, herringbone and single bevel gears, not with `mesh_with`; a gear meshing with a seated one lies in its plane. Without `bore` the bore is plain, the shaft's diameter plus `bore_clearance`, and follows the shaft; a `thread` bore stays the thread's; a plain `bore` of its own is refused |
| `bore_clearance` | mm added to the shaft's diameter for a seated gear's plain bore (0 without it; a printed fit 0.2, say); only with `seat` and without `bore` |
| `tooth_form` | `involute` (without it) or `cycloid` (mitcad#2607): spur, helical, herringbone and ring gears and racks; not with `pressure_angle` or a `profile_shift` other than 0 |
| `addendum_rolling_diameter`, `dedendum_rolling_diameter` | a cycloid gear's rolling circles (mm, in the transverse section): the circle whose cycloid makes the addendum flanks and the one that makes the dedendum flanks; 7.5 modules each without them (the pitch radius of 15 teeth). Only with `tooth_form: cycloid` |
| `operation`, `participants` | as an extrusion's |
| `drive` | written by [Gear Drive](commands.md#gear-drive) on a drive's first gear (mitcad#2608): `def` (the drive's definition), `made` (the features it made), `contact_set` (its name or null). It changes nothing of the gear; `gear_drive` and `edit_gear_drive` read it |
