{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_gear_drive",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_gear_drive.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_gear_drive.json)

Gear Drive

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_gear_drive.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Gear Drive

| Command | Fields | Result |
|---|---|---|
| `edit_gear_drive` | `component` (the drive's component or one of its members, uid or name), `drive` | as `add_gear_drive`; one undo step `Edit Gear Drive` ([Edit in place](#edit-in-place)) |

# Holes, threads and machine elements

Each feature type, command and query of this topic has one entry here:

- commands: `link_gears` ([gear](#gear)), `add_gear_pair` ([Gear
  Pair](#gear-pair)), `add_belt_drive` ([Belt Drive](#belt-drive)),
  `add_gear_drive` and `edit_gear_drive` ([Gear Drive](#gear-drive)).

### Gears > gear

| Field | Value |
|---|---|
| `kind` | `spur`, `helical`, `herringbone`, `ring` (internal), `rack`, `bevel` (straight, or spiral with `spiral_angle`), `worm`, `worm_wheel`, `crown`, `lantern`, `hypocycloid_disc` |
| `plane`, `center` | where the gear's axis meets its plane (the plane's normal), in the plane's coordinates; a rack's start. Not with `mesh_with` |
| `at` | placed by picked geometry instead of `plane` and `center` ([The `at` placement](#the-at-placement)) |
| `angle` | turns the gear about its axis (tooth 1 centred on the plane's x axis without it; a rack about its start). Not with `mesh_with` |
| `module`, `teeth` | the normal module (mm) and the number of teeth (a whole number, at least 5; a rack's at least 1) |
| `pressure_angle` | the normal pressure angle, 20 degrees without it (10 to 35) |
| `face_width` | along the axis (a bevel gear's along its pitch cone, less than half its cone distance) |
| `helix_angle`, `left_handed` | helical and herringbone gears (needed), helical rings and racks (optional): up to 45 degrees, right-handed unless `left_handed` |
| `gap` | a herringbone gear's gap between its halves, a groove a quarter module below the roots |
| `rim` | a ring gear's rim outside its roots, a crown gear's disc below its roots (needed); a lantern gear's discs' thickness (a pin's diameter without it); a hypocycloid disc pair's pin ring's wall outside its pins (a pin's diameter without it; only with `pair`) |
| `height`, `length` | a rack's height from its back to its tips (needed), its length (at least, and without it, teeth times the pitch) |
| `shaft_angle`, `mate_teeth`, `pair` | a bevel gear's shaft angle (90 degrees), its mate's teeth (its own) and whether it makes the mate too; a worm's `pair` makes its wheel of `mate_teeth` (needed); a crown gear's `mate_teeth` are its pinion's (needed), its `pair` makes the pinion; a lantern gear's driver's `mate_teeth` are the lantern gear's pins (needed); a hypocycloid disc's `pair` makes its pin ring of its own |
| `backlash` | mm at the pitch circle: a tooth is thinner (a ring's space wider) by half of it, so two gears with the same value mesh with it (at most a quarter of the pitch); usually the [printed fit parameter](printing.md#printed-fit-parameters) `gear_backlash` |
| `profile_shift` | x in modules, away from the axis (-1 to 0.8; a ring's teeth outwards) |
| `bore` | `{"type": "plain", "diameter": d}` or `{"type": "thread", "thread": {"designation": "M8x1.25"}}` (the size's minor diameter, its tap drill; `standard` as a thread's): spur, helical, herringbone, bevel, worm, crown and lantern gears and hypocycloid discs, through the gear and its hub |
| `keyway` | a DIN 6885-1 (form A) keyway in a plain bore of 6 to 230 mm: the hub's width and depth for the bore's diameter, at the gear's `angle` |
| `hub` | `diameter` (optional: without it the bore plus a 2 mm wall all round, or half the root diameter without a bore, at least 4 mm), `length`: on the end face (a bevel gear's back) |
| `mesh_with` | `{"gear": "F3", "angle": <angle>, "position": <length>}`: in the plane of an earlier gear feature of the same component, at their mesh's centre distance in the direction `angle` from its centre (from its plane's x axis), or `position` along a rack from the middle of its teeth, turned so that the teeth engage; `toward` and a placed gear's mesh: [Meshes and belts from placed parts](#meshes-and-belts-from-placed-parts) |
| `seat` | on a shaft instead of `plane` and `center` ([Seats on shafts](#seats-on-shafts)): spur, helical, herringbone and single bevel gears, not with `mesh_with`; a gear meshing with a seated one lies in its plane. Without `bore` the bore is plain, the shaft's diameter plus `bore_clearance`, and follows the shaft; a `thread` bore stays the thread's; a plain `bore` of its own is refused on a body's shaft |
| `bore_clearance` | mm added to the shaft's diameter for a seated gear's plain bore (0 without it; a printed fit 0.2, say: the [printed fit parameter](printing.md#printed-fit-parameters) `shaft_bore_clearance`); only with `seat` or `at` and without `bore` |
| `tooth_form` | `involute` (without it) or `cycloid`: spur, helical, herringbone and ring gears and racks; not with `pressure_angle` or a `profile_shift` other than 0; `lantern`: a spur gear that drives a lantern gear, with `mate_teeth`, not with `pressure_angle` or a `profile_shift` other than 0; `spherical_involute`: a bevel gear's teeth on the spherical involute instead of Tredgold's approximation (a bevel gear's `involute`), not with a `profile_shift` other than 0 |
| `throated` | a throated (enveloping) worm wheel (`gear_profile::worm::Throated`): its `mate_teeth` its worm's starts (1 without them); a worm's with `pair` makes its wheel so. Its face width less than the worm's root diameter |
| `spiral_angle`, `left_handed` | a spiral bevel gear's spiral angle (0 up to less than 60 degrees; straight teeth without it) and its hand (right-handed unless `left_handed`, which a bevel gear takes only with a spiral angle); its teeth on the spherical involute, its pair's mate of the other hand, not with a `profile_shift` other than 0 |
| `addendum_rolling_diameter`, `dedendum_rolling_diameter` | a cycloid gear's rolling circles (mm, in the transverse section): the circle whose cycloid makes the addendum flanks and the one that makes the dedendum flanks; 7.5 modules each without them (the pitch radius of 15 teeth). Only with `tooth_form: cycloid` |
| `lead_angle` | a worm's and a worm wheel's lead angle (needed, 1 to 45 degrees). A worm's `module` is its axial module (its wheel's transverse module), its `teeth` its starts (1 to 8), its `face_width` its length along its axis; a wheel's helix angle is the lead angle, its hand (`left_handed`) its worm's |
| `mate_face_width` | a worm pair's wheel's face width (half the worm's outside diameter without it); a crown gear pair's pinion's (the crown's `face_width` and two modules without it) |
| `pin_diameter` | a lantern gear's pins' diameter and its driver's (the same; half the circular pitch, pi m / 2, without it); a hypocycloid disc's pins' (as a lantern gear's) |
| `eccentricity` | a hypocycloid disc's centre from its pin ring's (mm; 0.35 modules without it, less than half the module) |
| `output_holes`, `output_circle`, `output_pin_diameter` | a hypocycloid disc's output holes: their number (at least 2; none without it or with 0), the diameter of the circle of their centres and the output pins' diameter (each hole the pin and twice the eccentricity across); without them the circle 0.55 of the way out to a module inside the valleys and the pins leaving a hole 0.7 of the room there |
| `operation`, `participants` | as an extrusion's |
| `drive` | written by [Gear Drive](#gear-drive) on a drive's first gear: `def` (the drive's definition), `made` (the features it made), `roles` (each made feature's role, `Sun`, `Planet 2 Joint`, `Housing Bore 1`, …, by which `edit_gear_drive` keeps it), `contact_set` (its name or null). It changes nothing of the gear; `gear_drive` and `edit_gear_drive` read it |

## Gear Drive

**Kept with the drive.** The drive's first gear (the sun, the first
gear of a train, the pinion, the bevel pair, the worm drive's and the
crown drive's first gear) keeps the definition, the features made, their
roles and the contact set's name as its `drive`. `gear_drive` gives them
back for a component of the drive or of one of its members;
`edit_gear_drive` changes the drive in place from the new definition, one
undo step, keeping the ids of what it still makes ([Edit in
place](#edit-in-place)). A copy of a drive keeps the original's record
and is refused by `edit_gear_drive`.

Tests: `gear_drives` (the values and refusals, each type's output,
`a_worm_drive_gives_its_ratio_and_centre_distance`,
`a_crown_drive_gives_its_ratio_and_where_its_pinion_lies`;
`core.model-api`), `core/model-tests/joints/src/gear_drive_tests.rs`
(mock kernel: each type's components, joints and links; a planetary set
driven from its sun keeping every mesh, the ratios at the joints; one
undo step; `gear_drive` and `edit_gear_drive`; a refusal leaving nothing),
`core/model-tests/joints/src/gear_drive_2827_tests.rs` (mock kernel:
every type's housing clear of every member's body by its clearance with
a bore at each shaft; the members and the housing listed with the drive
in the list, the structured view and the Cut List; an edit keeping every
member's, joint's and link's id with a hole in the sun following it, a
fourth planet added and dropped again; a worm drive driven from its
worm, right- and left-handed),
`core/model-tests/joints/src/gear_drive_2932_tests.rs` (mock kernel: a
crown drive in a housing, the pinion driving the crown gear by half, the
pitch points under the pinion's axis moving together; an edit
keeping the sun's driven value and its expression, the output kept and
the input scaled by the new ratio when the sun is held or the driven
shaft is gone, a rack's slide kept, undone; a right- and a left-handed
worm turning the wheel the way the twist of their sweep pushes the
teeth), `tools/cli/tests/gear_drive.json` (OCCT: a planetary set with its
contact set driven by its carrier through more than a tooth without
contact, the sun's and planets' angles by the ratios),
`tools/cli/tests/worm_drive.json` (ctest `cli.worm_drive`, OCCT: a worm
drive in a housing, changed in place to 40 teeth keeping its ids, its
worm driven a quarter turn turning the wheel a fortieth back),
`tools/cli/tests/crown_drive.json` (ctest `cli.crown_drive`, OCCT: a
crown drive in a housing without interference, the pinion driven a
quarter turn, changed in place to 44 crown teeth keeping its ids and the
pinion's driven value), the Linux UI test
`tools/ui-build-gear-drive-angled-test.sh` with
`tools/ui-scripts/build-gear-drive-worm.mitcad-ui` and
`tools/ui-scripts/build-gear-drive-crown.mitcad-ui`.

### Gear Drive > Edit in place

The first gear's `drive` record keeps each made feature's role (`roles`:
`Sun`, `Planet 2`, `Pin 1`, `Sun Joint`, `Planet 1 Mesh`, `Housing Bore
2`, …; a record without roles has its features' names, a bevel pair's
two moves `Bevel Gear 1` and `Bevel Gear 2` by their order).
`edit_gear_drive` builds the drive again from the new definition, but
each step whose role the drive made before (a feature of the same type in
the same component) edits that feature (`edit_feature`) instead of adding
one: the gears, the carrier, the pins, the housing's features, the joints
(their kind and origins; their driven values are kept, below) and the
links (their couplings) keep their ids, the members their components,
occurrences and names, so features built on a member (a hole in a gear, a
sketch on its face, a joint to it) follow the change. A bevel pair keeps
its two moves. Steps of new roles (a fourth planet, a housing turned on)
are added; the features of roles the new definition does not make (the
fourth planet again, a housing turned off, another type's members) are
deleted afterwards, the latest first, and the edit is refused in words
when another feature uses one (`the changed drive leaves out a part that
other features use: …`). The contact set is made again. One undo step,
`Edit Gear Drive`.

**Driven values kept.** `edit_gear_drive` keeps where the drive was
driven to (`drive_joint`, its joints' positions). After the drive is
built again (the joints edited and added at their rest, a link added by
the edit without an offset, as the members are made in mesh), each joint
of a role the edit keeps is driven again to its values, for the motions
it still has: a number as the value it had, an expression naming
parameters as that expression (driven by `sun_angle` it still follows
`sun_angle`); the joints linked to it follow by the new ratios. When none
of the driven values fits a kept joint (the driven member is held still
now, such as the sun of a planetary set changed from the ring fixed to
the sun fixed, or gone, such as the last shaft of a train made shorter),
the drive's output stays where it was: its joint (the carrier's, the
ring's with the carrier fixed, the last shaft's, the rack's, the second
bevel gear's, the wheel's, the crown gear's) is driven to the value the
output had, and the input's joint is driven to where that puts it, the
old value scaled by the new ratio. The driven joints are set before the
contact set is made again, so they are not stopped at a contact. A joint
the edit holds still (a planetary set's sun when the sun becomes the
fixed member) loses the links of the drive that moved it and that the
new definition no longer makes (the sun's link to the carrier) just
before it is changed, instead of at the end with the other features the
edit leaves out: a joint is not made rigid while a link still turns it.
