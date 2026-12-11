{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "seat_frame",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/seat_frame.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/seat_frame.json)

Seats on shafts

## Native reference text

Seats on shafts

| Query | Fields | Result |
|---|---|---|
| `seat_frame` | `seat` (as a feature takes it), `component` (the seated feature's; the active one without it) | where the seat puts a part at the timeline marker, in that component's coordinates: `origin`, `axis` (unit, into the shaft or hole), `end` (the end measured from), `diameter`, `length` (the cylindrical face's along the axis), `hole` (a hole's wall); an error when the shaft is not round or does not resolve |

## Gears

| Query | Fields | Result |
|---|---|---|
| `gear_values` | `uid` (a gear feature) or `def` (a definition as `add_feature` takes it, without `type`) | `kind`, `module`, `teeth`, `transverse_module`, `pressure_angle`, `circular_pitch`; `bore_diameter` (given, or a seated gear's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `hub_diameter` (given or worked out) and `computed` (`["hub_diameter"]` when worked out); `pitch_diameter`, `base_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `undercut`, `form_diameter` (where the involute starts), `helix_angle`, `lead` (external gears); a ring's `inside_diameter`, `space_width`; a rack's `pitch_line_length`, `length`; a bevel gear's `pitch_angle`, `cone_distance`, `virtual_teeth`, `mate_teeth`, `mate_pitch_angle`, `shaft_angle`, `ratio` (its mate's teeth to its own), `mean_cone_distance`, `tooth_form` (`spherical_involute` for such teeth and a spiral bevel gear's), a spiral bevel gear's `spiral_angle` and `hand` (`left` or `right`), `outside_diameter` where its tips meet the back cone (mitcad#2607); cycloidal teeth's `tooth_form`, `addendum_rolling_diameter` and `dedendum_rolling_diameter` (listed in `computed` when worked out), without `pressure_angle`, `base_diameter`, `undercut` and `form_diameter`; a worm's `module` (axial), `normal_module`, `axial_pitch` (also `circular_pitch`), `starts`, `lead`, `lead_angle`, `diameter_factor`, `thread_thickness` (axial, at the pitch circle), with its pair `mate_teeth`, `mate_pitch_diameter`, `mate_outside_diameter`, `mate_face_width` (in `computed` when worked out), `centre_distance` and `ratio`; a worm wheel's `module` (transverse), `normal_module`, `lead_angle` and `helix_angle` (both the lead angle); a throated one's `throated`, `worm_starts`, `throat_diameter` (its tips in the middle plane), `outside_diameter` (at its faces), `root_diameter` (in the middle plane), `throat_radius` and `centre_distance` (its worm's), without `base_diameter`, `undercut` and `form_diameter` (mitcad#2607); a crown gear's `pitch_diameter`, `tooth_thickness`, `inside_diameter` and `outside_diameter` (the teeth's ends), `max_face_width` (the longest its pinion allows), `height` (its back to its tips), `mate_teeth`, `mate_pitch_diameter`, `mate_outside_diameter`, `mate_axis_height` (the pinion's axis above its back), `ratio`, with its pair `mate_face_width` (in `computed` when worked out), without `transverse_module`; a lantern gear's `pins`, `pitch_diameter` (the pins' circle), `pin_diameter`, `inside_diameter` (inside the pins), `outside_diameter` (the discs'), `rim` (the discs' thickness), `length` (its pins and discs along the axis), `pin_diameter` and `rim` in `computed` when worked out, without `transverse_module` and `pressure_angle`; a lantern gear's driver's `tooth_form`, `pitch_diameter`, `outside_diameter`, `root_diameter`, `tooth_thickness` (at the pitch circle), `mate_teeth` (the pins), `mate_pitch_diameter`, `pin_diameter` (in `computed` when worked out), `contact_ratio` (in pitches), without `transverse_module` and `pressure_angle` (mitcad#2607); a hypocycloid disc's `lobes` (also `teeth`), `pins`, `pin_circle_diameter`, `pin_diameter`, `eccentricity`, `outside_diameter` (its tips'), `root_diameter` (its valleys'), `ratio` (its lobes), with output holes `output_holes`, `output_circle_diameter`, `output_pin_diameter` and `output_hole_diameter`, with its pair `centre_distance` (the eccentricity), `rim` (the ring's wall), `mate_outside_diameter` and `mate_inside_diameter` (the pin ring's), `pin_diameter`, `eccentricity`, `output_circle_diameter`, `output_pin_diameter` and `rim` in `computed` when worked out, without `transverse_module` and `pressure_angle` (mitcad#2607); `section_area` (the transverse section's, without bore and hub); with `mesh_with` `centre_distance` (a crown gear's mesh: `pitch_plane_distance`, the pinion's axis from the crown's pitch plane), `mate`, `ratio`, `pitch_radii`; `error` when the values make no gear |
| `gear_link` | `gear` | `command`: the `add_motion_link` `link_gears` would run, or `reason` why it cannot |

## Pulleys

| Query | Fields | Result |
|---|---|---|
| `pulley_values` | `uid` (a pulley feature) or `def` (a definition as `add_feature` takes it, without `type`); `belt_lengths` (optional: catalogue belt lengths in mm) | `kind`, `tooth_width` (the toothed width), `length` (along the axis); `bore_diameter` (given, or a seated pulley's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `flange_diameter` and `hub_diameter` (given or worked out, with flanges and a hub) and `computed` (those worked out, so that a panel shows them as computed until one is typed); with a profile `profile`, `pitch`, `pitch_line_offset`, `min_teeth`; the toothed kinds' `teeth`, `pitch_diameter`, `outside_diameter`, `root_diameter`; an idler's `diameter` (and `outside_diameter`); `section_area` (the toothed or running section's, without bore and flanges); with `belt_with` `center_distance`, `mate` (the other pulley's uid), `belt_length` (the belt's pitch length), `wrap_angles` (on the smaller and the larger pulley), `belt_teeth` (belt_length / pitch, with a profile), `teeth_in_mesh` (whole teeth on the smaller toothed pulley), `catalogue_length` (the nearest of `belt_lengths`, only when given); `error` when the values make no pulley or no belt |

## Printable bearings

| Query | Fields | Result |
|---|---|---|
| `bearing_values` | `uid` (a bearing feature) or `def` (a definition as `add_feature` takes it, without `type`) | `element`, `designation`, `bore`, `outside_diameter`, `width`, `flange`, `element_diameter`, `element_count`, `max_elements`, `pitch_diameter`, `radial_clearance`, `axial_clearance`, `element_gap`, `chamfer`, `min_wall`, `flank_angle`, `min_gap` (the least normal gap between an element and a race), `inner_wall`, `outer_wall` (null for a body's own race), `element_wall` (an element's thinnest), `hold` (how far an element reaches past its ridge, lips or lands), `max_overhang`, `raceway_depth`; a dumbbell's `waist_diameter`; airsoft `cage` (`ring`, `width`, `pocket_diameter`) and `purchased` (`designation`, `quantity`); with `groove` `groove` (`diameter`, `race`: `outer` or `inner`); with `seat` `seat` (as the `seat_frame` query gives it), `shaft_diameter` (the shaft's or the hole's) and `fits` (the designations within `fit_clearance`, the nearest first); `component_name` with `new_component`; `error` when the values make no printable bearing (then only `element` beside it) |
| `bearing_sizes` | `fit` (`bore` for a shaft, `outside` for a hole) with `diameter` and `clearance` (0.5 mm), or neither; `series` (optional) | `sizes`: `designation`, `series`, `bore`, `outside_diameter`, `width`, `flange` (`diameter`, `thickness`, or null); with `fit` those within `clearance` of `diameter`, the nearest first |

### Placement by picked geometry > Gear Pair

The placements are resolved at the timeline marker in the coordinates of
their references (the active component's for its own geometry), as
`seat_frame` resolves a seat. A shaft in another component's occurrence
(mitcad#754) is given as a seat with its occurrence link, as a part's
definition takes it: `{"seat": {"shaft": <its face or edge>, "link":
{"source": "O1"}, "near": [x, y, z], "offset": 3}}` ([Seats on
shafts](#seats-on-shafts); only `seat` beside it). It resolves as
`seat_frame` does for the active component, the shaft moved by the
occurrences' placements, so the distance is the one the view shows.

### Placement by picked geometry > Belt Drive

| Query | Fields | Result |
|---|---|---|
| `belt_drive` | `first`, `second` (`at` placements, or seats with their link as `gear_pair`'s), `ratio` (z2 / z1), `profile` (`gt2_2mm`, `gt2_3mm`, `htd_3m`, `htd_5m`, `t5`, `xl`); optional `belt_lengths` (catalogue pitch lengths, mm), `whole_teeth` (false), `min_teeth` (the table above), `max_teeth` (150; at most 1000, mitcad#748: a larger one, meant as "no limit", is refused with `max_teeth must be at most 1000 teeth, got …`; the search stops anyway at the first tooth count whose pulleys no longer fit between the axes), `min_teeth_in_mesh` (6), `ratio_tolerance` (0.02), `belts` (the nearest belts per candidate, 3), `limit` (20) | `center_distance` (`C`), `axial_offset`, `warning` (as `gear_pair`'s: the axes pointing opposite ways, else `… put the pulleys in one plane so that they run in one belt's plane`), `catalogue` (`given`, `library` or `whole_teeth`), `candidates`: `teeth` (`[z1, z2]`), `ratio`, `ratio_deviation`, `pitch_diameters`, `belt_length` (the pitch length at `C`), `teeth_in_mesh` (on the smaller pulley), `belts` (`length`, `teeth`, `center_distance`, `travel`, `fit`, and for a library belt `library`, `name`, `width`; the smallest travel first), `travel` and `fit` (the first belt's), `first` and `second` (`kind`: `toothed`, `profile`, `teeth`); an error when the axes are not parallel |
| `belt_check` | `pulleys` (two pulley features of one component, as built), optional `belt_lengths`, `whole_teeth` (false), `belts` (3) | the same check for a pair of pulleys already made, from their axes as built (their mount frames `bore`): `center_distance`, `axial_offset`, `warning` (as `belt_drive`'s, the opposite axes included), `belt_length`, `belt_teeth`, `wrap_angles`, `teeth_in_mesh`, `catalogue`, `belts` with their `travel` and `fit`, `fit` (the first belt's); an error when the pulleys share no belt (different profiles, overlapping pitch circles) or their axes are not parallel |
| `place_frame` | `at` (as a feature takes it) | where the placement puts a part at the timeline marker: `origin`, `x_axis`, `y_axis`, `axis` (the normal); with an `axis` form also `seat` (as `seat_frame` gives it; `diameter` null on an axis on its own); an error with the reason when a reference does not resolve |
