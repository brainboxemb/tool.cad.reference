{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "analyses",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/analyses.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/analyses.json)

Analyses

## Native reference text

Analyses

| Query | Fields | Result |
|---|---|---|
| `analyses` | | the analyses in the order added: `name`, `type`, `visible`, the `def`'s fields, and what its type adds (above) or `error` |

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `cam` | left out when nothing of the CAM differs: `setups` (in `to`'s order, deleted ones where they were), `machines`, `nests`, `posts` and `holders`. Each change: the item's id (`cam_setup`, `cam_operation`, `cam_pattern` with one of its operations' ids, `cam_machine` with its name, `cam_tool` with its number, `cam_nest`, `cam_post`, `cam_holder`), `kind` (also `moved`), `name`, `moved`, `place` (`added after Pocket 1`), `fields` (`field`, `label`, `from`, `to`, `from_text`, `to_text`, `text`), `items` (a setup's operations and patterns, a machine's tools), `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

# Construction geometry, measuring and analyses

Each command, query and feature type of this topic has one entry here:

- analyses: [Analyses](#analyses) (the commands that keep them and the
  `analyses` query), [Section Analysis](#section-analysis),
  [Draft analysis](#draft-analysis), [Minimum radius analysis](#minimum-radius-analysis),
  [Minimum distance](#minimum-distance), [Surface quality analyses](#surface-quality-analyses),
  [Accessibility analysis](#accessibility-analysis), [Thickness analysis](#thickness-analysis),
  [Symmetry Check](#symmetry-check), [Curvature comb](#curvature-comb),
  [Interference](#interference), [Surface type analysis](#surface-type-analysis),
  [Tolerance stack](#tolerance-stack),
  [Manufacturing check](#manufacturing-check);

## Analyses

Analyses kept in the document (`core/model/src/document/analyses.rs`): the
browser's Analysis folder. Each is a `def` with a `type`:

| `type` | Default names | What it is | The `analyses` query adds |
|---|---|---|---|
| `section` | `Section1`, … | [Section Analysis](#section-analysis) | `section` {`origin`, `normal`} |
| `print` | `Print1`, … | a [print analysis](printing.md#print-analysis): its bodies, bed face and settings | `down` (the print direction at the marker) |
| `draft` | `Draft1`, … | a [draft analysis](#draft-analysis): its bodies, pull direction, flip, angle and refinement | `pull_direction` (the unit pull at the marker) |
| `point_cloud_deviation` | `Deviation1`, … | a [point cloud deviation](import-export.md#point-cloud-deviation): its cloud, body, faces, tolerance, sample count, sign and colour limit | — |
| `min_radius` | `MinRadius1`, … | a [minimum radius analysis](#minimum-radius-analysis) | — |
| `minimum_distance` | `MinDistance1`, … | a [minimum distance](#minimum-distance): its two selections' picks and its clearance | — |
| `zebra`, `curvature`, `isocurve`, `environment` | `Zebra1`, `Curvature1`, `Isocurves1`, `Environment1`, … | a [surface quality analysis](#surface-quality-analyses): its bodies and faces and its settings | a Zebra's `stripe_direction` |
| `accessibility` | `Accessibility1`, … | an [accessibility analysis](#accessibility-analysis): its bodies, method, direction or plane, flip, tool radius and obstacles | `approach` (where the tool comes from at the marker) |
| `interference` | `Interference1`, … | an [interference check](#interference) | — |
| `thickness` | `Thickness1`, … | a [thickness analysis](#thickness-analysis) | `limits` |
| `manufacturing` | `Manufacturing1`, … | a [manufacturing check](#manufacturing-check) | — |
| `curvature_comb` | `CurvatureComb1`, … | a [curvature comb](#curvature-comb) | — |
| `symmetry` | `Symmetry1`, … | a [symmetry check](#symmetry-check) | `plane` {`origin`, `normal`} |
| `surface_type` | `SurfaceType1`, … | a [surface type analysis](#surface-type-analysis): its bodies and faces | — |
| `tolerance_stack` | `ToleranceStack1`, … | a [tolerance stack](#tolerance-stack): its chain of dimensions, direction, gap and target | — |

Each analysis gets `error` in the `analyses` query instead, in words,
while what it needs is not there at the marker (a body, a face, a
reference, an obstacle, a cloud); the analysis stays and the application
shows it red with the reason. Each kind's own section says which.

## Section Analysis

- **`angle`, `axis`, `axis_occurrence`**: a section can be turned by an
  angle about an axis: `angle` (radians, default 0, not written when 0),
  `axis` (a line reference: a straight edge, a sketch line, a construction
  axis or an origin axis) and `axis_occurrence` (the axis' UID path from
  the design root, as `occurrence` is the plane's; inferred and checked
  the same way). The picked plane is first turned rigidly by `angle` about
  the axis, right-handed about the axis' direction, in design coordinates
  after both occurrence paths; then it is moved by `offset` along the
  turned normal; `flip` then reverses only the normal. An axis with angle
  0 leaves the plane as it is. `add_analysis` and `edit_analysis` refuse a
  non-zero `angle` without an `axis`, and an axis along the plane's
  normal; an analysis whose axis cannot be found at the marker gets the
  `analyses` query's `error` and cuts nothing, as a plane that cannot be
  found. Drawing section views cut by a Section Analysis follow its angle.

- The `analyses` query gives each section its `section`: {`origin`,
  `normal`} (the plane in design coordinates at the marker, offset, angle
  and flip applied; the origin is the plane's origin, see [References to
  geometry](core.md#references-to-geometry)), or `error` when the plane
  (or the axis) cannot be found there (a face of a body that is gone or
  rolled back).

### Section Analysis > A section through a pick

For the first two the axis points along its largest component (as an
[axis reference](core.md#references-to-geometry)) and the plane's turn about it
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
`error`, as a plane that cannot be found.

## Draft analysis

Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse an angle or a refinement out of
range, no body, a body that is not there at the marker, and a pull reference that
is neither a plane nor a line there (an origin point, a curved face, a
circular edge). The `analyses` query gives each draft analysis its file
form with `pull_direction` (the unit pull, flipped when it says so, in
design coordinates at the marker) or `error` (why a body or the pull
reference is not there, in words: "the pull direction: …"; the analysis
stays and the application shows it red with the reason). A design turned
by Reorient keeps its pull with the bodies: the design's +Z, an origin
datum or a fixed plane or axis becomes the one the turn takes it to.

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

## Curvature comb

**Kept as an analysis** (`add_analysis`, `edit_analysis`; files):
`{"type": "curvature_comb", "curves": [...], "teeth": 50, "size": 1,
"limit": 5}`, named `CurvatureComb<n>`: `curves` sketch curves (`{"sketch",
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

### Interference > Interference checks kept in the document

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
until it is edited or the body comes back (an undo). A body kept with its
occurrence counts as gone, with the same words and in the same count,
while that occurrence no longer places the body's component (deleted, or
placing another component since). Moving an occurrence into another
component (`reparent_occurrence`) takes the paths through it along.

## Surface type analysis

Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse neither a body nor a face, a
reference in `faces` that is no face, and a body or face that is not
there at the marker. The `analyses` query gives each its file form, or
`error` (why a body or face is not there, in words). A design turned by
Reorient keeps it as it is, and assembly moves rewrite its body uids and
face references as the surface quality analyses'.

## Interference over a motion

**Kept in the document.** `add_analysis` takes `motion` (the joint by its
uid), `clearance` and `checked` beside `bodies` and `threads` of a [kept
check](#interference-checks-kept-in-the-document); the query's `check` is
such a definition, ready to be kept (one kept without `checked` has no
`changed`, below). The `interference` query by `name` runs
it over its motion again. `checked` holds the state of the design it was run
on, and the `analyses` query then has `changed`: whether the bodies, the
components' places and whether they are grounded, the
motion or what moves with it differ from that state. Moving the checked
joint itself is no change, nor is saving the design and opening it again; a
design opened and not recomputed yet says `false`. For a check in one flexible `occurrence` it is
the joint in that occurrence that is no change; moving it in its own component, which moves
the component's other occurrences, is one. A check whose joint or study
is gone has its `error` in words.
A check over a whole turn without limits is kept
with where the turn began, `start` in its `motion` (the query's `check` has
it, `add_analysis` and `edit_analysis` write it where it is missing), so it
goes over the same range again wherever the joint is driven.
Making an occurrence flexible or rigid is a change, and so is moving a free
part or a free joint of a flexible occurrence that the check does not move
itself. Moved by a drag, the checked joint is no change either, when the
parts it moves are held to something grounded or to the design's own
geometry.

### Commands > reorient_design

Reorient Design turns the whole design by 90, 180 or 270 degrees about
the origin's X, Y or Z axis, for a design started on the wrong origin
plane. One undo step, `Reorient Design`:

- The result: `turn` (in words), `matrix` (the rotation's rows), the
  `features` whose definitions it rewrote, the `moves` it added,
  `occurrences` whose placements it turned, and the counts of turned
  named `views` (with the Render workspace's shots), section `analyses`
  and `lights`.

### Interference checks > Interference checks kept as analyses

- **A body that is gone.** While a kept check's body is gone (deleted,
  or past the marker) the `analyses` query gives its `error` in words
  without the body's id (`one of its bodies is not in the design at the
  timeline marker: edit the check to choose its bodies again`, `2 of its
  bodies are not in the design at the timeline marker: …`), the query by
  its name is refused with the same words, and the check stays until it
  is edited or the body comes back (an undo). A body kept with its
  occurrence counts as gone, in the same words and in the same count,
  also while that occurrence does not place the body's component (the
  occurrence deleted, or placing another component).

### Point clouds > Point Cloud Deviation

The `analyses` query gives it `error` while its cloud or body is not
there ("the point cloud Scan is gone"). In the application: Inspect ›
Point Cloud Deviation (app/COMMANDS.md "Point Cloud Deviation").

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
below are asked for the parts that are on. The application's panel fills
its Bed face with a body's print bed face when exactly one of the
analysed bodies has a usable one ([Print bed faces](#print-bed-faces));
the analysis keeps its own `bed_face`.
