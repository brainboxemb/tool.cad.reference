{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "gear",
  "type": "reference",
  "url": "/mitcad/0.77.0/features/gear.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.77.0/features/gear.json)

Gears

## Native reference text

## Gears

A `gear` feature (mitcad#472; `core/model/src/features/gear.rs` the
definition and its placement, `gear_profile.rs` the teeth, the kernel's
`gear_sweep` and `gear_cone` (`geometry/include/mitcad/geometry/gear.hpp`)
the solids, `api/gears.rs` the query and the command) makes a gear with
involute or cycloidal teeth from parameters. The application's Gear panel makes them
([app/COMMANDS.md](../../../app/COMMANDS.md#notes-on-particular-commands)).
Tests: `features::gear_profile`, `features::gear_profile::cycloid` (cycloidal teeth meshing without interference) and `features::gear_tests`,
`features::seat_tests` (seated on shafts), `tools/cli/tests/gears.json`,
`tools/cli/tests/gears_link.json`, `tools/ui-gear-test.sh`, `tools/ui-windows-gear-test.ps1`.

```json
{"type": "gear", "kind": "helical", "plane": "xy", "center": [0, 0], "module": 2, "teeth": 20,
 "face_width": 10, "helix_angle": "20 deg", "backlash": 0.1,
 "bore": {"type": "plain", "diameter": 8}, "keyway": true, "hub": {"diameter": 20, "length": 8},
 "operation": "new_component"}
```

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

- **Cycloidal teeth** (`tooth_form: cycloid`, mitcad#2607,
  `gear_profile/cycloid.rs`): the flanks are what a point of a rolling
  circle traces rolling on the pitch circle. An external gear's addendum
  flank is the epicycloid of its addendum circle rolling outside the
  pitch circle, its dedendum flank the hypocycloid of its dedendum circle
  rolling inside; a ring gear's addendum flank (inside its pitch circle)
  the hypocycloid of its addendum circle, its dedendum flank the
  epicycloid of its dedendum circle; a rack's flanks the cycloids of its
  circles rolling on its reference line (the addendum circle on the tips'
  side). Heights as the involute teeth's (addendum 1 m, dedendum 1.25 m),
  a tooth half the pitch thick at the pitch circle less half the backlash,
  root and tip arcs (a rack's lines) without fillets; the flanks are cubic
  B-splines within 1e-7 mm. A dedendum circle of the pitch radius makes
  radial dedendum flanks, a smaller one flanks that spread towards the
  root, a larger one flanks that narrow. Refused in words: an addendum
  circle that does not reach the tips (at most 1 m across; a ring's
  dedendum circle its roots, 1.25 m), a dedendum circle that does not fit
  between the root and the pitch circle, teeth that come to a point below
  their tips, spaces that close above the roots. Faces: `tip(k)`,
  `flank_a(k)` (the addendum flank) and `dedendum_a(k)` (the dedendum
  flank) on the clockwise side of tooth k, `flank_b(k)` and
  `dedendum_b(k)` on the other, `root(k)` after it.
- **Teeth:** the ISO 53 basic rack (profile A): addendum 1 m, dedendum
  1.25 m, root fillet 0.38 m (smaller where it does not fit). An external
  tooth is what that rack leaves rolling on the pitch circle: the flank is
  the involute of the base circle (a cubic B-spline within 1e-7 mm), the
  root the envelope of the rack's tip fillet, which also cuts the undercut
  of small tooth counts (below 17 at 20 degrees) into the flank. Helical
  teeth have the transverse rack's section (heights in the normal module)
  turned along the axis by the helix (a screw motion of the section's
  curves within about 1e-7 mm; the volume is the section's area times the
  width). An internal gear's space is an external tooth's shape with a
  circular root fillet, its tips at the base circle at least. A rack has
  straight flanks. A straight bevel gear follows Tredgold's approximation
  (ISO 23509 nomenclature): the virtual spur gear of z / cos(delta) teeth
  on the back cone, wrapped onto it, the teeth ruled to the apex and
  trimmed by the back and front cones; its pitch angle delta from the
  teeth, the mate's teeth and the shaft angle.
- **Faces:** tooth k (from 1, counter-clockwise about the axis) has
  `tip(k)`, `flank_a(k)` and `fillet_a(k)` on its clockwise side,
  `flank_b(k)` and `fillet_b(k)` on the other, `root(k)` after it (a
  rack's `root(0)` before its first tooth); the caps `start`, `end`, a
  herringbone gear's halves `#k` pieces; `rim`, `back`, `end_a`, `end_b`
  (a rack's back and ends), `back`, `front`, `back_cone`, `front_cone`
  (a bevel gear's), `bore`, `keyway_a`, `keyway_top`, `keyway_b`, `hub`,
  `hub_end`, `groove`.
- **Meshes:** the gears must share the module, the pressure angle and the
  helix angle; external helical gears have opposite hands, a ring and its
  pinion or a rack and its pinion the same. The centre distance takes the
  profile shifts' working pressure angle; a rack's reference line lies
  r + x m from its pinion's axis. A bevel gear meshes only through `pair`;
  two rings or two racks do not mesh. Cycloidal teeth mesh only with
  cycloidal teeth (mitcad#2607), without the pressure angle, when each
  gear's addendum circle is the other's dedendum circle (the circle rolls
  on both pitch circles and traces both flanks); the centre distance is
  the pitch radii's sum (a ring's: their difference, the pitch diameters
  then at least the pinion's two circles' diameters apart, or its tips
  foul the ring's). A gear's result keeps its frame as
  the mount `gear` (x, y and the axis as columns).
- **Joints and links:** gears made as components (`new_component`) turn
  on joints of their occurrences; `link_gears` couples two meshed gears'
  joints.

| Query | Fields | Result |
|---|---|---|
| `gear_values` | `uid` (a gear feature) or `def` (a definition as `add_feature` takes it, without `type`) | `kind`, `module`, `teeth`, `transverse_module`, `pressure_angle`, `circular_pitch`; `bore_diameter` (given, or a seated gear's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `hub_diameter` (given or worked out) and `computed` (`["hub_diameter"]` when worked out); `pitch_diameter`, `base_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `undercut`, `form_diameter` (where the involute starts), `helix_angle`, `lead` (external gears); a ring's `inside_diameter`, `space_width`; a rack's `pitch_line_length`, `length`; a bevel gear's `pitch_angle`, `cone_distance`, `virtual_teeth`, `mate_teeth`, `mate_pitch_angle`, `shaft_angle`; cycloidal teeth's `tooth_form`, `addendum_rolling_diameter` and `dedendum_rolling_diameter` (listed in `computed` when worked out), without `pressure_angle`, `base_diameter`, `undercut` and `form_diameter`; `section_area` (the transverse section's, without bore and hub); with `mesh_with` `centre_distance`, `mate`, `ratio`, `pitch_radii`; `error` when the values make no gear |
| `gear_link` | `gear` | `command`: the `add_motion_link` `link_gears` would run, or `reason` why it cannot |

| Command | Fields | Result |
|---|---|---|
| `link_gears` | `gear` (a gear with `mesh_with`), `name` (optional) | as `add_motion_link`: a motion link between the joints the two gears' components' occurrences turn on (a rack's slides on), the mate's joint driving: `gear` (`internal` with a ring) by their pitch radii, or `rack_pinion` by the pinion's; `reverse` when a joint's axis runs against its gear's. Refused when a gear has no such joint, a joint's axis is not along its gear's, or the two are linked already |

The `.f3d` and `.solidcraft` imports can map their files' gears onto the
definition later; it is kept in the design file as it is.
