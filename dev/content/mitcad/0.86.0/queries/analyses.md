{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "analyses",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/analyses.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/analyses.json)

Commands \> Analyses

## Native reference text

### Analyses

Section analyses (mitcad#41), print analyses (mitcad#620), draft
analyses (mitcad#2166), point cloud deviations (mitcad#2240), minimum
radius analyses ([Minimum radius analysis](#minimum-radius-analysis),
mitcad#2518), minimum distances ([Minimum distance](#minimum-distance),
mitcad#2519), accessibility analyses ([Accessibility
analysis](#accessibility-analysis), mitcad#2638) and interference checks
([Interference checks kept in the
document](#interference-checks-kept-in-the-document-mitcad2664),
mitcad#2664) kept in the
document (`core/model/src/document/analyses.rs`): the browser's Analysis
folder; also thickness analyses ([Thickness analysis](#thickness-analysis),
mitcad#2639, `"type": "thickness"`, default name `Thickness<n>`).

| Command | Fields | Result |
|---|---|---|
| `add_analysis` | `def`, `name` (the next free `Section<n>`, `Print<n>` for a print analysis, `Draft<n>` for a draft analysis, `Deviation<n>` for a point cloud deviation, `MinRadius<n>` for a minimum radius analysis, `MinDistance<n>` for a minimum distance, `Accessibility<n>` for an accessibility analysis or `Interference<n>` for an interference check, when left out) | `name`; undo step `Add Section1`. It is shown and the others are hidden; an interference check is never shown and leaves the others as they are |
| `edit_analysis` | `name`, `def`, `visible` (optional: true shows it and hides the others, false hides it; as it was when left out; true is refused for an interference check) | undo step `Edit Section1` unless nothing changes |
| `set_analysis_visible` | `name`, `visible` | undo step `Show Section1` / `Hide Section1` unless nothing changes; showing hides the others. Showing an interference check is refused in words, hiding it changes nothing |
| `rename_analysis` | `name`, `new_name` | undo step `Rename Section1` |
| `delete_analysis` | `name` | undo step `Delete Section1` |

A `def` is `{"type": "section", "plane": <plane reference>, "offset": mm,
"flip": bool}` (`offset` default 0, `flip` default false): the bodies cut
at `plane` moved by `offset` along its normal, the side the normal points
to cut away; `flip` reverses the normal. The plane is a [plane
reference](#references-to-geometry) (origin plane, construction plane,
planar face, fixed plane); `add_analysis` and `edit_analysis` refuse one
that is no plane at the marker, and other fields than these.

An optional `occurrence` is the selected plane's UID path from the design
root, for example `"O1/O3"` (empty for the root). Component-owned faces and
construction planes are transformed through that path into design
coordinates before applying the offset. Flip reverses only the normal,
after offsetting, and leaves the physical plane in place. Without a path,
older analyses infer a component's unique placement; repeated components
require an explicit path. A path that does not own the referenced face or
datum is refused. Fixed planes and origin planes without a path remain in
design coordinates.

`{"query":"section_plane","plane":<reference>,"occurrence":"O1/O3",
"offset":-5,"flip":false}` resolves the same definition without adding an
analysis. It returns design-space `origin`, `normal`, and the resolved
`occurrence`; the optional fields have the same defaults as an analysis.

A section can be turned by an angle about an axis (mitcad#823): `angle`
(radians, default 0, not written when 0), `axis` (a line reference: a
straight edge, a sketch line, a construction axis or an origin axis) and
`axis_occurrence` (the axis' UID path from the design root, as
`occurrence` is the plane's; inferred and checked the same way). The
picked plane is first turned rigidly by `angle` about the axis,
right-handed about the axis' direction, in design coordinates after both
occurrence paths; then it is moved by `offset` along the turned normal;
`flip` then reverses only the normal. An axis with angle 0 leaves the
plane as it is. `add_analysis` and `edit_analysis` refuse a non-zero
`angle` without an `axis`, and an axis along the plane's normal; an
analysis whose axis cannot be found at the marker gets the `analyses`
query's `error` and cuts nothing, as a plane that cannot be found. The
`section_plane` query takes the same three fields and then also returns
`axis` (`{"origin", "direction"}` in design coordinates) and the resolved
`axis_occurrence`. Analyses without an angle are written as before; a
MitCad older than mitcad#823 refuses a design with these fields. Drawing
section views cut by a Section Analysis follow its angle.

The `analyses` query lists them in the order added: `name`, `type`,
`visible`, the `def`'s fields, and `section`: {`origin`, `normal`} (the
plane in design coordinates at the marker, offset and flip applied; the
origin is the plane's origin, see [References to
geometry](#references-to-geometry)), or `error` when the plane cannot be
found there (a face of a body that is gone or rolled back). A face
reference follows the model by its topological name, as features' do.

A `def` of `"type": "print"` is a [print analysis](commands-2.md#print-analysis): its
bodies, bed face and settings, and in the `analyses` query `down` (the
print direction at the marker) or `error` (a body or the bed face is
gone).

A `def` of `"type": "draft"` is a [draft analysis](#draft-analysis)
(mitcad#2166, default names `Draft1`, `Draft2`, …): its bodies, pull
direction, flip and angle, and in the `analyses` query `pull_direction`
(the unit pull at the marker) or `error` (a body or the pull reference
is gone).

A `def` of `"type": "point_cloud_deviation"` is a [point cloud
deviation](#point-cloud-deviation) (mitcad#2240, default names
`Deviation1`, …): its cloud, body, faces, tolerance, sample count, sign
and colour limit, and in the `analyses` query `error` while its cloud or
body is gone.

A `def` of `"type": "minimum_distance"` is a [minimum
distance](#minimum-distance) (mitcad#2519, default names `MinDistance1`,
…): its two selections' picks and its clearance, and in the `analyses`
query `error` while a picked body or component is gone.

A `def` of `"type": "accessibility"` is an [accessibility
analysis](#accessibility-analysis) (mitcad#2638, default names
`Accessibility1`, …): its bodies, method, direction or plane, flip, tool
radius and obstacles, and in the `analyses` query `approach` (where the
tool comes from at the marker) or `error` (a body, the reference or an
obstacle is gone).

A `def` of `"type": "zebra"`, `"curvature"`, `"isocurve"` or
`"environment"` is a [surface quality analysis](#surface-quality-analyses)
(mitcad#2517, default names `Zebra1`, `Curvature1`, `Isocurves1`,
`Environment1`): its bodies and faces and its settings, and in the
`analyses` query a Zebra's `stripe_direction`, or `error` while a body or
the direction is gone.

- At most one analysis is shown at a time: one section cuts the bodies.
  Showing one hides the others, also in a file read with several shown
  (the first shown stays).
- Analyses change no geometry and recompute nothing. They are saved in
  the design file (`"analyses": [{"name", "visible" (only when false),
  "type", "plane", "occurrence" (when supplied), "offset", "flip"}]`, left out when there are none;
  files without it have none), and the comparison of versions lists them
  by name.

#### A section through a pick

`plane` also takes one face or edge that places a plane, stored as the
reference (with its `occurrence`) so that the section follows the model:

- **a cylindrical face** (also a conical or toroidal one: a hole, a
  boss, a countersink, a fillet): the plane contains the face's axis;
- **a circular edge or arc**: the plane contains the circle's axis
  (through its center, along its normal);
- **a straight edge**: the plane passes through the edge's midpoint,
  normal to the edge (its normal runs from the edge's start to its end).

For the first two the axis points along its largest component (as an
[axis reference](#references-to-geometry)) and the plane's turn about it
starts at the first of the origin planes XY, XZ and YZ (of the
reference's component) whose normal is at least 45 degrees from the
axis: that normal, made square to the axis, is the plane's. For an axis
along a model axis this is the first origin plane that contains it (XZ
for a hole along Z, XY for one along X or Y); it never depends on the
view. `angle` then turns the plane about that axis without an `axis`
field (an `axis`, when given, is used instead); `offset` and `flip` work
as for any plane. A straight edge's plane needs an `axis` for an angle,
as a plane does. The `section_plane` query returns the picked axis as
`axis` (without `axis_occurrence`), so that a panel can draw the Angle's
ring about it. A face that is neither planar nor round about an axis, or
an edge that is neither straight nor circular, is refused; an analysis
whose face or edge is gone at the marker gets the `analyses` query's
`error`, as a plane that cannot be found. A MitCad older than mitcad#1769
reads such an analysis but cannot find its plane, and refuses a design
with one turned without an `axis`.


## Draft analysis

Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse an angle out of range, no
body, a body that is not there at the marker, and a pull reference that
is neither a plane nor a line there (an origin point, a curved face, a
circular edge). The `analyses` query gives each draft analysis its file
form with `pull_direction` (the unit pull, flipped when it says so, in
design coordinates at the marker) or `error` (why a body or the pull
reference is not there, in words: "the pull direction: …"; the analysis
stays and the application shows it red with the reason). A design turned
by Reorient keeps its pull with the bodies: the design's +Z, an origin
datum or a fixed plane or axis becomes the one the turn takes it to.

### Point clouds > Point Cloud Deviation

The `analyses` query gives it `error` while its cloud or body is not
there ("the point cloud Scan is gone"). In the application: Inspect ›
Point Cloud Deviation and Insert › Point Cloud (app/COMMANDS.md "Point
Clouds", "Point Cloud Deviation").

## Minimum radius analysis

A body or a face is needed. Other fields are refused, in commands and in
design files. `add_analysis` and `edit_analysis` refuse a limit of 0 or
less, a reference that is not a face (`the XY plane is not a face of a
body`), a body that is not there at the marker and a face its body does
not have there. The `analyses` query gives each its file form with
`error` when a body or a face is gone (the analysis stays and the
application shows it red with the reason). Reorient and moves to other
components change nothing in it: bodies and faces are kept by uid and
name.

## Minimum distance

Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse an empty selection, a datum, a
face, edge or vertex without its body, a pick with neither a body nor an
occurrence, a clearance of zero or less, a body that is not there at the
marker, and an occurrence that does not exist or does not place its body.
The `analyses` query gives each its file form, with `error` (in words:
"body F6.b0 does not exist at the timeline marker") while a picked body or
component is gone; the analysis stays, is measured again once the body
comes back (an undo, the marker rolled forward), and the application
shows it red with the reason. Assembly moves rewrite the picks'
occurrence paths; Reorient keeps the picks as they are (names, not
places).

## Surface quality analyses

Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse settings out of range, neither
a body nor a face, a reference in `faces` that is no face, a body that is
not there at the marker and a Zebra direction that is neither a plane nor
a line. The `analyses` query gives each its file form, a Zebra's with
`stripe_direction` (the unit direction at the marker), or `error` (why a
body or the direction is not there, in words). A design turned by
Reorient turns a Zebra's direction as Draft Analysis' pull.

| Query | Fields | Result |
|---|---|---|
| `surface_analysis` | `analysis` (a definition as above with its `type`; a kept one as the `analyses` query lists it, its `name`, `visible`, `error` and `stripe_direction` left), `deviation` (mm; the 3MF export's 0.03 when left out), `geometry` (true; false: the numbers only) | `type`, and per type: **zebra** `direction` (unit), `stripes`, `width`, `bodies`: [{`body`, `name`, `faces` (count), `triangles`: {`dark`, `light`: [[x, y, z × 3], …]}, `dark_area`, `light_area` (mm²), `dark_triangles`, `light_triangles`}], and the four totals; **curvature** `kind`, `unit` (`1/mm^2` or `1/mm`), `limit` (given, else the largest magnitude), `automatic`, `bodies`: [{`body`, `name`, `faces`, `triangles`, `mesh`: {`positions` (x, y, z after each other), `indices` (three per triangle), `values` (per vertex, null for none)}, `min`, `min_at`, `max`, `max_at`}], `triangles`, `min`, `min_at`, `max`, `max_at`; **isocurve** `count`, `curvature`, `bodies`: [{`body`, `name`, `count` (curves), `points`, `curves`: [{`face` (its index among those analysed), `along` (`u` or `v`), `at` (0 to 1), `points`, `normals` (flat), `curvatures` (1/mm, null for none)}], `min`, `min_at`, `max`, `max_at`}], `curves`, `points`, the extremes, and with `curvature` `limit` and `automatic`; **environment** `image`, `bodies`: [{`body`, `name`, `faces`, `triangles`, `mesh`: {`positions`, `normals`, `indices`}}], `triangles` |

## Accessibility analysis

The analysed bodies are always in their own way. Other fields are
refused; so are no body, a negative tool radius, the plane method without
a plane, and a body, obstacle, occurrence or direction not there at the
marker. The `analyses` query adds `approach` (`{"direction": [x, y, z]}`
or `{"plane": {"origin", "normal"}}`, design coordinates) or `error` in
words. Reorient turns the direction and plane with the bodies.

## Interference checks kept in the document

The `interference` query with `name` runs a kept check on its bodies and
answers as for `bodies` given; with both `name` and `bodies` it is refused,
as is a name that is no interference check. Other fields of the
definition, and a body listed twice, are refused in commands and in
design files. `add_analysis` and `edit_analysis` refuse a body that is not
there at the marker. While a kept check's body is gone (deleted, or past
the marker) the `analyses` query gives its `error` in words without the
body's id ("one of its bodies is not in the design at the timeline
marker: edit the check to choose its bodies again", "2 of its bodies …"),
the query by its name is refused with the same words, and the check stays
until it is edited or the body comes back (an undo). A body's occurrence
that is gone (deleted, or placing another component since) is said the
same way, after the gone bodies: "the occurrence of one of its bodies is
not in the design at the timeline marker: edit the check to choose its
bodies again", "the occurrences of 2 of its bodies …". Moving an
occurrence into another component (`reparent_occurrence`) takes the paths
through it along.

## Thickness analysis

The Plastic Rules are the `plastic_rule` features before the marker that
are not suppressed; of them, the first in the timeline that gives a
`min_thickness` (a `max_thickness`) gives the minimum (the maximum).
Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse an analysis without a body, a
limit of 0 or less, a maximum not above the minimum, a scale other than
the two and a body that is not there at the marker. The `analyses` query
gives each its file form with `limits` (`minimum`, `minimum_from`,
`maximum`, `maximum_from`: the limits as used and where each comes from,
`given`, `rules` or `default`), and `error` when a body is gone (the
analysis stays and the application shows it red with the reason). A
change of the Plastic Rules changes `limits`, so the application computes
a shown analysis again. Reorient and moves to other components change
nothing in it: bodies are kept by uid.

## Curvature comb: 3D sketch curves, tightest bends, a radius limit and a reading

Analyses (`add_analysis`, `edit_analysis`; files): `{"type":
"curvature_comb", "curves": [...], "teeth": 50, "size": 1, "limit": 5}`,
named `CurvatureComb<n>`: `curves` sketch curves (`{"sketch",
"curve"}`, of 2D or 3D sketches) and edges (`{"body", "edge"}`), each
with its `occurrence` when its component is placed more than once;
`teeth` (2 to 1000) and `size` (above 0) left out of files at their
defaults, `limit` left out when none. It is drawn while shown (one shown
at a time, as every drawn analysis); the `analyses` query's `error` says,
in words, how many of its curves are not in the design at the timeline
marker (a sketch not computed there or without the curve, a body without
the edge, an occurrence that no longer places its component). A
reorientation keeps it; moving an occurrence into another component
rewrites its curves' occurrence paths.

## Symmetry Check

Reversing the two faces or the two points, or a face's side, gives the
same plane: the plane's normal is turned so that its largest coordinate is
positive. Nonplanar or nonparallel faces and points at the same place
(closer than 1e-6 mm) give no plane, in words. Other fields are refused,
in commands and in design files. `add_analysis` and `edit_analysis`
refuse no body, a body listed twice, a body that is not there or not a
solid at the marker, the wrong number of references, a reference of the
wrong kind, a plane that cannot be found and a tolerance out of range. The
`analyses` query gives each symmetry check its file form with `plane`
(`origin`, `normal`, design coordinates at the marker) or `error` (why a
body or a reference is not there or the faces give no plane, in words:
"the first face: …"; or why the kernel could not class a body's faces
once the check has been computed): the analysis stays and the application
shows it red with the reason, without its earlier colours, until an undo
or an edit repairs it. A design turned by Reorient turns the references as
Draft Analysis' pull.

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

## Print analysis

Fields left out take these defaults, also inside `overhang`, `thin_wall`
and `estimate`; other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse settings out of range, an
unknown material, a body that is not there at the marker and a bed face
that is not a planar face of one of the analysis' bodies. The `analyses`
query gives each print analysis its file form with `down` (the unit print
direction in design coordinates at the marker) or `error` (why a body or
the bed face is not there; the analysis stays and the application shows
it red with the reason). `enabled` is the application's: the queries
below are asked for the parts that are on.
