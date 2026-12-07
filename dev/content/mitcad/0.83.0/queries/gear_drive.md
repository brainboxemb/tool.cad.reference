{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "gear_drive",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/gear_drive.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/gear_drive.json)

Gear Drive

## Native reference text

Gear Drive

| Query | Fields | Result |
|---|---|---|
| `gear_drive` | `component` (the drive's or a member's, uid or name) | `component`, `name`, `occurrence` (the drive's), `feature` (the first gear), `drive` (the definition), `made`, `contact_set`, `values`; refused for a component in no drive |

## Gear Drive

**Kept with the drive.** The drive's first gear (the sun, the first
gear of a train, the pinion, the bevel pair) keeps the definition, the
features made and the contact set's name as its `drive`. `gear_drive`
gives them back for a component of the drive or of one of its members;
`edit_gear_drive` changes the drive in place from the new definition,
one undo step, keeping the ids of what it still makes (mitcad#2827,
[Gear Drive: housing, lists, edit in place and the worm
drive](#gear-drive-housing-lists-edit-in-place-and-the-worm-drive-mitcad2827)).
A copy of a drive keeps the original's record and is refused by
`edit_gear_drive`.

Tests: `gear_drives` (the values and refusals, `core.model-api`),
`core/model-tests/joints/src/gear_drive_tests.rs` (mock kernel: each
type's components, joints and links; a planetary set driven from its
sun keeping every mesh, the ratios at the joints; one undo step;
`gear_drive` and `edit_gear_drive`; refusals leaving nothing),
`tools/cli/tests/gear_drive.json` (OCCT: a planetary set with its
contact set driven by its carrier through more than a tooth without
contact, the sun's and planets' angles by the ratios).

## Gear Drive: housing, lists, edit in place and the worm drive

**The lists.** Each component placed in a drive's component (its gears,
the carrier, the rack, the housing) has `gear_drive` (`component`,
`name`: the drive's) in the `parts_list` query's rows, in every view,
and so in the Cut List's `other` rows (`build_cut_list`); the structured
view lists them under the drive's component. The drive's own row has
none.

## Gears

| Field | Value |
|---|---|
| `kind` | `spur`, `helical`, `herringbone`, `ring` (internal), `rack`, `bevel` (straight, or spiral with `spiral_angle`), `worm`, `worm_wheel`, `crown`, `lantern`, `hypocycloid_disc` (mitcad#2607) |
| `plane`, `center` | where the gear's axis meets its plane (the plane's normal), in the plane's coordinates; a rack's start. Not with `mesh_with` |
| `angle` | turns the gear about its axis (tooth 1 centred on the plane's x axis without it; a rack about its start). Not with `mesh_with` |
| `module`, `teeth` | the normal module (mm) and the number of teeth (a whole number, at least 5; a rack's at least 1) |
| `pressure_angle` | the normal pressure angle, 20 degrees without it (10 to 35) |
| `face_width` | along the axis (a bevel gear's along its pitch cone, less than half its cone distance) |
| `helix_angle`, `left_handed` | helical and herringbone gears (needed), helical rings and racks (optional): up to 45 degrees, right-handed unless `left_handed` |
| `gap` | a herringbone gear's gap between its halves, a groove a quarter module below the roots |
| `rim` | a ring gear's rim outside its roots, a crown gear's disc below its roots (needed); a lantern gear's discs' thickness (a pin's diameter without it); a hypocycloid disc pair's pin ring's wall outside its pins (a pin's diameter without it; only with `pair`) |
| `height`, `length` | a rack's height from its back to its tips (needed), its length (at least, and without it, teeth times the pitch) |
| `shaft_angle`, `mate_teeth`, `pair` | a bevel gear's shaft angle (90 degrees), its mate's teeth (its own) and whether it makes the mate too; a worm's `pair` makes its wheel of `mate_teeth` (needed); a crown gear's `mate_teeth` are its pinion's (needed), its `pair` makes the pinion; a lantern gear's driver's `mate_teeth` are the lantern gear's pins (needed); a hypocycloid disc's `pair` makes its pin ring of its own |
| `backlash` | mm at the pitch circle: a tooth is thinner (a ring's space wider) by half of it, so two gears with the same value mesh with it (at most a quarter of the pitch) |
| `profile_shift` | x in modules, away from the axis (-1 to 0.8; a ring's teeth outwards) |
| `bore` | `{"type": "plain", "diameter": d}` or `{"type": "thread", "thread": {"designation": "M8x1.25"}}` (the size's minor diameter, its tap drill; `standard` as a thread's): spur, helical, herringbone, bevel, worm, crown and lantern gears and hypocycloid discs, through the gear and its hub |
| `keyway` | a DIN 6885-1 (form A) keyway in a plain bore of 6 to 230 mm: the hub's width and depth for the bore's diameter, at the gear's `angle` |
| `hub` | `diameter` (optional, mitcad#656: without it the bore plus a 2 mm wall all round, or half the root diameter without a bore, at least 4 mm), `length`: on the end face (a bevel gear's back) |
| `mesh_with` | `{"gear": "F3", "angle": <angle>, "position": <length>}`: in the plane of an earlier gear feature of the same component, at their mesh's centre distance in the direction `angle` from its centre (from its plane's x axis), or `position` along a rack from the middle of its teeth, turned so that the teeth engage |
| `seat` | on a shaft instead of `plane` and `center` ([Seats on shafts](#seats-on-shafts), mitcad#578): spur, helical, herringbone and single bevel gears, not with `mesh_with`; a gear meshing with a seated one lies in its plane. Without `bore` the bore is plain, the shaft's diameter plus `bore_clearance`, and follows the shaft; a `thread` bore stays the thread's; a plain `bore` of its own is refused |
| `bore_clearance` | mm added to the shaft's diameter for a seated gear's plain bore (0 without it; a printed fit 0.2, say); only with `seat` and without `bore` |
| `tooth_form` | `involute` (without it) or `cycloid` (mitcad#2607): spur, helical, herringbone and ring gears and racks; not with `pressure_angle` or a `profile_shift` other than 0; `lantern` (mitcad#2607): a spur gear that drives a lantern gear, with `mate_teeth`, not with `pressure_angle` or a `profile_shift` other than 0; `spherical_involute` (mitcad#2607): a bevel gear's teeth on the spherical involute instead of Tredgold's approximation (a bevel gear's `involute`), not with a `profile_shift` other than 0 |
| `throated` | a throated (enveloping) worm wheel (mitcad#2607, `gear_profile::worm::Throated`): its `mate_teeth` its worm's starts (1 without them); a worm's with `pair` makes its wheel so. Its face width less than the worm's root diameter |
| `spiral_angle`, `left_handed` | a spiral bevel gear's spiral angle (mitcad#2607; 0 up to less than 60 degrees; straight teeth without it) and its hand (right-handed unless `left_handed`, which a bevel gear takes only with a spiral angle); its teeth on the spherical involute, its pair's mate of the other hand, not with a `profile_shift` other than 0 |
| `addendum_rolling_diameter`, `dedendum_rolling_diameter` | a cycloid gear's rolling circles (mm, in the transverse section): the circle whose cycloid makes the addendum flanks and the one that makes the dedendum flanks; 7.5 modules each without them (the pitch radius of 15 teeth). Only with `tooth_form: cycloid` |
| `lead_angle` | a worm's and a worm wheel's lead angle (needed, 1 to 45 degrees; mitcad#2607). A worm's `module` is its axial module (its wheel's transverse module), its `teeth` its starts (1 to 8), its `face_width` its length along its axis; a wheel's helix angle is the lead angle, its hand (`left_handed`) its worm's |
| `mate_face_width` | a worm pair's wheel's face width (half the worm's outside diameter without it); a crown gear pair's pinion's (the crown's `face_width` and two modules without it) |
| `pin_diameter` | a lantern gear's pins' diameter and its driver's (the same; half the circular pitch, pi m / 2, without it; mitcad#2607); a hypocycloid disc's pins' (as a lantern gear's) |
| `eccentricity` | a hypocycloid disc's centre from its pin ring's (mm; 0.35 modules without it, less than half the module; mitcad#2607) |
| `output_holes`, `output_circle`, `output_pin_diameter` | a hypocycloid disc's output holes (mitcad#2607): their number (at least 2; none without it or with 0), the diameter of the circle of their centres and the output pins' diameter (each hole the pin and twice the eccentricity across); without them the circle 0.55 of the way out to a module inside the valleys and the pins leaving a hole 0.7 of the room there |
| `operation`, `participants` | as an extrusion's |
| `drive` | written by [Gear Drive](commands.md#gear-drive) on a drive's first gear (mitcad#2608): `def` (the drive's definition), `made` (the features it made), `roles` (each made feature's role, `Sun`, `Planet 2 Joint`, `Housing Bore 1`, …, by which `edit_gear_drive` keeps it, mitcad#2827), `contact_set` (its name or null). It changes nothing of the gear; `gear_drive` and `edit_gear_drive` read it |
