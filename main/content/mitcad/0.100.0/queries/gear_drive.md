{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "gear_drive",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/gear_drive.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/gear_drive.json)

Gear Drive

## Upstream example (not replay-verified)

```json
{
  "component": "C3",
  "query": "gear_drive"
}
```

## Native reference text

Gear Drive

| Query | Fields | Result |
|---|---|---|
| `gear_drive` | `component` (the drive's or a member's, uid or name) | `component`, `name`, `occurrence` (the drive's), `feature` (the first gear), `drive` (the definition), `made`, `contact_set`, `values`; refused for a component in no drive |

# Holes, threads and machine elements

Each feature type, command and query of this topic has one entry here:

- queries: `shaft_groove_sizes` ([Shaft grooves](#shaft-grooves)),
  `hole_sizes` ([Clearance holes by screw
  size](#clearance-holes-by-screw-size)), `thread_undercut`
  ([Thread undercuts from public tables](#thread-undercuts-from-public-tables)),
  `gear_values` and `gear_link` ([gear](#gear)), `pulley_values`
  ([pulley](#pulley)), `seat_frame` ([Seats on shafts](#seats-on-shafts)),
  `place_frame` ([The `at` placement](#the-at-placement)), `gear_pair`
  ([Gear Pair](#gear-pair)), `belt_drive` and `belt_check` ([Belt
  Drive](#belt-drive)), `gear_drive` and `gear_drive_values` ([Gear
  Drive](#gear-drive)), `cam_thread_standard` and `cam_turn_face` ([Turn
  Threading from the thread table](#turn-threading-from-the-thread-table));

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

### Gear Drive > The lists

Each component placed in a drive's component (its gears, the carrier,
the rack, the housing) has `gear_drive` (`component`, `name`: the
drive's) in the `parts_list` query's rows, in every view, and so in the
Cut List's `other` rows (`build_cut_list`); the structured view lists
them under the drive's component. The drive's own row has none.

### Component libraries > The parts list

| Query | Fields | Result |
|---|---|---|
| `parts_list` | `properties` (a list of keys `Key` or `Set/Key`, [Properties](parameters.md#properties)); `view` (`list`, the default: every component; `structured`: as the assembly nests them; `parts`: the parts the design is made of; another is refused: `there is no view tree; ...`); `kind` (kinds, any case, `Sheet metal` read as `Sheet part`: only rows of these; every kind when empty or left out; a kind that is none is refused: `there is no kind Gadget; the kinds are Sheet part, ...`); `bom_structure` (structures, any case: only rows of these; every one when empty or left out; one that is none is refused: `there is no BOM Structure Ghost; the structures are Normal, ...`); `group_identical` (default false; true: equal measured parts combined); `welds` (true: the `welds` query's rows beside); `order` (true: each row's `order_parts`, [Order lists](#order-lists)); `equal_parts` (true: each row's `equal_parts`, below) | `rows`, one per component other than the root in the order they were made, each with `component`, `name`, `designation` (a library part's, else the name), `quantity` (how many times the design places it, through every occurrence of the components it is in), `linked`, `library`, `version`, `config`, `license`, `license_name` (the licence as the lists name it; both null for a component under the MitCad Part Library Licence, which asks nothing of the design), `authors`, `url`, `supplier`, `part_number`, `supplier_url`, `supplier_parts` and `supplier_parts_text`, `kind`, `bom_structure`, `owner` with `edit` (or `owners`), a component with options its `options` (as `library_parts`' gives them), a gear drive's parts `gear_drive`, and with `properties` each row's `properties` (the text of each key's value or null) and, while the digit group separator is on, `properties_plain`; then the purchased rows; `group_identical` as read; with `view` `structured` or `parts` the view's rows and `view`, `totals`; a filtered answer `kinds` and `bom_structures`; with `welds`, `welds` |

## Deleting Build operations

| `kind` | What it is | What deleting it leaves |
|---|---|---|
| `connection` | the connector, screws, nuts, holes and end machining of a junction, also without a connector part | the profiles; a hole that another connection needs |
| `fasteners` | the screws and nuts put on a connector | the connector |
| `mount` | a mount's joint, points, holes and hardware; `mounts:…` is every mount of one Mount Component, and each of them has `within` | the component, where it is |
| `wood_joint` | a wood joint, a mortise and tenon or a dogbone feature; the housing, notch or half lap of a junction; a panel's edge in a dado, rabbet or groove | the parts, a panel as large as before |
| `weld` | a weld feature | the parts |
| `end_cap` | an end cap or the cover of a connector | the member |
| `frame_plate` | a base, end or splice plate or a gusset, with the second one of its place, its bolts and its holes | the members, as long as before |
| `ends` | a cut end, or the two ends of a corner (`detail`: `mitre`, `butt`, `near_side`, `far_side`, `cope`, `trim`, `cut`) | the members with square ends |
| `end_holes` | the holes of a part's own ends | the part |
| `spacing_set`, `line_frame`, `timber_frame` | every member with its fasteners and caps | what they were placed on |
| `casework` | the panels, joints and hardware of a cabinet, box or drawer and its parameters that nothing else uses | |
| `gear_drive` | the drive's component with its members | |
| `piping_line` | the piping components joined end by end, with their bolts | |
