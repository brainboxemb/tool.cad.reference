{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "profile",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/profile.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/profile.json)

Profiles \> Profile selections

## Upstream example (not replay-verified)

```json
{
  "query": "profile",
  "region": "r{c1}",
  "sketch": "F1"
}
```

## Native reference text

Profiles > Profile selections

| Query | Fields | Answer |
|---|---|---|
| `profile` | `sketch`, `region` (a region key of it) | the region a profile reference means in the current state of the sketch: `sketch`, `region` (its current key: the same key, or the main region found when the sketch changed, [Profile references after a sketch change](#profile-references-after-a-sketch-change)), `regions` (the current keys of every region it means, the main one first: more than one when a change split it; a whole text's letters, [A whole sketch text as one profile](#a-whole-sketch-text-as-one-profile)), `exact` (the key is the region's own); null when no region shares a curve with it. `profile_shape` (the bridge) draws all of them |

## Dependencies of a design object

The design's dependencies are direct edges from a parent to a child, each
with its `reason`:

- `profile`, `path`, `input`: a feature's sketch profile, its path or
  rail, any other input its definition names (a body, a face, an edge);

## Properties

| Command | Fields | Result |
|---|---|---|
| `set_property` | `owner`, `set`, `key`, `value` (optional with a type that has a default, for an existing property, or with `decimals` alone), `type` (a standard or own type; the property's, else what the value is: text, integer, number, yes/no), `unit` (a quantity's: the unit a number or bare text is in; a number's label), `source` (default `user`; never `computed`), `decimals` (0 to 6, its own decimals; `null` takes them away; [Property value formats](#property-value-formats)), and for the `profile` of `Print Printer` or `Print Process` `library` (`base`, `user`, `project`) and `project` ([Print profiles](printing.md#print-profiles)) | `owner`, `set`, `key`, `type`, `value` (as stored), `edited`, `decimals` when the property has them; a value that refers to other values ([Values that refer to other values](#values-that-refer-to-other-values)) also `text` (filled in) and, where it names something that is not there, `missing` and `warning`; `warnings` where bodies then print 100 % infill in a pattern that does not work at it ([100 % infill](printing.md#100--infill-and-its-patterns)). One undo step `Set <key>` (`Decimals of <key>` for decimals alone), nothing recomputed |
| `remove_property` | `owner`, `set`, `key` | `{}`; an occurrence's component value shows again. Refused when there is none |
| `define_property_type` | `name`, `base`, `values`, `unit`, `default`, `description` | `name`. Refused for a standard type's name, a name taken, a unit of another dimension, values not of the base, a default not among the values |
| `edit_property_type` | `name`, and what changes: `new_name` (its properties follow), `base` (only while no property uses it), `values` (each property's value must stay allowed), `unit` and `default` (`null` removes them), `description` | `name` |
| `remove_property_type` | `name` | `converted`: how many properties keep their values under its base type |

## Airfoils in a sketch

| Command | Fields | Result |
|---|---|---|
| `sketch.airfoil` | `sketch`; `designation` (`NACA 2412`, `0012`, `23012`, `63-212`), `profile` (`type` and the type's values) or both (the designation first, then the values given); `trailing_edge` (`{"type": "standard"}`, the default, `{"type": "sharp"}` or `{"type": "custom", "thickness": 1}`); `chord` (default 100 mm), `incidence_angle` (0), `pivot_ratio` (0: the leading edge), `x`, `y` (0: where the pivot lies) | `made`: the curves; `airfoil`: `id` (`k<n>`) and by name `upper`, `lower`, `trailing_edge` (null when sharp), `chord`, `leading_edge`, `upper_end`, `lower_end`, `chord_end`, `pivot`, `quarter_chord`, `deviation` (mm); `parameters`: those made |
| `sketch.edit_airfoil` | `sketch`, `airfoil` (`k<n>`); any of the fields above, `profile` with only the values that change, or with another `type` for [another family](#an-airfoils-profile-values); `replace_formulas` (default false: the designation's numbers, or with another `type` alone the numbers they give now, in place of formulas) | `airfoil` as above; `kept`: the formulas the designation left although they give another value, `dropped`: the formulas of values that the new family, or an airfoil file, does not have, also with `replace_formulas`; both as `airfoil_profile` lists them and left out when there are none |

`profile` also takes [an airfoil file's text](#an-airfoil-from-a-file); the
result then has `file`.

### Airfoils in a sketch > An airfoil's profile values

| Query | Fields | Result |
|---|---|---|
| `airfoil_profile` | `profile` (optional: the inputs as they are now, `type` and the type's values, as the airfoil commands take them), `family` (optional: a `type` of the table below to change them to, or `file`), `designation` (optional: `NACA 2412` or `2412`, set into them), `replace_formulas` (default false: the designation's numbers, or with `family` alone the numbers they give now, in place of formulas), `owner` (optional: the feature whose own parameters the inputs name); or `file` alone: the text of [an airfoil file](#an-airfoil-from-a-file) | `profile` (the inputs to send), `texts` (each value as a field shows it, a ratio in percent), `values` (what each gives now, `null` when it cannot be read), `designation` (of exactly these values, `null` for a custom profile), `kept` (the formulas a designation left although they give another value: `field`, `formula`, `value`, `text`, `preset`, `preset_text`), `dropped` (the formulas of values that the answer's family does not have: `field`, `formula`), `file` (of a file's section: `name`, `points`, `deviation`, and for a `file` read now `layout` and `warnings`). A designation that is none, a file that is no airfoil, and no field given, are refused in words |

- **Nothing changes**: the answer's `profile` goes into a command of its
  own. A designation is a preset, never stored: it sets the plain numbers
  and keeps the formulas, whose values may make the profile a custom one.

- **Another family**, by `family` or by a designation of one, keeps the inputs
  that both have, numbers and formulas; the others take the values of the
  family's first profile, and so does a number out of the family's range. A
  formula with no place in the family is in `dropped`: read it before sending
  the answer's `profile`. The 6-series and the 6A-series keep their thickness
  form (`64` and `64A`). An airfoil file has a place for no formula: with the
  family `file` the inputs come back as they are and `dropped` has all of
  them, before a file is read.

### Airfoils in a sketch > An airfoil from a file

- **What the file says** is in the `file` of the sketch commands' results and
  of `airfoil_profile`: `name`, `points` (how many), `deviation` (the largest
  distance of a point from its curve, a share of the chord), `layout`
  (`selig` or `lednicer`) and `warnings` (lines skipped, further columns
  ignored). `add_feature` and `edit_feature` with a wing do not answer it: ask
  `airfoil_profile` first and send its `profile`.

### Profiles > Profile selections

The `profiles` of extrude, revolve, sweep and helix select an area of
their sketch, the same in a preview and in the feature:

- Toggling is the application's: a click on a selected region takes its
  entry out (every entry that finds that region; a click on one piece of a
  region a sketch edit split takes out that piece, the reference's other
  pieces staying listed under their own keys), a click on another one adds
  it ([app/COMMANDS.md](../../../../app/COMMANDS.md), "Selection inputs").
  The application tells by the `profile` query whether a click is on a
  selected region, whatever key the selection keeps for it:

### Profiles > A whole sketch text as one profile

- `SketchOutput::found` resolves it first, `exact` true, each region under
  its own current key (`FoundRegions::profiles`: the faces of a feature are
  named by the letters' own regions, `F3:end(r{t5.g0.c0})`), so every
  profile feature, the `profile` query (`regions`: the letters), the view's
  highlight and the preview read it alike. No warning of a region found
  under another key.

### Profiles > Curve portions and profiles across sketches

**Profiles of curves.** `extrude`, `revolve` and `sweep` take
`profile_curves` instead of `profiles`: entries of sketch curves, one per
sketch, of planar sketches or 3D sketches (their curves in the sketch
plane), each with `chain` and `portions` as above:

- A `loft` section `{"type": "profile_curves", "entries": [...]}` is the
  area of one closed profile of such curves (`a loft section of curves is
  one closed profile of them`), as a `profile` section, its holes too.

### Geometry of other components > Sketch profiles of another component

- Where: `profiles` of Extrude, Revolve, Sweep, Patch, Emboss, Helix, Cell
  Grid, Sheet Face (with its panel slots), Sheet Cut and Perforate's
  `outline`, a Flex item's `profile`, and a Loft's `profile` section
  (`{"type": "profile", "sketch": …, "region": …, "link": {…}}`).

## Profiles out of the sketch plane

- **`region`** names the loop among the sketch's profiles, for the `profile`
  query and the application's picks. It is no region of the sketch: a
  feature's `profiles` do not take it.

## Interference of threaded joints

- **`mismatching`**: `differs` names the parameters (`profile`,
  `major_diameter`, `pitch`, `starts`, `hand`). Nothing is excused for
  such threads.

### Wing: a solid panel from two airfoils > A wing of several sections

| Field of a section | Unit | Meaning |
|---|---|---|
| `id` | | `p1` to `p499`, each once. It names the section's parameters, faces and bodies and stays with it wherever it is in the list |
| `name`, `station_name` | | the panel's and the station's names; left out: Panel 2 and Station 2 after the id |
| `span` | length | the panel's own, along the plane's normal. All spans have the same sign |
| `sweep_angle` | angle | of the line through the chords' points at `sweep_reference_ratio`; left out: 0. Less than 90° either way |
| `sweep_reference_ratio` | share of the chord | 0 the leading edge, 1 the trailing edge; left out: 0.25 |
| `dihedral_angle` | angle | of the quarter chord line of this panel; left out: 0. Less than 90° either way |
| `chord` | length | the station's; left out: that of the station before |
| `incidence_angle` | angle | the station's own incidence, against the plane's x axis |
| `twist_angle` | angle | or its incidence less that of the station before. A section has one of the two; with neither it has the incidence of the station before |
| `twist_axis_ratio` | share of the chord | as the wing's, for this station; left out: the wing's |
| `profile` | | `previous` (left out: that of the station before), `root`, or an airfoil of its own |
| `trailing_edge` | | as the wing's, for this station; left out: the wing's |
| `chord_distribution` | | how the panel's chord goes from its inner end to its outer end: `{"type": "linear"}` (left out) or `{"type": "elliptical"}`, [below](#chord-distribution-of-a-panel) |
| `transition` | | how the panel goes over into the next one outwards: `break` (left out, an edge), `tangent` or `smooth`, [below](#transitions) |

| `op` | Other fields | What it does |
|---|---|---|
| `add` | | a section outside the last one, with its span, chord and angles; its profile follows the last one's, its chord distribution is linear |
| `insert` | `section` | a section before it: its panel is parted in the middle, the shape stays |
| `split` | `section`, `at_ratio` (left out: 50 %) | the panel in two at that share of its span from its inner end; the shape stays. `section` stays the outer part, the new section is the inner one |
| `remove` | `section` | takes it away; the sections outside it move in. The next one takes over the airfoil and the chord it followed |
| `duplicate` | `section` | a copy after it, with values of its own |
| `rename` | `section` (also `root`), `name`, `station_name` | the names; an empty one brings the automatic name back |
| `move` | `section`, `to` | its place in the order, 0 next to the root; every section keeps its airfoil and its chord |
| `copy_profile` | `section`, `from` (a section or `root`) | an airfoil of its own with the values of that station's |
| `reset_profile` | `section`, `profile` (`previous` or `root`) | follows that station's airfoil again |

`wing_info` answers in mm, mm² and radians:

- `stations`, the root's first: `id` (`root` or the section's), `name`, `at`
  (its distance from the root's plane), `point` (its quarter chord before
  the incidence), `chord`, `incidence_angle`, `twist_angle` (against the
  station before; null at the root), `profile` (the airfoil's designation or
  its file's name; null when it has none) and `outline`;

### Wing: a solid panel from two airfoils > Wingtips

| `type` | Shape | Values |
|---|---|---|
| `flat` | the plane end of the last panel | |
| `beveled` | the last panel goes on to a plane end at an angle | `extension` (of its farthest point; left out: 10 % of the last chord), `rotation_angle` (positive: the upper edge is the longer; left out: 30°) |
| `rounded` | from the upper to the lower surface in a half ellipse | `extension` (where the section is thickest; left out: half that thickness) |
| `elliptical` | the section shrinks along an ellipse to a point | `extension` (left out: 25 % of the chord), `termination_ratio` (the point's place on the chord; left out: 50 %) or `alignment`, `offset` (moves it aft), `height` (moves it up) |
| `raked` | a swept panel to a smaller end | `extension` (left out: 25 % of the chord), `sweep_angle` (left out: 45°, with an `alignment` 0), `alignment`, `chord_ratio` (the end's chord over the station's; left out: 50 %), `height`, `rotation_angle` (the end's incidence less the station's), `leading_edge_radius`, `trailing_edge_radius` (the end's corners seen from above) |
| `pointed` | straight lines to a point | `extension` (left out: 50 % of the chord), `termination_ratio` or `alignment`, `offset`, `height`, as `elliptical` |
| `guided` | between two curves | `leading_guide`, `trailing_guide` (required: paths as a sweep's), `profile` |
| `winglet` | bent up or down | `height` (along it, with the bend; left out: the last chord), `cant_angle` (0 outwards, 90° up, negative down; left out: 90°), `sweep_angle` (left out: 30°), `toe_angle` (left out: 0), `chord` (left out: half the last one), `profile`, `twist_angle` (left out: 0), `junction_radius` (left out: 15 % of the last chord) |

`profile`, the airfoil at the end of a `guided` tip or a `winglet`, is
`previous` (left out), `root`, an airfoil or a closed sketch profile
`{"sketch": "F3", "region": "r{c1}"}` in a plane parallel to the root. The
guides start at the last station's leading edge and at the end of its chord,
and end equally far out or in one point. Curves that make no wingtip fail the
feature with the reason; numbers that make none are refused. Neither type takes
an `alignment`.

#### Wing edges, skins, joints > Edge stock

| Field of `edges[]` | Meaning |
|---|---|
| `id`, `name` | `e1` to `e499`, each once; left out: Leading Edge or Trailing Edge |
| `side` | `leading` or `trailing` |
| `section` | `fitted` (`width`, `end_width`: the wing's own front or rear part), `triangular` (the same at the trailing edge), `rectangle` (`width` along the chord, `height`), `round` (`diameter`) or `sketch` (`profile`: a closed profile with its origin at the edge, x into the wing and y up) |
| `start`, `end` | over which part of the span |
| `clearance` | between the stock and the ribs; left out: 0 |
| `machining_allowance` | left on every side of the blank it is cut from; the finished part and the ribs do not change. Left out: 0 |
| `material`, `grain` | a material's id; `span` (left out), `chord` or `diagonal` |

#### Wing edges, skins, joints > Lightening openings

| Field of `lightening[]` | Meaning |
|---|---|
| `id`, `name` | `l1` to `l499` |
| `ribs`, `exclude` | the rib groups' ids (left out: all); ribs without them, by their keys (`r1:root`) |
| `shape` | `round`, `ellipse`, `rounded_rectangle` (`corner_radius`), `outline` (`corner_radius`: along the rib's outline between two upright sides) or `sketch` (`profile`, put into the middle of each bay) |
| `chord_start_ratio`, `chord_end_ratio` | the part of the chord they are in |
| `kept` | parts of the chord that stay whole: `id` (`x1`), `start_ratio`, `end_ratio` |
| `edge_width` | the least distance to the rib's outline |
| `web_width` | the least distance to any other opening |
| `maximum_width`, `maximum_height` | of one opening; a longer bay gets several |
| `minimum_size` | one that would be smaller is left out; left out: 3 mm |

## Propeller: a hub and equal blades

| Field | Unit | Meaning |
|---|---|---|
| `plane`, `center`, `at`, `links` | | where the **middle of the hub** lies, as a [cylinder's](#box-cylinder-cone-sphere-torus) base center. The plane is the plane of rotation, its normal the shaft's axis, which points the way the propeller **pulls** |
| `start_angle` | angle | the first blade from the plane's x axis, about the normal; left out: 0 |
| `rotation` | | `clockwise` (left out) or `counterclockwise`, [seen from behind](#the-propellers-axes-and-signs) |
| `used_as` | | `propeller` (left out) or `wind_turbine`, [turned by the wind](#a-wind-turbine-from-propeller) |
| `diameter` | length | the circle the blades sweep, **their tips included** |
| `count` | whole number | the blades, 1 to 60 |
| `hub_diameter`, `hub_length` | length | the hub, a cylinder, half its length on either side of the plane |
| `bore_diameter` | length | a round bore along the shaft, less than 0.98 of the hub's; left out: none |
| `profile` | | the airfoil of every airfoil station without one of its own |
| `stations` | | two to 40, from the hub outward; below |
| `pitch` | length | a constant geometric pitch, above 0; left out: the stations' `blade_angle` |
| `twist_axis_ratio` | share of the chord | the point of every airfoil on the blade's axis, about which the blade is twisted, 0 the leading edge, 1 the trailing edge; left out: 0.25 |
| `trailing_edge` | | of every airfoil: `standard` (left out), `sharp`, or `custom` with `thickness`, the same at every station |
| `tip` | | how the blade ends; left out: `flat` |
| `least_thickness` | length | the blade is nowhere thinner, its trailing edge and its tip included, but in its round nose (for a printed blade); left out: as thin as its sections |
| `transition` | | the blade growing towards the hub: `length` from the hub's surface, `growth_ratio` 1 to 3 the size there |
| `blend_radius` | length | rounds the edges between the hub and the blades of one joined solid; with half the root's height along the shaft it must be less than half the hub's length |
| `output` | | `joined` (left out), `separate` or `single_blade` |
| `operation`, `participants` | | as a cylinder's; `separate` only makes new bodies |

A **station**:

| Field | Unit | Meaning |
|---|---|---|
| `id` | | `s1`, `s2`, …: what the station's parameters are named after (`stations[s4].chord`). It stays through every edit; a station sent without one gets the next free number |
| `name` | | what messages and the panel call it |
| `radius` or `radius_ratio` | length, or share of the outer radius | from the shaft's axis: one of the two. A share moves with the diameter, a radius stays |
| `section` | | `circle` with `diameter`; `ellipse` with `chord` and `thickness`; `airfoil` with `chord` and optionally a `profile` of its own; `plate` with `chord`, `thickness` and optionally `camber_ratio` (left out: flat) at `camber_position_ratio` of the chord (left out: 0.5) |
| `blade_angle` | angle | without a `pitch`, of every station that is not a circle; less than 90° either way |
| `sweep` | length | how far the section lies behind the blade's straight axis in the plane of rotation, against the way the blade moves; negative: ahead. Left out: 0 |
| `lean` | length | how far it lies along the shaft, the way the propeller pulls; negative: the other way. Left out: 0 |

## Fan: axial, ducted and blower

| Field | Unit | Meaning |
|---|---|---|
| `kind` | | `axial`, `ducted` or `blower`; a part of another kind is refused |
| `plane`, `center`, `at`, `links` | | where the **middle of the hub** lies, of a blower the wheel's back, as a [cylinder's](#box-cylinder-cone-sphere-torus) base center. The plane's normal is the shaft and points to **where the air comes from**, the front |
| `start_angle` | angle | the first blade from the plane's x axis. The housing keeps to the plane's axes |
| `rotation` | | `clockwise` (left out) or `counterclockwise`, seen from behind as [a propeller's](#the-propellers-axes-and-signs) |
| `diameter` | length | the rotor's outermost circle, a tip ring included; of a blower the wheel's |
| `count` | whole number | the blades, 1 to 60 |
| `hub` | | `plain` with `diameter`, `length`; `cup` round a motor, with `inner_diameter`, `depth`, `wall`, `open` (`front` or `back`); `spinner` with `diameter`, `length`, `nose_length` and `nose` (`elliptical`, left out; `parabolic`; `conical`) |
| `bore` | length | the shaft's hole: `diameter`, and for a D-shaped shaft `across_flat`, from the flat to the round side |
| `screws` | | holes in the hub: `count` (1 to 24), `circle_diameter`, `diameter` |
| `spacing_angle` | angle | unevenly spaced blades: how far the one that is moved most stands from its even place; four blades or more. Left out: evenly spaced |
| `profile`, `stations`, `pitch`, `twist_axis_ratio`, `trailing_edge`, `least_thickness`, `blend_radius` | | the blades of an axial or a ducted fan, as a propeller's. `radius_ratio` is a share of half the `diameter`. `profile` only where an airfoil station has none of its own |
| `tip` | | as a propeller's; left out: `cylindrical`, along the opening |
| `ring` | length | a ring that joins the tips: `width` along the shaft, `thickness` inward from the `diameter` |
| `tip_gap` | length | between the rotor and the opening of its housing. The opening follows `diameter` and this |
| `frame`, `mount` | | [an axial fan's housing](#a-fans-housing) |
| `duct`, `nozzle`, `stator`, `wires` | | a ducted fan's |
| `wheel`, `scroll`, `ears` | | a blower's |
| `leave_out` | | bodies that are not made: `rotor`, `housing`, `lid` |
| `operation` | | `new_body` or `new_component` |

#### Feature definitions > loft > Loft sections

`sections`: two or more, in order, each listed once (`section 2: it is
listed more than once`):

- `profile`: a sketch region (`link`: the occurrence it was picked at, for
  a sketch of another component).

- `profile_curves` (`{"type": "profile_curves", "entries": [...]}`): the
  area of one closed profile of sketch curves of one sketch or several, cut
  at their joins and assembled as `extrude`'s `profile_curves` are
  ([Curve portions and profiles across
  sketches](sketch-projections.md#curve-portions-and-profiles-across-sketches));
  two areas are refused (`a loft section of curves is one closed profile of
  them`); a section as a `profile` is, its holes too.

#### Feature definitions > loft > Loft end conditions

Which condition fits which section: `direction` a profile, a
`profile_curves` section or sketch curves; `tangent` a face or a chain of
edges; `smooth` a face; `point_sharp` and `point_tangent` a point;
`perpendicular` anything but a point; `free` any. Otherwise: `the start
condition direction does not fit a chain of a body's edges` at an `edges`
section, else `the start condition tangent does not fit a curves section`
(the section's kind: `profile`, `face`, `point`, `curves`, `edges`, `curve
feature`; `curve` for a point condition at a section that is not a
point: `the start condition point_tangent does not fit a curve section`).
A `perpendicular` end's `face` whose body or face is not there is refused
(`the start condition's face: …`).

### Pulleys > pulley

| Field | Value |
|---|---|
| `kind` | `toothed` (a pulley), `idler` (smooth, for the belt's back or as a tensioner), `toothed_idler` (teeth on a bearing bore) |
| `profile` | `gt2_2mm`, `gt2_3mm`, `htd_3m`, `htd_5m`, `t5`, `xl`: needed with teeth; optional for an `idler` (the belt's pitch, and the check that two pulleys share a belt) |
| `plane`, `center` | where the axis meets its plane (the plane's normal), in the plane's coordinates. Not with `belt_with` |
| `at` | placed by picked geometry instead of `plane` and `center` ([The `at` placement](#the-at-placement)) |
| `angle` | turns the pulley about its axis: tooth 1 is centred on the plane's x axis without it; the keyway and the first set screw lie in this direction. Not with `belt_with` (refused: `belt_with.angle` places the pulley, its teeth then start on that plane's x axis) |
| `teeth` | the toothed kinds' number of teeth: whole, from the profile's minimum (12 for HTD 5M, 10 for the others) to 1000 |
| `diameter` | an `idler`'s running diameter (instead of `teeth`) |
| `belt_width`, `clearance` | mm; the toothed (running) width is `belt_width + clearance`, the clearance 1 mm without it |
| `pitch_correction` | mm added to the outside diameter (a pitch-diameter correction, e.g. for backlash), at most a quarter of the pitch either way; 0 without it. The belt's values keep the nominal pitch diameter |
| `flanges` | `sides` (`none`, `one`, `both`; `both` without it), `diameter` (more than the outside diameter; optional: without it the outside diameter plus, all round, the profile's groove depth and 1 mm, MitCad's default; the outside diameter plus 2 mm without a profile), `thickness`. One flange lies on the plane's side, away from the hub |
| `hub` | `diameter` (optional: without it the bore (a seated pulley's too) plus a wall all round of 2 mm, or of a set screw's tap drill when that is more; half the root diameter without a bore, at least two walls), `length`: after the toothed part and the second flange, away from the plane |
| `bore` | `{"type": "plain", "diameter": d}` or `{"type": "thread", "thread": {"designation": "M8x1.25"}}` (the size's minor diameter, its tap drill), through the whole pulley; it stays 0.5 mm inside the groove bottoms (an idler's running face) with its keyway |
| `keyway` | a DIN 6885-1 (form A) keyway in a plain bore of 6 to 230 mm, at the pulley's `angle` |
| `set_screws` | `count` (1 to 4, 90 degrees apart from `angle`), `thread` (a tap drill of that size, radial from the axis through the hub; listed as cosmetic threads by `threads`), `position` (mm from the hub's outer end along the axis; the hub's middle without it). Needs a hub |
| `belt_with` | `{"pulley": "F3", "center_distance": 80, "angle": <angle>}`: in the plane of an earlier pulley feature of the same component, at `center_distance` from its centre in the direction `angle` (from its plane's x axis; 0 without it), for one belt round both. The two share the belt profile (an idler without one takes the other's); their pitch circles must not overlap. A pulley placed on its own shaft has a [belt check](#belt-drive) instead |
| `belt_check` | `{"pulley": "F3"}`: the belt with an earlier pulley feature checked, kept with the definition ([Belt Drive](#belt-drive)); it places nothing and changes no geometry |
| `seat` | on a shaft instead of `plane` and `center` ([Seats on shafts](#seats-on-shafts)): the pulley's plane (where its first flange starts) at the seat's offset along the shaft, running along the shaft from it; not with `belt_with` (a pulley running with a seated one lies in its plane). Without `bore` the bore is plain, the shaft's diameter plus `bore_clearance`, and follows the shaft (a `keyway` in it too); a `thread` bore stays the thread's; a plain `bore` of its own is refused on a body's shaft |
| `bore_clearance` | mm added to the shaft's diameter for a seated pulley's plain bore (0 without it; a printed fit 0.2, say: the [printed fit parameter](printing.md#printed-fit-parameters) `shaft_bore_clearance`); only with `seat` or `at` and without `bore` |
| `operation`, `participants` | as an extrusion's |

| Query | Fields | Result |
|---|---|---|
| `pulley_values` | `uid` (a pulley feature) or `def` (a definition as `add_feature` takes it, without `type`; [printed fit parameters](printing.md#printed-fit-parameters) named in it are evaluated at their defaults); `belt_lengths` (optional: catalogue belt lengths in mm) | `kind`, `tooth_width` (the toothed width), `length` (along the axis); `bore_diameter` (given, or a seated or placed pulley's from its shaft at the timeline marker, with `shaft_diameter` and the `seat` as `seat_frame` gives it); `flange_diameter` and `hub_diameter` (given or worked out, with flanges and a hub) and `computed` (those worked out, so that a panel shows them as computed until one is typed); with a profile `profile`, `pitch`, `pitch_line_offset`, `min_teeth`; the toothed kinds' `teeth`, `pitch_diameter`, `outside_diameter`, `root_diameter`; an idler's `diameter` (and `outside_diameter`); `section_area` (the toothed or running section's, without bore and flanges); with `belt_with` `center_distance`, `mate` (the other pulley's uid), `belt_length` (the belt's pitch length), `wrap_angles` (on the smaller and the larger pulley), `belt_teeth` (belt_length / pitch, with a profile), `teeth_in_mesh` (whole teeth on the smaller toothed pulley), `catalogue_length` (the nearest of `belt_lengths`, only when given); with a kept `belt_check` (by `uid`, as built) `belt_check`: `belt_check`'s answer for the two pulleys with `pulley`, or `{"pulley", "error"}` when the check cannot be made (not built, other components, not parallel, no shared belt), its catalogue `belt_lengths` of the query, else the library's or whole teeth as `belt_drive`'s; `error` when the values make no pulley or no belt |

### Placement by picked geometry > Belt Drive

| Query | Fields | Result |
|---|---|---|
| `belt_drive` | `first`, `second` (`at` placements, or seats with their link as `gear_pair`'s), `ratio` (z2 / z1), `profile` (`gt2_2mm`, `gt2_3mm`, `htd_3m`, `htd_5m`, `t5`, `xl`); optional `belt_lengths` (catalogue pitch lengths, mm), `whole_teeth` (false), `min_teeth` (the table above), `max_teeth` (150; at most 1000: a larger one, meant as "no limit", is refused with `max_teeth must be at most 1000 teeth, got …`; the search stops anyway at the first tooth count whose pulleys no longer fit between the axes), `min_teeth_in_mesh` (6), `ratio_tolerance` (0.02), `belts` (the nearest belts per candidate, 3), `limit` (20) | `center_distance` (`C`), `axial_offset`, `warning` (as `gear_pair`'s: the axes pointing opposite ways, else `… put the pulleys in one plane so that they run in one belt's plane`), `catalogue` (`given`, `library` or `whole_teeth`), `candidates`: `teeth` (`[z1, z2]`), `ratio`, `ratio_deviation`, `pitch_diameters`, `belt_length` (the pitch length at `C`), `teeth_in_mesh` (on the smaller pulley), `belts` (`length`, `teeth`, `center_distance`, `travel`, `fit`, and for a library belt `library`, `name`, `width`; the smallest travel first), `travel` and `fit` (the first belt's), `first` and `second` (`kind`: `toothed`, `profile`, `teeth`); an error when the axes are not parallel |
| `belt_check` | `pulleys` (two pulley features of one component, as built), optional `belt_lengths`, `whole_teeth` (false), `belts` (3) | the same check for a pair of pulleys already made, from their axes as built (their mount frames `bore`): `center_distance`, `axial_offset`, `warning` (as `belt_drive`'s, the opposite axes included), `belt_length`, `belt_teeth`, `wrap_angles`, `teeth_in_mesh`, `catalogue`, `belts` with their `travel` and `fit`, `fit` (the first belt's); an error when the pulleys share no belt (different profiles, overlapping pitch circles) or their axes are not parallel |

### Feature definitions > sheet_flange

| Field | Meaning |
|---|---|
| `body`, `boundary` | The sheet body and the straight free edge the flange is on. |
| `angle` | The signed bend angle, nonzero, less than a full turn either way. |
| `length` | `{"mode", "value"}`: `tangent`, `inner`, `outer`, `outer_tangent`; `to` for a picked end. |
| `position` | `bend_line` (the default), `inside`, `outside`, `side_tangent`, `edge`. A Fold's `bend_end` is refused. |
| `radius` | The inside radius in place of the rules'. |
| `offsets`, `width` | `{"start", "end"}`, or `{"type": "middle", "before", "after", "root"?}` / `{"type": "between", …}`. |
| `relief` | The bend relief in place of the rules' `bend_relief`. |
| `hem` | A hem form ([hem forms](#flange-hem-forms)). |
| `allowance` | The bend's own allowance in place of the rules'. |
| `boundaries` | Further straight edges after `boundary`: one wall on each, all with the flange's `angle`, `length`, `position`, `radius` and `relief` ([several edges](#flange-several-edges)). |
| `corner_gap` | The gap at the corners of a flange on several edges, or between its wall and an existing flange's wall it meets; a length, an expression allowed; left out: the sheet's thickness. |
| `miter` | How two walls meet at a corner: `bisect` (the default), `earlier_runs_past`, `later_runs_past`. |
| `corner_miters` | `[{"edges": [0, 1], "miter": …, "shape"?: …}]`: one corner's miter (and shape) in place of `miter` (and `corner_shape`). |
| `corner_shape` | `miter` (the default), `trim_to_bend`, `weld_gap`, `diagonal`, `trim_walls_to_bend` ([corner shapes](#flange-corner-shapes)). |
| `corner` | `open` or `half_open`: the joint a wall closing against another wall of the sheet makes; left out, the wall's end is free ([closing wall](#flange-the-joint-of-a-closing-wall)). |
| `profile` | A sketch before the flange whose closed region on the bend line is the wall's outline ([profile sketch](#flange-profile-sketch)). |
| `run` | `true`: the edge is the straight run of the boundary ([run and reliefs](#flange-a-straight-run-and-the-reliefs-at-the-edges-ends)). |
| `relieve_ends` | `true`: the bend relief at each end where the panel goes on along the bend line. |
| `keep_width` | `true`: beside a side of the panel that leans outward the wall keeps the edge's own width ([a wall that keeps the edge's width](#flange-a-wall-that-keeps-the-edges-width)). |
| `length.to`, `angle_from`, `width` `between` | Sizes from picked geometry ([picked sizes](#flange-sizes-from-picked-geometry)). |
| `length.to_point`, `width.from_point`, `width.to_point` | `true`: the joint origin picked beside it is read as a point, not as its plane ([picked sizes](#flange-sizes-from-picked-geometry)). |
| `boundary.at` | A point on the picked stretch of an edge in several pieces ([an edge in pieces](#flange-an-edge-in-several-pieces)). |

#### Feature definitions > sheet_flange > Flange: profile sketch

A `sheet_flange` may take `profile`, a sketch before it whose closed region
on the bend line is the wall's outline instead of the rectangle of
`length`, `offsets` and `width`. The sketch is read in the wall's own
sketch frame (`crate::sheet::folded::flange_profile_frame`): its origin on
the wall's root line (the bend's moving tangent line) at the middle of the
selected boundary, `x` along that line (against the boundary's canonical
axial direction `e`) and `y` along the wall away from the bend, on the
wall's front surface. Its `x` axis is the bend line:

- the wall is the one region of the sketch with a straight side on the
  bend line and its material above it (holes in it stay holes; regions
  away from the line are not used). That side, drawn by one line or by
  several in a row, is the bend's span: it lies within the boundary (from
  `-L/2` to `L/2` for a boundary `L` long), and the flange's `offsets` are
  where it leaves the boundary free, with the reliefs a flange with offsets
  gets;

- the rest of the outline may slant, taper, curve (lines, arcs, circles,
  ellipses and splines) or pass the boundary's ends beside the bend (an
  overhang, as a width from the middle makes one; it starts at the bend's
  moving tangent line);

- the outline's curves name the wall's edges (`{"type":"sketch",
  "sketch":"F5","segment":…}`), its side on the bend line is the flange's
  generated curve 53, as the rectangular wall's root.

The flange keeps one bend: a `profile` takes no `offsets`, `width`, `hem`,
`corner` or `run` (refused in words), and its `length` is not used. A
region across the bend line, none or more than one with a side on it, a
side on the line in more than one place, or one past the boundary's ends is
refused in words without ids, as `The flange's profile crosses the bend
line; the wall's outline must stay on the wall's side of it.` Editing the
sketch updates the flange, Unfold and the Flat Pattern; the profile's 2D
outline is used wherever the sketch lies.

The profile sketch's plane follows the wall: it is a construction plane of
the type `flange_wall` (made by [sheet_flange_profile](#sheet_flange_profile)),
which is the wall's sketch frame above, worked out again at every recompute
from the sheet before the plane and the boundary, angle, radius and
position of the flange whose `profile` is a sketch on it (the first such
flange in the timeline). After the sheet's edge moves (a base sketch's
dimension changed) or the flange's angle, radius or position changes, the
sketch lies on the wall when it is opened and shown; its curves stay where
they are in the wall's frame. Until a flange names the sketch (while a new
flange's profile is drawn) the plane is the frame stored with it. A design
whose profile sketch lies on a fixed construction plane of its own (one no
other feature refers to; designs of older versions) gets the `flange_wall`
plane when it is opened, with the same frame, so nothing moves in the
wall's frame. A flange whose sketch the user put on another plane, so that it
does not lie on its wall, warns `The flange's profile sketch no longer
lies on its wall; Edit Profile in the Flange panel puts it back there.`

#### Feature definitions > sheet_flange > Flange: a straight run and the reliefs at the edge's ends

`"run": true` on a `sheet_flange` of one edge makes its edge the straight
run of its `boundary`: the boundary and the boundaries before and after it
in its loop that continue it in a line and are joined to no other domain (a
face over collinear sketch lines has a wall per line). The flange is then
one bend and one wall along the whole run, its offsets and width measured
along the run (a width from the run's middle), the face cut back along all
of it, as on a body whose edge there is one (the `.f3d` import's flange on
such an edge). A run that is the boundary alone is the plain flange. It is
refused with `boundaries`, a corner gap or miters, a `profile`, and at
position `edge` (the bend needs a setback line to cut back to).

`"relieve_ends": true` gives a flange over its whole boundary (no
`offsets`, `width` or `profile`) the bend relief at each end where the
panel goes on along the bend line (the outline turns away from the
material there, a concave corner, or goes on straight past the end): that
end is an offset end of the relief's width, the relief cut there as at any
offset end, so the bend never meets unbent material. A Tear (`slit`) sets
the end in by its width too and slits the material at the flange's end;
the material between the slit and the corner stays flat (a Tear of no
width: by its clearance). Ends at convex corners stay whole. The `.f3d`
import sets it on its edge flanges (their bend relief). An end beside a
neighbour's Tear slit is no concave corner (the outline turns into the
slit), and `relieve_ends` takes no relief beside an end outside the span:
where the panel's material lies beside the bend's end and a relief there
would reach the seam of a bend with the panel (the neighbour behind its
slit), the end is set in as a concave corner's is, by the relief's width (a
Tear's width too, the slit then at the flange's end and the material up to
the neighbour's slit flat), the relief inside the span. Where the reliefs at
both ends leave no flange, it is refused in words. An end with no bend
beside it is not set in.

#### Feature definitions > sheet_flange > Flange: several edges

A flange on several edges, or with a `corner_gap`, covers each edge whole
with a plain wall: `profile`, `corner`, `offsets` and `width` are
refused, as are Position `edge` and a length that leaves no wall. Of the
hems it takes `flat` and `open`, also at Position `edge`
([hems that meet](#flange-hems-that-meet-at-a-corner)). Every
edit of the edges, the faces they lie on, the length, angle, radius or
position recomputes the miters; Unfold and the Flat Pattern develop the
walls with their gaps. Walls that still meet are refused naming the
flanges: `sheet walls SheetFlange3 and SheetFlange3 (wall 2) pass through
each other. Make the Corner Gap larger, or change the flange's angle,
length or position so that its walls clear each other at the corners.`

#### Feature definitions > sheet_flange > Flange: a lip against a wall across the edge's end

A plain flange on one edge (no `profile`, `hem`, `offsets`, `width`, `run`,
`relieve_ends` or half open `corner`; not At Edge) that meets such a wall
is built the way a flange with a `corner_gap` is; `corner: open` is kept,
as its Inner Length is all it changes. Any other flange is not checked
against such walls. A lip that still passes into a wall (one long enough to
cross the tray) is refused naming the new flange's wall and the wall it
hits, and what to change ([walls that meet](#flange-walls-that-meet-other-walls)).
Test: CLI `sheet_flange_lip`.

#### Feature definitions > sheet_flange > Flange: sizes from picked geometry

A flange's sizes may come from picked geometry. The picks are references
(`features/geom_ref.rs`) read as the flange is evaluated, in the frame of
its (first) edge as the input sheet has it; the flange is then built as one
with those sizes typed, so a pick that moves (a construction plane's offset
edited, a face moved) moves the wall on the next recompute. The picks are
the flange's dependencies (`SheetFlangeDef::picked`). A flange with a
`hem`, a `corner` joint or a `profile` takes none: `A flange with a profile
sketch, a hem or a corner joint takes its sizes from them, not from picked
geometry; type its length, angle and width instead.`

### Feature definitions > sheet_bead

| Field | Meaning |
|---|---|
| `body` | the sheet-metal body |
| `sketch` | a sketch on the front or back surface of one of its flat faces (the bead's face) |
| `curves` | the sketch's lines, arcs and circles: the centre lines. Those meeting end to end make one bead; separate chains are separate beads of the feature |
| `profile` | `round` (default: a circular arc across, at most half as deep as it is wide), `u` (flanks normal to the face, a bottom of radius `width / 2`), `v`, `trapezoid` (flanks at `angle`, a flat crown) |
| `width` | across the bead on its face, between the lips' virtual sharps |
| `depth` | from the face to the crown's virtual sharp |
| `direction` | `out` (default): the face stands out, a rib on its side; `in`: the face is pressed in, the rib on the other side |
| `ends` | `round` (default: the section turned half a turn about the end) or `run_out` (a straight ramp from the face up to the crown) |
| `run_out` | a run-out's length along the centre line between its virtual sharps (default: the width) |
| `angle` | a trapezoid's flank angle to the face (default 60 degrees) |
| `radius` | the inside radius of the bead's bends (default: the rules' bend radius) |

### Commands > sheet_flange_profile

Makes a flange's profile sketch on the wall where the flange puts it (Edit
Profile in the Flange panel), or moves the plane of the profile a
definition names onto the wall. The sketch is the flange's `profile`
([sheet_flange](#sheet_flange), its profile sketch).

For a `def` that has a `profile` already, the command makes that profile's
plane a `flange_wall` plane (a fixed plane of an older design) with its
stored frame where the definition's angle, radius and position put the
wall, in one undo step `Move Plane1 onto the flange's wall`; nothing when it
is such a plane there already. A sketch that is not on a fixed or
`flange_wall` plane of its own is refused. Once the flange is in the
timeline, the plane follows the flange as it is there.

### Commands > add_glue_flap

`def` is a [sheet_flange](#sheet_flange) definition. `add_glue_flap` makes
the flange's profile sketch on its wall
([sheet_flange_profile](#sheet_flange_profile)), turns its rectangle into a
trapezoid (its root along the edge `inset`, default 0, in from each end,
its sides slanting in by `taper` degrees, default 15, 0 to 60) and adds the
flange with that `profile`, one undo step "Glue Flap". The answer has the
flange's `uid` and its `profile`. A taper and inset that leave no flap are
refused in words; a refused glue flap leaves nothing, not its profile's
plane and sketch either. In the application, Glue Flap is offered for
board only ([sheet_process](#sheet_process)).

### Motion links > Motion link feature: motion_link

| `coupling` | Fields | `b` follows `a` |
|---|---|---|
| `ratio` | `ratio` (unitless, not zero) | `b = ratio · a + offset` (mm or radians each) |
| `gear` | `ra`, `rb` (sizes), `internal` | two turns: `b = −(ra / rb) · a + offset` (`+` for an internal, ring gear) |
| `rack_pinion` | `radius` (a size) | a turn and a slide, either way round: the slide travels `radius` per radian |
| `screw` | `lead` (a size) | a turn and a slide (a cylindrical joint's own two, or a revolute joint and a slider): `lead` per turn |
| `cam` | `profile`, `follower`, `tip` | the follower rides the cam's profile ([cam](#motion-link-cams)) |

#### Motion links > Motion link feature: motion_link > Motion link cams

- **`profile`** is a joint origin on the side of `a` that turns: a planar
  face (its outer boundary) or curves of a sketch (`{"sketch": "F3",
  "curves": [...]}`: the profile they bound, the one sharing most of
  them, the largest with none). In the cam's fixed frame (the other
  side's frame) the profile lies square to the axis and turns by a's
  value.

### Flex items > The Flex feature: flex

- `profile`: `{"sketch": "F4", "region": "r{…}"}`, a closed region of a
  sketch before the feature as the section instead of the item's
  `section`, followed when the sketch changes. The sketch's own
  coordinates are the section coordinates above (its origin on the
  route, its y axis away from the surface); where the sketch lies in the
  model does not matter. Saved as a type, its loops become an `outline`.

### Flex items > Flex commands and queries

| Command | Fields | Result |
|---|---|---|
| `flex.add_node` | `flex` (the feature's uid), `at` [x, y, z], `on` or `port` (optional, as a node's; with `occurrence` and `context` for geometry of another component), `twist` (optional, default 0), `place`: `"end"` (default: after the last node, the item grows), `"start"` (before the first) or `{"after": "n2"}` (between that node and the next) | `node` the new id |
| `flex.move_node` | `flex`, `node`, `at` [x, y, z] | the node put there: a free node at the point, an attached one at the point of its face, edge or point nearest to it (its attachment stays) |
| `flex.attach_node` | `flex`, `node`, exactly one of `on` (a reference), `port` (a cap face) or `"free": true` (with `occurrence` and `context` for geometry of another component); `at` (optional: where on the new face or edge; left out, where the node is at present) | the node attached to that instead, or free in space where it is; refused with none or more than one of `on`, `port` and `free` (`flex.attach_node takes one of on, port and free`) |
| `flex.delete_node` | `flex`, `node` | the route goes straight from the node before to the node after; refused when two nodes would not be left (`the item needs at least two nodes; delete the item instead`); no `node` in the answer |
| `flex.set_twist` | `flex`, `node`, `twist` (radians, a finite number) | |
| `flex.set_item` | `flex`, and what changes: `item` (the whole item, as in the definition) or `type` (the id of a [Flex type](#flex-types), copied into the item with its `origin`: a built-in one, or with `library` (`user`, `project`; `project` then the project's folder) one of that library; not both, `flex.set_item takes the item or a type's id, not both`), `profile` (`null`: the item's own section again), `bend_radius`, `bend_radius_edge`, `fixed_length` (values; `null` takes one away, left out leaves it) | no `node` in the answer. MCP refuses the `library` form (it reads a library's folder): a built-in type by its id, or the item written whole |

## Saving a component as a design

- `references`, in timeline order: `feature` and `feature_name` (the
  feature that refers; for made bodies and joints the one outside),
  `kind` (`sketch_plane`, `projection`, `construction`, `body`,
  `made_bodies`, `cut_target`, `joint`, `point`, `axis`, `profile`,
  `path`, `mate`),
  `target` (where it points: an occurrence path's name such as `Plate:1`,
  or the component a feature outside is in), `frozen` (false: left out)
  and `message`, one line for the user (`Sketch2: its projection of
  Plate:1, frozen at its current geometry`; `Move3: its point on Plate:1,
  frozen at its current geometry`).

## Replace Component

- **The other features' picks are re-pointed too**, in both modes: a
  feature outside the old component that picks its geometry through a
  replaced occurrence (a sketch's plane and projections, a derive's
  bodies, construction geometry, a combine's, split's or extrusion's tool
  and object bodies, a sweep's bodies, a move's points and axes, a seat's
  shaft, the axes, path and plane of a Circular Pattern, a Pattern on Path
  and a Mirror of components) keeps its links and occurrence paths, and
  its picks go to the replacement: faces, edges and vertices by name, else by place, as above
  (one face, edge or vertex of the replacement for each old one, shared
  with the joints); bodies, sketches, sketch curves, construction geometry
  and mount frames by the feature map. Which occurrence a pick is seen
  through is the link its feature reads it through, at the place each
  feature type declares (`links_of` in `replace_component/picks.rs`, a
  match that names every feature type): its own link or occurrence path
  (a projection's `link`, a combine tool's or a pattern point's
  `occurrence`, an edge frame's or a body transfer's for the whole
  feature), the one beside its field (`plane_link`, `from_occurrence`,
  `axis_occurrence`, `path_occurrence`, `plane_occurrence`; for the
  `support` of a 3D sketch converted from a planar one its
  `planar.plane_link`, so that plane goes where a planar sketch's goes;
  tests: `core/model-tests/links/src/replace_component_7076_tests.rs`), or
  the map of links by body or feature (`links`, `tool_links`,
  `object_links`, `body_links`, `datum_links`); a link that sees its
  geometry in a [saved Position](assemblies.md#positions-of-an-assembly)
  keeps its `position`; a pick with none is the
  feature's own component's, as its evaluation reads it, and stays; but one
  in the sketch of the feature's linked profiles (a surface sweep's
  `curves`, the axis of a revolution, a path) is read through the profiles'
  link, and goes where they go. So a
  feature that sees the component both through the occurrence replaced
  and through one that keeps it (This one; a sketch projecting a face of
  each) has the picks through the replaced occurrence re-pointed and the
  others kept, each told by its own link; nothing is refused for it. A
  pick through an occurrence that keeps the old component stays. Each
  pick re-pointed or marked is a row of `references` (`slot` the
  feature's field: `projections 1`, `plane`, `bodies 2`). Unmatched, it
  is marked, and the feature stays and fails on the timeline (a
  projection is lost) until it is given other geometry:
  - a face, edge or vertex becomes one on the replacement that no face
    is (`F12:replaced(F7:import(3))`); a Flex item whose end was at such a
    face (`port`) stays where it was and warns that the end is gone. So does
    one whose end was at a face the replacement matches with a face that is
    no end of a pipe or of a Flex item (an imported body's): only that `port`
    is marked, other picks of the face go to the match, and its row says so
    ("the replacement's face there is not an end of a pipe or of a flex item;
    it stays, marked as broken, until it is given new geometry");
  - a body becomes a body of the replacement that is not there, one for
    each body (`BodyUid::missing`, `core/model-base/src/ids.rs`: indices
    counted down from 4294967294, which a design file reads back); the
    feature's error says it in words (`it uses a body of a replaced
    component that the replacement does not have; give it another
    body`), not with the number;
  - a sketch, sketch curve or point, construction geometry or mount frame
    the feature map finds nothing for becomes a face of the replacement's
    first body that no face is (`{"body": "F12.b0", "face":
    "F12:replaced"}`), keeping its own link. A field that takes no face (a
    line's, a point's) gets the edge between that face and itself instead
    (`{"body": "F12.b0", "edge": "E{F12:replaced|F12:replaced}"}`), each
    field by itself, so a feature may name one frame both as a plane and as
    a point; a path (a Pipe's, a Sweep's, a Loft's center line, a plane's or
    a point's along a path, the curve an end of a Curve on Face meets) gets a
    path along that edge (`"edges": [...]`), and so do the `curves` of a
    surface sweep ([Surface sweeps](sweeps-surfaces.md#surface-sweeps)),
    which fails with `the curves it sweeps are on a sketch of a replaced
    component that the replacement does not have; give it other curves`. A
    point of a 3D sketch attached to such geometry (a construction point, a
    sketch's point, the start, middle or end of a curve) gets the vertex of
    that face alone (`{"body": "F12.b0", "vertex": "V{F12:replaced}"}`), its
    own link kept: the 3D sketch fails with `the source of an attachment: the
    component it was on no longer has it; attach the point to another one`
    (`sketch3d.replace_reference` gives it one). A Move/Copy's start or target frame
    ([Coordinate System to Coordinate
    System](solid-features.md#coordinate-system-to-coordinate-system)) takes
    the marker face. A projection of a sketch's or construction geometry
    (a datum; also one that a sketch turned into a 3D sketch keeps) becomes a
    projection of that face (its `source` the face, its
    `body` beside it), a sketch's plane on construction geometry a plane on that
    face, and a link a map by feature kept (`datum_links`) moves to the map
    by body (`links`) under that body; a Pipe or a Loft has no such map, and
    the link goes. The path of a Pattern on
    Path of components becomes a path along an edge of that body that no
    edge is (`{"body": "F12.b0", "edges": ["E{F12:replaced|F12:replaced}"]}`):
    the pattern fails with `its path is on a sketch of a replaced component
    that the replacement does not have; give it another path`. Its row says so
    in words ("the replacement has no sketch geometry that matches it; it stays,
    marked as broken, until it is given new geometry");
  - a profile, which has no place for a face or an edge, names a sketch no
    design has (`FeatureUid::MISSING`, `core/model-base/src/ids.rs`), its
    link gone and its region or curves kept: a region (`{"sketch":
    "F18446744073709551614", "region": "r{c5,c6}"}`; the `profiles` of an
    Extrude, a Revolve, a Sweep, a sheet feature and the others that take
    them, a Cell Grid's `keepouts`, a Loft's `profile` section, a Flex item's
    profile, the `boundary` of a Rectangular Pattern), an entry of
    `profile_curves` (a Sweep's, a Loft's section's) and a Loft's section of
    a sketch's or a curve feature's curves. The `curves` beside marked
    `profiles` are marked so too, both being of one sketch. The feature
    fails with `its profiles or curves are of a replaced component and the
    replacement does not have them; give it others`; its panel opens without
    them;
  - a mark no longer says which sketch or point it was, so two picks may get
    equal marks: two sections of a Loft, two points of a Sweep
    (`profile_points`), a profile and a keep-out of a Cell Grid. Both stay,
    and are not taken for one picked twice, which is refused as ever. Marks
    of two bodies' faces or edges may go to one body of the replacement: two
    `sources` of a Reference Faces or Reference Edges on it stay likewise.
    And one of a body whose other faces matched may go to another body: a
    Curve on Face over several faces stays with them on two bodies;
  - the mate of a hub's Shaft Spline (`slot` `mate`) goes to the
    replacement's shaft spline by the feature map; a spline that mates
    itself is no counterpart. Without one, `mate` names a feature of the
    replacement that is no spline, its `mate_link` kept, and the hub's
    spline fails in words (`the component it mates with has no such
    spline: pick the shaft's spline`) until it is given another mate. The
    mate of a hub's keyway goes to the replacement's keyway likewise; a
    ring's groove is no counterpart of a keyway;
  - a pick into a component inside the replaced one that has no
    counterpart is marked likewise, its link cut at the replaced
    occurrence;
  - an origin plane, axis or point of a component inside the replaced one
    goes to that of the replacement's component paired with it, whether
    that has bodies or not: the definition stays, the link or path goes
    through the new component ("its origin plane is that of the
    replacement's component of the same name"). Such an origin is one a
    construction plane links in its `origin_links` ([Planes from
    another component's origin](construction-measure.md#planes-from-another-components-origin)),
    and one read through the link or occurrence path beside its field or
    its object's own: a sketch's `plane` (`plane_link`), a projected
    `datum`, a move's axis, points, pivot point and frames, the axes of a
    Circular or Rectangular Pattern of components with what the latter
    measures `from` and `to`, the plane of a Mirror of components, a point
    of a Pattern at Points. Without a counterpart it is marked: a plane as
    a face of the replacement's first body that no face is, an axis or a
    point as an edge that no edge is (`{"body": "F12.b0", "edge":
    "E{F12:replaced|F12:replaced}"}`), a projection as above; its path is
    cut at the replaced occurrence, and its link in `origin_links` goes to
    `links` under that body. It is never read from the replacement's own
    origin. An origin of the replaced component itself stays as it is,
    without a row, as a joint's does. Tests:
    `core/model-tests/links/src/replace_component_origins_7081_tests.rs`
    (construction planes) and
    `core/model-tests/links/src/replace_component_origin_paths_7089_tests.rs`
    (patterns, mirrors, moves and sketches).

## Mount Component

| Query | Fields | Result |
|---|---|---|
| `build_mount_holes` | `component`, `face` (optional), `like` (optional, a hole pick) | `holes`: the round hole faces of the face whose axes cross it square and open on it, each once, with `centre` (the component's coordinates), `world` (where the component is first placed), `diameter`, `edge` (the rim on the face) and `face`; a slot once with `slot: true`, `face` one of its walls and no `edge`; with `like`, those of its diameter (within 0.01 mm): picking one hole offers all holes of its size. `count`; `setup` (whether the component has its mount setup: a face frame and a hole frame with a diameter); without `face` only `setup`, with no holes |
| `build_mount_preview` | `build_mount`'s fields; `setup` (`{face, holes}`: the picks `build_mount_setup` would take, for a component without its setup) | what `build_mount` would do, nothing changed: `component`, `name`, `target` and `target_name` (the component it goes on), `profile`, `side`, `from` and `offset` (null on a flat face), `on_face`, `holes_in`, `holes_in_assembly`, `holes_note`, `blocked` ([Mount Component on a flat face](#mount-component-on-a-flat-face)), `face`, `from_ends` (`{a, b}`: where the profile's end A and end B are), `lift`, `placement` (`origin`, `x`, `y`, `z` in the design), `holes` (each `frame`, `diameter`, `kind`, `size`, `drill`, `thread`, `depth`, `over_slot`, `at`, `screw_length`, `crossings`, `hardware`, `rivet_nut`, `existing`, `fit`), `warnings`; `moved` and `occurrence` for a component in the design; `copies` with `repeat` ([The preview](#the-preview)) |
| `build_mounts` | none | `mounts`: each mounted component with `component`, `name`, `occurrence`, `joint`, `adds`, `features`, `mount`, `out_of_date`, `message`, `hardware`, `set`, `operation`, `operation_kind`, `breaks_spacing`, `setup`, `component_features`, `copied`; `count` ([The mounts listed](#the-mounts-listed)) |

## Paths on another component

A Pipe's path, a Sweep's (and a Surface Sweep's) path, guide rails and
auxiliary curve, and a Loft's centre line, rails and auxiliary curve may
run along curves of another component: a curve feature (`{"feature":
"F12"}`, a linked skeleton's Curve Through Points among them), a 3D
sketch's curves (`{"spatial_sketch": "F8", "curves": [...]}`) or a
sketch's curves. Each such sketch or curve feature is named, with the
occurrence it was picked at, in the feature's `datum_links`, as a Curve
on Face's ends ([Curve on Face's ends at other components'
curves](sketch-3d.md#curve-on-faces-ends-at-other-components-curves)) and
a construction feature's datums are:

- A Sweep's `profiles` region and a Loft's `profile` section of another
  component's sketch, given without a `link` of their own beside a path
  that `datum_links` links to the same sketch, get that link when the
  feature is added or edited, and when a design saved so is opened: the
  region lies where the design shows the sketch, as the path does, a
  surface sweep's `curves` beside it too, and the `feature` query shows the
  `link` on the region. From then on it is the region's own link. A
  region of the feature's own component's sketch gets none and stays where
  it is, also where a path runs along that sketch seen at another
  occurrence of the component. A loft that would have one region as two
  sections so is refused (`section 2: it is listed more than once`); a
  design saved with one opens, both sections at the one place.

- Where a Sweep or a Loft takes more of a linked sketch than a path (a
  Sweep's `curves`, `profile_curves` and profiles without a `link` of
  their own, a Loft's sections of the sketch), Save Component as Design and
  Edit in Place copy the sketch where the link shows it, as they copy the
  sketch of an extrusion's profiles ([Profile links through copies, moves,
  saves and
  replacements](sketch-projections.md#profile-links-through-copies-moves-saves-and-replacements)):
  the feature picks its path and all of these in the one copy, without a
  link, and `references` lists a `profile` and a `path`. Features that read
  a sketch through the same link take the same copy. A wall named after the
  sketch's curves (`F5:side(s4.c1)`, a profile of curves of several
  sketches) is named after the copy's in the features after it. A 3D
  sketch, a curve feature, or a sketch on a curved face cannot be copied:
  the feature stays as it is and both are listed as left out with the
  reason (`… : its profiles of Frame:1, left out: only a 2D sketch can be
  copied`).

#### Import and export > .f3d import with the timeline > Dump IR features and their MitCad definitions

| IR `objectType` | MitCad | Fields |
|---|---|---|
| `FilletFeature` | `fillet` | each `edgeSets[]` item a set: `ConstantRadiusFilletEdgeSet` → `constant` (`radius`), `ChordLengthFilletEdgeSet` → `chord_length`, `VariableRadiusFilletEdgeSet` → `variable` (`startRadius`, `endRadius`; `midRadii` with `midPositions` → `mid`), an asymmetric set (`offsetOne`, `offsetTwo`, `isFlipped`) → `asymmetric` (`distance1`, `distance2`, `flip`; `offsetOne` on the face on the left of the file edge's direction, the other face with `isFlipped`, the other way round a guess the history may pick); `continuity` Curvature (or legacy `isG2`) → `curvature` with `tangencyWeight` → `tangency_weight`, except on an asymmetric set, which the file rounds with the conic whatever its flag says (that reading only after the conic ones, as a guess); `isTangentChain` → `tangent_chain`; `isRollingBallCorner` → `rolling_ball_corners`; entities that are faces → `faces`, a feature → its faces. a variable set takes `"law": "natural"` and, as one edge without a tangent chain, the `start_vertex` at the file edge's start point; a set with mid radii is matched within the plain tolerance. G2 and asymmetric sets and setback corners follow MitCad's own conventions, so they are matched against the history within 0.5 %; what the kernel cannot build falls back |
| `ChamferFeature` | `chamfer` | `EqualDistanceChamferEdgeSet` → `equal_distance`; `TwoDistancesChamferEdgeSet` → `two_distances` with `reference_face` = the face left of each edge (sets split by face), `isFlipped` → `flip`; `DistanceAndAngleChamferEdgeSet` → `distance_angle` with `reference_face` = the face right of the edge, `isFlipped` → `flip`; `cornerType` `ChamferCornerType`, `MiterCornerType`, `BlendCornerType` → `corner` `chamfer`, `miter`, `blend` (miter and blend matched within 0.5 %) |
| `ShellFeature` | `shell` | `inputEntities` faces → `faces`, a body → none; `insideThickness`, `outsideThickness`, `isTangentChain`, `shellType` RoundedOffset → `rounded` |
| `DraftFeature` | `draft` | `inputFaces` → `faces` (one feature per body), `plane` (a planar face or a plane) → `plane`, `draftDefinition.angle` → `angle`, `isTangentChain` → `tangent_chain`; `flip` for a face (the `.f3d` file pulls out of the material) or `_ipt_flip` (the `.ipt` decoder's, from the pull direction it read), the other way a guess after it; a second angle and a parting-line draft about one face as guesses; a zero angle, several neutral faces or parting faces → fallback |
| `OffsetFacesFeature` (Press Pull) | `offset_face` | `faces` (one feature per body), `distance` |
| `DeleteFaceFeature` | `delete_face` | `deletedFaces` by their names (one feature per body); the faces are found among the replay's by a point on them |
| `ReplaceFaceFeature` | `replace_face` | `targetFaces`: a construction plane → `plane`, one face → `face` (a planar face of a body the replay lacks → a fixed plane), all faces of one body or a body → `body`. Dumps do not record the faces replaced (`sourceFaces` or `inputFaces` are read when a dump has them): the history gives them, the faces of the body the next state changed whose points are not on its faces in that state; listed in full with `tangent_chain` false. Matched against the history within 0.5 %; without a history, or with a target the replay lacks (a curved face of a surface body), fallback |
| `SplitBodyFeature` | `split_body` | `splitBodies` → `bodies`, `splittingTool` → plane / face / body / sketch (a plane the file does not keep comes with the geometry it kept), further tools of the file's selection (`splittingTools`) → `more_tools`, `isSplittingToolExtended` → `extend`; IR body names after the step name the pieces |
| `RemoveFeature` | `remove_body` | `itemToRemove` (a body) → `bodies`; the body leaves the history's states from the replay's on |
| `SplitFaceFeature` | `split_face` | `facesToSplit` (a point on each piece) → `faces` (one feature per body), `splittingTool` (a sketch, a construction plane or a face) → `tool`; without the faces the history gives them, else fallback |
| `CombineFeature` | `combine` | `targetBody` → `target`, `toolBodies` → `tools`, `operation` (Join/Cut/IntersectFeatureOperation), `isKeepToolBodies` → `keep_tools` (tools consumed: the history's copies of them are left out from the combine's state on); `isNewComponent`: the combine goes into the component the import puts the item in |
| `MirrorFeature` | `mirror` | `patternEntityType` + `inputEntities` → `objects` (Faces → faces of one body, Features, Bodies; not Occurrences), `mirrorPlane` (origin `XY`/`XZ`/`YZ` → origin plane; other construction planes → a fixed plane from `geometry`; face fingerprint → face), `isCombine` → `combine` (the stream decoder's, then the other way as a guess; not given: separate copies, then joined), `patternComputeOption` → `compute` |
| `RectangularPatternFeature` | `rectangular_pattern` | `directionOne/TwoEntity` → axes (origin X/Y/Z, edge, fixed from `directionOne/Two` when the entity is null or a sketch line), `quantityOne/Two`, `distanceOne/Two`, `isSymmetricInDirectionOne/Two`, `patternDistanceType` (Extent/Spacing), `patternComputeOption`, `suppressedElementsIds` → `suppressed_elements` matched by `outputs.patternElements[].transform`; without directions (the oldest item version) the history checks guesses: direction one along an origin axis, two across it at 90°, 60° or 120°, both symmetric or not (`core/import/docs/f3d-history.md`). For this and the circular and path patterns, tapped holes among the features come with their threads, then (inferred) without them: a pattern whose copies the file keeps as plain bores |
| `CircularPatternFeature` | `circular_pattern` | `axis` (a sketch circle or arc: the axis through its centre, the line the stream decoder's `_f3d_axis` gives where the sketch faces the other way; an axis entity not found: that line), `quantity`, `totalAngle` → `angle`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds` |
| `PathPatternFeature` | `path_pattern` | `inputEntities` → `objects`, `path` (one sketch curve → `{"sketch", "curve"}`, lines and arcs of one sketch → `{"sketch", "curves"}`; edges are not translated), `quantity`, `distance`, `patternDistanceType`, `startPoint` → `start`, `isFlipDirection` → `flip`, `isOrientationAlongPath` → `along_path`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds`. The stream decoder gives the flip, orientation and symmetry, and instead of `startPoint` the patterned objects' centre → `start_point`; a pattern of features that made no body → `combine`. Where a flag is not given: the default, then the other way as a guess the history checks ([core/import/docs/f3d-history.md](../../../import/docs/f3d-history.md#path-patterns-mitcad468)) |
| `MoveFeature` | `move` | bodies of `inputEntities`; `transform` (rigid, cm) → `free` matrix, or `moveFeatureDefinition` (`TranslateXYZ`, `TranslateAlongEntity`, `Rotate`, `PointToPoint`, `PointToPosition`) to keep it editable; moves of faces are unsupported |
| `CopyPasteBody` | `move` with `copy: true` | `sourceBody` (decoded from the file's item inputs), an identity `free` move; a cut and paste into another component is not translated, and one whose body the file lost keeps the cached result |
| Align (not in the API) | `move` (`free`) or `align` | |
| `ScaleFeature` | `scale` | `inputEntities` (bodies), `point` (origin point → origin, vertex, else fixed), `isUniform`, `scaleFactor`, `xScale`, `yScale`, `zScale`; `_about_centre` of the `.sldprt` decoder → a `construction_point` `body_center` of its body before the scale, which is about that point |
| `SurfaceCutFeature`, `SurfaceTrimFeature`, `SurfaceExtendFeature` of the `.sldprt` decoder | `split_body` with `keep`; a `trim_surface` per trimmed surface; `extend_surface` | [core/sldprt](../../../sldprt/README.md#what-the-history-reads-since-mitcad6547) |
| `Box/Cylinder/Sphere/TorusFeature` | `box`, `cylinder`, `sphere`, `torus` | sizes from `parameters.model` by `createdBy` (`DistanceX` the width and `DistanceY` the length of a box); the placement (not in the API) from the stream decoder: `plane` (the plane or face), `frame` and `placement` (4x4 matrices in cm: the point `p` of the primitive's own frame is at `frame * placement * p`; the box's width along its x, its length along y, its height along z; the cylinder's, sphere's and torus' base or centre at the origin, the axis z), `operation`, `participantBodies`, a torus' `torusPosition`; the matrices are expressed in the frame MitCad gives the plane (a box whose edges run along it and whose base lies in it, an axis along its normal), a face the replay has not (the history state lacks it) by the replay's planar face in the same plane |
| `SweepFeature` | `sweep` | `profile` → `profiles` (as for extrude), `path` → `path`, `guideRail` → `guide_rail` with `rail_point` `plane`, `orientation` (Perpendicular/ParallelOrientationType), `twistAngle` → `twist_angle`, `taperAngle` → `taper_angle`, `profileScaling` (SweepProfileScale/Stretch/NoScalingOption) → `profile_scaling`, `distanceOne`/`distanceTwo` → `extent` `partial` unless both 1, `isDirectionFlipped` → `flip` (with a guide rail the other way first; then the other direction where a partial extent or a rail makes it differ), `operation`, `participantBodies`; `guideSurfaces` → `guide_surfaces` (each face found by its fingerprint, as other face inputs, with every piece of it the replay splits; a `guideRail` given with them is not used; perpendicular only; faces without geometry → fallback); a path or guide surface on another component's body → `body_links`, the sweep in its profile's component; a path edge the replay splits → its pieces in order; `extent` FullExtents and `isSolid` false → fallback. From the stream decoder, which gives a profile's sketch only and neither `orientation`, `profileScaling` nor `isDirectionFlipped`, the history picks among the sketch's regions, `distanceTwo` 0 as none or as given, both directions, perpendicular then parallel (scale, then stretch and none with a rail) |
| `LoftFeature` | `loft` | `loftSections[]` by `index`: `entity` a profile → `profile`, a face → `face`, a path of a body's edges (`PathEntity` items of `BRepEdge`s, or one edge; the section of tangent and smooth conditions) → `face`, the face of that body the edges go round (each of them borders it and it has no others), a sketch point, a construction point or a vertex → `point`; first and last `endCondition`: `LoftFreeEndCondition` → none, `LoftPointSharpEndCondition` → `point_sharp`, `LoftDirectionEndCondition` → `direction` (`angle`, `weight`, `"fit": "quarters"`), `LoftTangentEndCondition` → `tangent`, `LoftSmoothEndCondition` → `smooth`, `LoftPointTangentEndCondition` → `point_tangent` (`weight`); `centerLineOrRails` with `isCenterLine` → `centerline`, else `rails`; `isClosed` → `closed`, `isSolid` false → `surface`; `operation`, `participantBodies` (the IR has no ruled loft). A loft with end conditions or rails is kept when it matches the history within 0.5 % (see [loft](sweeps-surfaces.md#loft)). A profile without its area (the stream decoder gives its sketch only) is each of the sketch's regions in turn, the history picking, at most twelve choices of all sections |
| `PipeFeature` | `pipe` | `path`, `sectionType` (Circular/Square/TriangularPipeSectionType) → `section`, `sectionSize` → `size`, `isHollow` with `sectionThickness` → `thickness`, `distanceOne`/`distanceTwo` → `extent`, `operation`, `participantBodies`. Without `sectionType` and `isHollow` (the stream decoder): a solid circle first, then hollow with `sectionThickness`, square and triangular, the history picking |
| `CoilFeature` | `coil` | the sizes (`parameters.model` by `role`), `coilType` (`PitchAndRevolution`, `RevolutionAndHeight`, `PitchAndHeight`, `SpiralCoilType`) → `helix`, `sectionType` → `section`, `sectionPosition` → `section_position`, `isClockwise` (the default is true: a right-handed helix) → `clockwise` (inverted), `angle` → `angle`, `plane`, `frame` and `placement` as for the primitives (the coil must rise along the plane's normal and start on its x axis), `operation`, `participantBodies` |
| `RibFeature`, `WebFeature` | | not translated (fallback): no inputs are recorded besides thickness and depth |
| `RibFeature` of the `.ipt` and `.sldprt` decoders | `rib` | `ribCurves` (`PathEntity` items of sketch curves in order along the chain) → `curves`, `thickness`, `thicknessLocation` → `thickness_location`, `extent` (`to_next` or `depth`), `_ipt_flip` (the decoder's flip that grows the rib to the side the file's does) → `flip`, the other side as a guess after it, `extendEnds` → `extend_ends`, `participantBodies` → `participants`; `_ipt_rib_error` (what the decoder could not settle) → fallback |
| `BoundaryPatchFeature` of the `.ipt` decoder | `patch` | `profile` (profile references measured by area and centroid, as an extrusion's) → `profiles`, the sketch's regions picked as an extrusion's are; regions alike as guesses |
| `SpurGearFeature` of the `.ipt` decoder | `sketch`, `extrude`, `circular_pattern` | a generated spur gear's teeth: the sketch of the gap between two teeth on `startPlane` (origin or construction plane, by `frame`), its points dimensioned with `numberOfTeeth`, `tipDiameter` and `rootDiameter` so that the teeth follow the parameters, each flank one arc through three points (half a gap of 1/8, 1/4 and 3/8 of the pitch on the root circle, 5/9 of the way out and on the tip circle); its cut by `width` against the plane's normal, `participantBodies` → `participants`; the cut's pattern about `axis`, `numberOfTeeth` → `quantity`, over a full turn. The item is all three features; `_ipt_gear_error` → fallback |
| `ThreadFeature` | `thread` | `inputCylindricalFaces` (resolved through `point_on_face`) → `faces`; `threadInfo`: `threadType` ISO Metric profile and other metric `M` sizes → `iso_metric`, ANSI Unified → `unified`, BSP Pipe Threads → `whitworth` with `G <size>-<tpi>` → `G <size>`, NPT and ANSI Taper Pipe Threads → `npt`, ISO Taper → `iso_taper`, others fallback; `threadDesignation` → `designation`, `threadClass` → `class` when MitCad lists it for the face's side (else left out), `isRightHanded` → `right_handed`; `isModeled` true → `modeled` with `diameters` from `majorDiameter`, `minorDiameter` and `pitchDiameter` and the `angle` the next history state shows on each face (one `thread` per face; Whitworth and ISO 7-1 fall back); a taper pipe thread (`isTapered`, the stream decoder's `_f3d_taper`) takes `diameters` where it starts: the pitch diameter at its small end grown by the taper over its length, the height above and below it, tried first without sizing the faces; `isFullLength` false → `length` (`threadLength`), `offset` (`threadOffset`) and `location` (`threadLocation`, swapped where MitCad's cylinder axis runs against the face's `geometry.axis`). First with an `offset_face` of each face to the thread's major (external) or minor (internal) diameter, as the file sizes threaded faces, and one of each chamfer at the face's ends (a cone about its axis from an end circle, narrowing away from a shaft, widening away from a bore) by the radial step times the cosine of its angle to the axis, so that it moves along the radius with the face as in the file; a rounding at the face's ends (a torus about its axis centred in an end's plane, its tube meeting the face along the end circle, with one other neighbour) keeps its radius and moves with the face, as the file moves the fillet under a screw's head: a `delete_face` of it before the offset and a `fillet` of the edge between the face and that neighbour with its radius after; then with a tube between the two radii (`cylinder`s and `combine`s) cut from or joined to the body, then without |
| `HoleFeature` tapped (`holeTapType` Tapped) | `hole` + `thread` | the hole with its diameter (then `tappedHoleInfo.minorDiameter`), and a `thread` on `hole<i>.wall` with the size of `tappedHoleInfo` (as for `ThreadFeature`; for `thread.isModeled` modelled with its diameters and the angle the thread's state shows on each wall, measured on the hole made alone first, one `thread` per angle), and for `thread.isFullLength` false `length` and `offset` from the hole's start (`low_end`); a taper pipe thread (cosmetic too) with its `diameters` at the start and `low_end` (the hole's start); then the hole without the thread. The stream decoder takes a hole's thread from its sub-items, else the thread that names the hole; a modelled or taper pipe thread's operations end the hole's state |
| `HoleFeature` | `hole` | `position` (the stream decoder: every point of `_f3d_positions`) on the planar face named by `holePositionDefinition` or through the point, `holeType` Simple/Counterbore/Countersink with `counterboreDiameter`/`Depth` or `countersinkDiameter`/`Angle`, `holeDiameter`, `tipAngle` (180° → `flat`), `extentDefinition` `DistanceExtentDefinition` → `distance`, `ThroughAllExtentDefinition` or `AllExtentDefinition` → `through_all` (others fall back; with the stream decoder's `_f3d_through_all` through all first, checked by the history), `isDefaultDirection` false → `flip`; one hole whose `holePositionDefinition` (`PlaneAndOffsetsHolePositionDefinition`) gives two edges and their distances → `face_offsets` first, on a cylindrical face one face and a distance from it → `cylinder_offset` first, unless the hole they give does not lie where the item's state has its hole (points round the inside of its wall in the state's material) while the point's does: then after the point; a tapped hole's modelled thread is checked against the thread's own state (the hole's last); without a position, the holes the history shows (tried after the decoded definitions) |
| `Joint` | `joint` | in the component its occurrence paths start in (`_f3d.context_component`); `occurrenceOne` → `a`, `occurrenceTwo` → `b` (`_f3d.path` of occurrence objects → occurrence uids, occurrences of components of other documents included: they are occurrences of empty components; a level inside one leaves the joint out); each side's stored frame (`_f3d.frames`, else `geometryOrOrigin*`) on geometry of the side's component that gives it (a joint origin, construction geometry, a circular edge, a planar face or a face of revolution, with a `frame_override` for the rest; on a component of another document its `"origin"`), else a fixed plane; `jointMotion` → `kind` (`slide_axis` by the motion's slot), the values the motions have where the file places the occurrences (from the frames: a joint that cannot hold there is not added), `rotationLimits` → `rz`'s and `slideLimits` → the slide's `limits` where they hold those values (else left out), the values → `position` where the rest value is another; `_f3d.opposed` → `flip`, `angle` → `angle`, `offset` → `offset` (an offset the file stores rounded takes the placements' value), `offsetX`/`offsetY` move `b`'s origin. Kept only where every occurrence stays where it was or goes where the file places it after the item or at the end of its timeline (the occurrences' `_f3d.placements`, else its last captured position, else its stored transform); else an `as_built_joint` of the placements with a warning ([core/import/docs/f3d-components.md](../../../import/docs/f3d-components.md#joints)) |
| `AsBuiltJoint` | `as_built_joint` | `occurrenceOne`/`Two` → `a`/`b`, `relative` from the placements at its point of the timeline (`_f3d.placements` checked against them, a warning where they differ), `jointMotion` → `kind`, its motion frame `origin` the recorded frame (on geometry of `b`'s component, else of `a`'s, else fixed on `b`), its limits where the recorded placement is the file's and they hold 0 (a rest value other than 0 → `position` 0) |
| `RigidGroup` (an as-built joint of motion type 11) | `rigid_group` | `occurrences` → the occurrences of its component they are or are in (members below the top level and inside components of other documents move with them); with the component's own geometry among them, rigid `as_built_joint`s of each to it |
| `JointOrigin` | `joint_origin` | in the owning component: `geometry` → geometry that gives the frame before `angle` and `offsetZ` (`"origin"` for the component's origin point, a face or edge, else a fixed plane), `angle` → `angle`, `offsetZ` → `offset`; checked against the file's frame, else that frame fixed |
| `GroundOccurrence` | | `occurrence` → the occurrence is grounded; with `isGrounded` false (an unground item) it is freed again: an occurrence ends grounded where its last ground item grounds it |
| `Snapshot` (captured position) | `capture_position` | one per component whose occurrences it places: `positions[]` (`occurrence` paths from the item's component, `transform` there; for a captured position of joints' values, the occurrences whose `_f3d.placements` name it) → each occurrence at its placement in its parent; positions inside components of other documents and of grounded occurrences are left out (`partial`) |
| `GeometricRelationship` | `constraint_set` | in the component its rows' paths start in, a row per decoded constraint (`rows[]`): side two → `a`, side one → `b` (a point or an axis on a plane: it → `a`, the plane → `b`); each frame (`_f3d.frames`) on geometry of the component the path ends in that gives its plane, axis, circle or point (nearest the picked point first), else fixed geometry with the frame; on a component of another document fixed geometry there; two planes, a plane and a circle, a point or an axis on a plane, two axes → `align`, two circles → `insert`, a centring → `center` (`a`, `a2`, `b`, `b2`), an angle → `angle`; `flip` and the sign of `offset` (the parameter, negated where MitCad's normal is the other way) from the references where the file places the occurrences; a side inside a component of another document whose document is not linked goes on that component's occurrence in this design, its frame moved by where the file places the side's own occurrence inside it (the placement kept with its faces and edges, `_f3d.context`); rows that do not hold there, sides inside components of other documents without that placement and circles on components of other documents are left out with the reason ([core/import/docs/f3d-components.md](../../../import/docs/f3d-components.md#assembly-relationships)) |
| `TangentRelationship` | `constraint_set` | one `tangent` row between the planar, cylindrical or spherical faces the file's points lie on (`flip` where they touch inside); else left out with the reason |
| Items the stream decoder names by their class only (`ComponentInsert`, `Group`, `FlangeFeature`, ...) | | those without geometry are skipped with what they are, the others are not translated (fallback) with the reason ([core/import/docs/f3d-components.md](../../../import/docs/f3d-components.md#items-without-a-translation)) |

## CAM: turning on a lathe

Code: `core/cam/src/turning/` (`lathe`, `tool`, `profile`, `ops`, `post`,
`check`, `stock`), `core/model-cam/src/document/cam/turning.rs`. Tests:
`core/cam/src/turning/` (the exact Fanuc program of a pin; a shaft with a
groove, a thread and a bore through every operation, both posts, the
program and lathe checks and the simulation),
`core/model-tests/cam/src/turning_tests.rs`.

### CAM: turning on a lathe > Turning operations

Turning operations go on a lathe setup only; milling kinds are refused
there (but live tools' operations, [CAM: live tools on a lathe's C
axis](#cam-live-tools-on-a-lathes-c-axis)), turning kinds on a mill. Each
takes the usual `tool`, `heights` (`clearance` from the stock, 2 mm;
`retract`, 0.5 mm), `stock_to_leave` (radius), `spindle` (direction),
`coolant` (flood only on Fanuc) and `turning` `{surface_speed (m/min),
max_rpm (the machine's when left out), constant_rpm (use
`cutting.spindle_rpm`), feed_per_rev, depth_of_cut, peck,
stock_to_leave_z, limit_from, limit_to, limit_x, profile}`: the limits
along Z of `turn_rough` and `turn_finish` and `limit_x` (also on
`turn_face`) in [CAM: turning limits and the spun
target](#cam-turning-limits-and-the-spun-target), `profile` in
[Operations that follow a points profile](#operations-that-follow-a-points-profile).

### CAM: points profiles for turning > Operations that follow a points profile

Turn Roughing and Turn Finishing take `turning.profile` (a profile's id;
the model's section when left out). The operation follows the profile on
its side (`outside` or `inside`) with the setup's stock and its own
limits, allowances and plunge, as it follows the model:

- **What a toolpath depends on:** an operation's fingerprint counts only
  the profile it follows, and of that profile only its rows, with their
  values as the parameters evaluate them; its name and its eye do not
  count. Editing the rows of the profile an operation follows puts that
  operation out of date (and a finish counting a roughing that follows
  it), and so does a change of a parameter its rows use. Adding a
  profile, copying one, renaming one, hiding one or editing another
  profile's rows leaves the generated toolpaths up to date; so does
  deleting an unused one. Operations without `profile` follow the model.

### CAM: the sub-spindle > The sub-spindle's body and its moving zones

- **The lathe** (`cam_machine_put`): `sub_spindle` takes, each left out at
  its default: `chuck_length` (how far its chuck reaches back from its
  jaws' face; 0: without end), `housing_diameter` and `housing_length`
  (its housing, a cylinder from the chuck's back; a diameter of 0: none, a
  length of 0: without end), `profile` (left out when empty: `[[z,
  diameter], …]`, z from its jaws' face (negative: a nose in front of it),
  in order along z, two points at one z a step: a revolved body of its own
  beside the chuck and the housing, from its first z to its last), `park`
  (the machine Z of its jaws' face while the main spindle cuts alone;
  none: the highest end of its `travel`, and with neither those
  operations are not checked against it) and `zones` (`[{name, bounds:
  {min, max}}]`, as the machine's: boxes moving with it, X the machine's,
  Z measured from its jaws' face, positive away from the main spindle;
  their Y is checked on a lathe with a Y axis only). Refused in words:
  "The sub-spindle's chuck length and its housing's size must be zero or
  more.", "Where the sub-spindle waits must be a machine Z of its jaws'
  face.", "A zone that moves with the sub-spindle needs a name and bounds
  from a minimum up to a maximum.", "The sub-spindle's profile needs two
  or more points in order along Z, each with a diameter of zero or more."

## CAM: tool shapes, holders and fixtures

| Query | Fields | Result |
|---|---|---|
| `cam_tool_shape` | `tool` (as `cam_tool_put`'s) | `{tool, back_angle, insert, holder, nose_radius_from_code, outline: {insert, holder}}`: the tool as `cam_tool_put` would keep it, resolved by the same rules and refused in the same words; for a turning tool or boring bar with an insert, its back angle (180 − approach − tip, degrees: the steepest wall falling towards the chuck it can follow down without its trailing edge cutting the wall behind it), the codes as read (`insert`: `{text, shape, shape_name, tip_angle, clearance, edge_length, inscribed_circle, thickness, nose_radius}`, `holder`: `{text, bar, clamping, shape, style, approach_angle, hand, size}`, null without a code), whether the nose radius is the insert code's, and the outline of the insert and of its holder as `[x, z]` polygons from the controlled point: a boring bar below the axis (the bore's side), a left-hand tool towards −Z ([CAM: a turning tool's insert and holder](#cam-a-turning-tools-insert-and-holder)). For a grooving, parting or threading tool `tool` and `outline`: its insert and holder from the same point (a grooving or parting insert's corner towards the chuck, a threading insert's tip), to size in the insert's width and corners or the thread's angle and tip, the depth of cut and the holder's size, the rest in usual proportions; right hand, or left hand when the part number (without one, the name) starts with a left-hand holder's or insert's code such as MGEHL, SEL or 16EL. For a turning tool or boring bar without an insert only `tool`, and for a milling tool `profile`: its revolved outline as `[r, h]` points in millimetres from the tip up (tip, neck, shank; null for a router bit), `tool_holder`: its holder of the holder library as `cam_holders` gives it (null without one) and `holder_note`: a shank outside what the holder grips ("BT40-ER16-70 grips shanks of 1 to 10 mm, not 12 mm.") or a holder named in words ("Shrink fit is not in the holder library: the simulation draws the machine's spindle nose above the tool."), null otherwise. Nothing is kept, and the design is unchanged |
| `cam_lathe_code` | `code` | `{code}`: what the holder's or insert's code of a grooving, parting or threading tool says, or both with a semicolon between them (docs/cam.md "Standard tool libraries and tool cribs"): `{kind ("grooving", "parting", "threading"), hand, inside, size (the shank or the bar), width, nose_radius, min_bore, angle, full_profile, pitch}` in mm and degrees, what the codes do not say left out; null when it is no such code or the two do not go together. `MGEHR 2020-3`, `MGIVR 2520-3`, `SPB26-3`, `SMBB2026`, `SER 2020K16`, `SNR0016Q16`, `MGMN300`, `MRMN300`, `SP300`, `16ER AG60`, `16ER 1.5 ISO`, `16IR 14 W` are read. A parting insert's `width` is its real one (`SP200` 2.2, `SP300` 3.1, `SP400` 4.1 mm); another size and a blade alone (`SPB26-3`) give none. Turning tools' and boring bars' ISO codes are read by `insert` of `cam_tool_put` |
| `cam_tool_bodies` | `setup` | What Simulate's player draws for each operation's tool: `{setup, operations: [{id, tool, body}]}`. `body` of a milling tool: `{kind: "mill", profile, flute_length, stick_out, holder, spindle}`: its revolved outline (`[r, h]` mm from the tip up, as `cam_tool_shape`'s `profile`), its holder of the holder library as `cam_holders` gives it (its outline from the holder's nose, which sits at the stick-out) or null (a holder of the user's own: `{name, profile, gauge_length, nose_length, own: true, mesh: {vertices, triangles}}`, its picture the part's mesh as flat lists, `[x, y, h]` per vertex up from the nose's face, and no spindle nose), and without one the machine's spindle nose `{diameter, length}` (null when the machine has none). A turning tool or boring bar: `{kind: "turn", outline: {insert, holder}, inside, thickness, holder_size}`: the outlines as `cam_tool_shape`'s (`[x, z]` from the controlled point; an 80° insert in a 95° holder without codes), the insert's thickness (its code's, else 4.76 mm) and the holder's size (the tool's diameter). A grooving, parting or threading tool the same way from its own values. An operation whose tool is not in the library: null. Refused without a machine. Nothing is computed but the outlines |
| `cam_holders` | `name` (optional), `all` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The holder library (docs/cam.md "The holder library"): `{holders, tapers, systems, max_gauge_length}`: the common holders, each `{name, taper, system, kind ("collet_chuck", "drill_chuck"), gauge_length, grips: [min, max], nose_length, profile}` (`profile`: the revolved outline, `[r, h]` mm from the holder's nose up to the gauge line, starting and ending on the axis), the tapers `{name, flange_diameter, flange_height, systems: [{name, min_gauge_length}]}` and the nose systems `{name, kind, nose_diameter, nose_length, grips}`. With `name` (`BT40-ER32-70`, any spelling): `{holder}`, the holder it makes; refused in words when the library cannot make it ("A BT40 ER32 holder needs a gauge length of 63.5 to 400 mm.") or the name is not written as taper, system and gauge length. `cam_tool_put` keeps such a name as the library writes it and refuses one the library cannot make ("Tool 1: The holder library has no ER50 on BT30: …"); any other holder name is kept as given. `own`: the holders of the user's own saved from bodies, the design's, the project's library's and the user's library's, one of a name, each `{name, id, gauge_length, diameter, in_design, library ("design", "project" or "user"), path}` (`all`: every one, a library's with `shadowed`, `revision` and its `profile`); `own_folder`: the user's library's holders folder (`cam/holders`, made when the first is saved; null without a user library); with `name` one of them is given first (`{holder: {name, profile, gauge_length, own: true}}`, the name case and spaces free) |
| `cam_holder_from_body` | `body`, `deviation` (optional, mm) | `{name, gauge_length, diameter, outline, triangles}` (Save as Holder…): the holder a body makes, modelled as it sits in the spindle (its axis on Z, the gauge line on the XY plane, the holder down along −Z; one drawn standing nose up on XY is turned over): `outline` its revolved outline below the gauge line, `[r, h]` mm up from the nose's face, starting and ending on the axis; `name` the body's. Meshed within `deviation`, else the finest of 0.01 to 0.2 mm whose mesh has at most 20,000 triangles. Refused in words when nothing is below the gauge line, it is not round about Z, or its mesh has more than 100,000 triangles. The design is unchanged |
| `cam_table` | `setup` | The table of a milling setup's machine as Simulate draws it: `{setup, table}`, `table` null when the machine has none, else `{kind, origin, placed, boxes, holes, hole_diameter, counterbore, mesh}` in the setup's work coordinates (mm): `kind` "t_slot", "grid_plate", "bed" or "part"; `origin` the top's front left corner; `placed` "position" (the table's `position` and the setup's `placement` both known) or "under_stock" (centered under the stock, touching its bottom); `boxes` its material as `{min, max}`; `holes` a grid plate's, `{name, at: [x, y]}`, named by column letter and row number ("A1" front left); `hole_diameter` and `counterbore` (`[diameter, depth]`) or null. `mesh` a part file's own shape (its `boxes` empty): `{vertices, triangles}`, or null. Nothing is checked against the table |
| `cam_table_from_file` | `path`, `up` ("z", the default, "y" or "x": the axis that is up in the file) | The table a part file makes (docs/cam.md "The machine's table"): `{table, bodies, triangles}`, `table` as a machine's `table` with `kind` "part", `file` (the file's name), `size` and `mesh` (`{vertices, triangles}`, base64 of little-endian f32 and u32), its top's front left corner the origin. Reads a MitCad design or a STEP, IGES, BRep, STL or OBJ file; refused in words when the part has no flat face looking up or too much detail |
| `cam_fixtures` | `setup` | A milling setup's fixtures as Simulate draws them (the setup's `fixtures`, a list of bodies as its `bodies`): `{setup, fixtures: [{body, name, mesh: {vertices, triangles}}]}`, `name` as the findings name it (its component's placement, "Vise:1", else the body's name), the mesh as flat lists in the design's coordinates (mm). The tools are checked against them by `cam_generate` (`findings` of `kind` "fixture") and `cam_playback` (`problems` of `kind` "fixture"), each with `message`, `operation`, `move` and `at`; no toolpath and no program depends on them |
| `cam_fixture_library` | `name` (optional), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The user's fixture library (docs/cam.md "The fixture library"): `{folder, fixtures: [{name, path}]}`, the design files of `cam/fixtures` in the user's CAM library by name. With `name` (case and spaces free) also `fixture`: `{name, min, max, bodies: [{name, mesh: {vertices, triangles}}]}`, its visible bodies in its own coordinates (mm); refused in words when there is none or it cannot be read |
| `cam_templates` | `template` (optional, an id), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The user's CAM templates (idea C1, docs/cam.md "Templates"): `{folder, templates: [{id, name, description, kind: operations \| setup, operations, made_on, version, path}], problems}`, the files `cam/templates/<id>.json` of the CAM library's folder, by name; with `template`, also `template`: its summary with `operations: [{name, kind, tool, picks: stock \| holes \| needs_picks \| none}]`, `tools: [{number, name, words}]`, `setup` and `machine` |
| `cam_template_plan` | `template`, `setup` (the setup its operations would go into; none for a setup's template), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | What `cam_template_insert` would do, nothing changed (idea C1): `{template, machine_added, tools: [{tool, name, words, same} or {tool, name, words, make_number, closest: [{number, name, words, differences, warnings}]}], operations: [{name, kind, tool, picks, holes_found, holes_error}]}`: per template tool the machine's same tool (cutter, holder, stick-out), else the number the exact tool would get and the closest tools with what differs and what may crash or cut otherwise; per operation what it picks on this part (`needs_picks`: the user picks again; `needs_operation`: the operation it follows, a V-Carve Clearance's V-Carve, is not in the template and is chosen again) and `already_drilled` where that is ticked. `manual_code: [{name, after, lines}]`: a setup's template's manual G-code, `after` the operation's name or null at the start; `tool_change`: `{unload, load}`, the lines of the changer of a machine that comes along, else null |

## Router Edge: `router_edge`

| Field | |
| --- | --- |
| `body`, `face` | the body and the planar face the router sits on |
| `edges` | edges of the face the bearing runs along ([along edges](#router-edge-along-edges)) |
| `path` | sketch curves (a path as Sweep's) the bit's centre follows, instead of `edges` ([along a path](#router-edge-along-a-path)) |
| `profile`, `diameter`, `radius`, `angle`, `length`, `quirk`, `bearing`, `tip_diameter`, `points` | the bit ([router bits](#router-bits)); `angle` is in radians (a value with its unit: `"14 deg"`), lengths in millimetres |
| `profile_sketch` | a custom profile drawn in a sketch instead of `points`: `{"sketch", "curves"}` ([a profile drawn in a sketch](#a-router-bits-profile-drawn-in-a-sketch)) |
| `depth` | how deep the cutter's lowest point goes below the face; left out: the profile's height, which is what a roundover, cove, ogee or bead is set to; a straight or dovetail bit's `length` is the depth when left out, and one of them is needed |
| `ends` | a path's ends: `through` (default: both run out through the body), `stopped` (both end with the bit's round), `stopped_start`, `stopped_end` |
| `cutter` | the tool the sizes were taken from, for the panel only ([a feature's cutter](#a-features-cutter)) |

### Router Edge: `router_edge` > Router bits

A router bit is a body of revolution: its cutting edge is a half profile
in (r, h), r from the bit's axis and h up from the cutter's lowest point;
a bearing, when the bit has one, turns below the cutter and does not cut
(`core/cam/src/router.rs`, `RouterBit`). The profiles and the sizes each
uses (lengths in mm, the bearing by its diameter, zero or left out for
none):

| `profile` | Sizes | The cutting edge |
| --- | --- | --- |
| `straight` | `diameter`, `length` | square: the diameter over the cutting length |
| `dovetail` | `diameter`, `length`, `angle` (default 14°) | widest at the bottom, its sides `angle` from the axis, narrowing upwards |
| `chamfer` | `diameter`, `angle` (default 45°), `tip_diameter` | a cone from the tip out to the diameter |
| `roundover` | `radius`, `tip_diameter` | a concave quarter circle out from the tip: a round on the edge |
| `cove` | `radius`, `tip_diameter` | a convex quarter circle: a cove on the edge |
| `ogee` | `radius`, `tip_diameter` | a roundover then a cove, both of `radius`, `2 radius` high |
| `bead` | `radius`, `quirk`, `tip_diameter` | a roundover with a step `quirk` into both faces beside it |
| `custom` | `points` | `[r, h]` points from the bottom up (h never falling, at most 200), joined by lines |

### Print profiles > The Print property sets

On a component (`C0` the root: the design's), an occurrence or a body
([Properties](parameters.md#properties)):

- `Print Printer` and `Print Process` hold the profile chosen there
  (`profile`, of the own type `Print printer profile` or `Print process
  profile`, whose values are the design's profiles of the kind) and
  values set there under MitCad's keys, typed by the key: yes/no,
  integers, lengths in mm (`length`, shown in the design's units), areas
  and volumes, other numbers with their unit as a label (`°C`, `mm/s`,
  percentages `%`), a number or a percentage, text, colours and outlines
  as text, choices as an own type `Print <key>` with the choices as its
  values. `set_property` takes the key and a value of it (its `type` and
  `unit` are the key's); a key of another set, a value not of the key, a
  profile the design has not and a key kept per slicer are refused.
  The queries give each such property its plain `name` too. The profile
  choice is the undo step `Use Printer Bench printer` (`Use Process
  ...`); with `library` (`base`, `user`, `project`) and `project` the
  `profile` value is that library's item, copied in first (or the
  design's copy of it reused) in the same undo step.

**A body's own values from the Make tab.** The Make tab's body card adds
and clears a body's own print values with the property commands; there
is no command of its own:

| Query | Fields | Result |
|---|---|---|
| `print_profiles` | | the design's profiles: their fields (without `raw`), `raw_slicers`, `chosen_by` (the owners that chose each) |
| `print_settings` | `body` (uid or name) with `occurrence` (the path that places it), or `occurrence` (a path), or `component`; the root's when none is given; `plate` (a [print plate](#print-plates)'s id or name: the settings on that plate; left out, a body's or an occurrence's own plate) | `levels` (`owner`, `level`, `name`: nearest first), `plate` (`{id, name}` of the plate it prints on, null without plates), `printer` and `process`: `profile` (`id`, `name`, `owner`, `level`, `owner_name`: the nearest chosen) and `values`, `filament`: `material` (`id`, `name`), `appearance` (the one it prints with: its own, else that of the component whose default material it is made of, else the material's default), `variant` (`{"printer", "nozzle", "label", "match"}`, `label` "Bench X, 0.4 mm nozzle", `match` `exact` or `printer`; null: the base), `variants` (how many the material has) and `values`; each value `key`, `name`, `value`, `text`, `unit`, `from` (`property`: `owner`, `level`, `owner_name`; `profile`: `profile`, `profile_name`, `owner`, `level`, `owner_name`; `material`: `material`, `material_name`; `plate`: `plate`, `level` `plate`, `owner_name`), and `variant` (its label) for a value the variant gives; `slicer`: each slicer key's `slicer`, `key`, `value` and where it comes from |
| `build_volume` | | the root's printer: `printer` (`id`, `name`) or null, `bed` (its outline moved so that its middle is on the origin; null without one), `excluded`, `height`, `shift` (what the bed was moved by), `outside`: the shown bodies (a [reference wing](solid-features.md#wing-structure-ribs-and-spars) only when a plate has it) whose box is beyond the bed's outline or height, below the bed or over an excluded area: `body`, `occurrence` (uids `O1/O4`), `name`, `path_name`, `min`, `max`, `reasons` |

## 100 % infill and its patterns

At 100 % the sparse infill is solid, and a slicer lays it only in a pattern
it can also lay a top surface in: `rectilinear`, `alignedrectilinear`,
`concentric`, `hilbertcurve`, `archimedeanchords` and `octagramspiral`.
With another it asks to change the pattern or refuses the print. The rule
holds for every `dialect` but `cura`. It is in one place,
`core/print-keys/src/full_infill.rs`, and `print_keys` gives it with
`fill_pattern`:

- **`set_property`** of `fill_density`, `fill_pattern` or `profile` in
  `Print Process` answers with `warnings` when bodies that take one of the
  two from that owner then print 100 % in a pattern that does not work, or
  in none that is set: one line per case, the bodies' names first. The
  slicer is the design's: the one its printer is a preset of, else Bambu
  Studio.

### BUILD: profile assemblies > Commands

- A click on a side (`at.geometry` a face, `at.point`) of a profile
  placed standing on its end (a part with `build.length`, role
  `profile`) takes the side's middle where the click is nearer its
  centre line than any slot's, else the nearest slot; with no
  `at.point`, or as near a slot as the middle, the slot. Other parts (a
  slider, a nut, a bracket) take the nearest slot.

### BUILD: profile assemblies > The cut list

- **Profiled boards** ([Profiled boards](#profiled-boards)): the answer
  adds `profiled: true` and `totals.area`, and every row `profile`,
  `cover` and `area` (null for other rows).

### BUILD: timber construction > Profiled boards

Tongue and groove boards, shiplap and feather-edge cladding and deck boards
(`build/profiled.rs`, tests `build/profiled_tests.rs`) are
timber members with a `board` block (docs/libraries.md, *Timber parts*):

- `profile`: `tongue_and_groove`, `shiplap`, `feather_edge` or `deck`;
  `cover` the width a board covers in a row (a deck board's: its width,
  when left out); `area` the section's area in mm²; `tongue`, `overlap`,
  `edge_radius` and `grooves` the sizes of its joint or edges (a row's own
  through `build.rows`). The section's box lies as any member's (centred,
  `section.width` its full width along X, the thickness along Y), its
  visible face towards +Y.

- **Against another board.** `build_place` with `at.geometry` a board's
  `tongue` frame mates the new board's `groove` there (its `tongue` in a
  `groove` frame): a `rigid` joint, flipped, so the new board lies beside
  it the cover width on, tongue into groove, its ends level (its length as
  `length` gives). The profiles must match: both boards of one `profile`
  and thickness, with the same tongue (length and thickness) or overlap
  within 0.01 mm; otherwise refused (`the profiles do not match: the
  tongues of <new> and <target> differ`). The answer's `place` is `frame`.

- **Lists.** A profiled board's `mass` and `volume` come from its
  `board.area`. With profiled boards the cut list adds `profiled: true`,
  each row `profile`, `cover` (mm) and `area` (m², the area covered: the
  cover width × length × quantity; a ripped board covers what is left of
  it up to its cover width), and `totals.area`. `build_parts` gives each
  part's `board`.
