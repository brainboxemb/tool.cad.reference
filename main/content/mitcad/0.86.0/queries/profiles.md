{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "profiles",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/profiles.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/profiles.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `profiles` | `hashes`, `sketch` (optional, mitcad#1269: a sketch's uid or name, as [Feature names are not unique](#feature-names-are-not-unique-mitcad1107) reads it; only that sketch's regions; a name or uid no sketch has is refused), `measures` (optional, mitcad#1587: each region's `area` and `center`; MCP asks for them), `point` (optional, `[u, v]` in sketch coordinates, mitcad#1587: only the region that holds it) | `sketch`, `sketch_name`, `component` (mitcad#3642: the sketch's component, `C0` for the root's; the profile commands take a region by themselves only of the active component), `region`, `consumed` (an extrude uses it), `face_bounded`: true when an implicit supporting-face boundary participates; `outline` (mitcad#2194: whether the region is in its sketch's outline set, false for a hole's disc; left out for a face-bounded region and for a sketch whose closed curves cross) and `curves_cross` (true on every region of a sketch whose closed curves cross, see [The outline set](#the-outline-set-mitcad2194)); with `"hashes": true` also `hash` (16 hex digits of the region's geometry and sketch frame: the same while the profile's face would be the same); with `"measures": true` also `area` (mm², the outer loop less the holes, exact on its curves: lines, arcs, circles, ellipses, elliptical arcs and splines, mitcad#3714) and `center` (its centre of area, `[u, v]`, exact too); `point` decides on the curves themselves (a point 1e-6 mm inside a curved edge is found), see [Exact profile measures](#exact-profile-measures-mitcad3714) |

### Feature definitions > extrude

- `profiles`: regions of one sketch, a set (see [Profile
  selections](#profile-selections)); touching regions fuse into one body
  (and taper as one region).

- `thin` (optional): `{"location": "side1" | "center" | "side2" | "both",
  "thickness": t, "thickness2": t2, "side2": {"location": …, "thickness": …,
  "thickness2": …}, "curves": <curves>}`: walls along the profile curves
  instead of the regions. Side 1 lies away from the region's material
  (outside the outer boundary, into a hole), side 2 towards it; `both`
  puts `thickness` on side 1 and `thickness2` (only there, and needed
  there) on side 2 (mitcad#463). `side2` is the wall of side two of a
  two-sided or symmetric extent when it differs.
  - `curves` (mitcad#463): walls along these sketch curves instead,
    `{"sketch": "F1", "curves": ["c1", "c4"], "chain": false}` (a
    [path](#paths)'s curves, any order; `chain` adds the curves joined to
    them end to end); the extrusion then has no `profiles` (refused with
    them). The curves make chains: runs joined end to end through points
    where exactly two of them meet, open or closed; walls that meet or
    cross (a T, a cross) make one solid. A closed chain walls like a
    region's boundary: side 1 outside the area it encloses, side 2 inside.
    An open chain runs so that it bends to its left (with its chord it
    encloses an area counter-clockwise about the sketch normal), a
    straight one the way its first listed curve was drawn; side 1 lies to
    its right, side 2 to its left (towards where it bends), and its ends
    are square to it; corners are mitred. A wall thicker than a curve's
    radius on its inside, or one that folds over itself, fails.
  - `edges` (mitcad#3535): walls along edges of one body instead,
    `{"body": "F2.b0", "edges": ["E{…|…}", …]}`, as along sketch curves;
    with `profile_face`, walls around that face's boundary loops. See
    [Thin Extrude of a body face or body
    edges](#thin-extrude-of-a-body-face-or-body-edges-mitcad3535).

- `profile_face` (optional, mitcad#535): `{"body": "F2.b0", "face":
  "F2:end(r{…})"}`, a planar face of a body as the profile instead of
  `profiles`: its bounded area, holes kept, swept along its outward
  normal (against it with `flip` or a negative distance) by
  `Kernel::extrude_face` (`geometry/src/face_extrude.cpp`). The face is a
  topological name found on its body at the feature's point of the
  timeline on every recompute (a face a sketch change renamed is found
  again, with the warning of [renamed faces](#faces-edges-and-vertices-a-sketch-change-renamed)),
  so an upstream edit moves or resizes the extrusion with the face; the
  body is read in the feature's component, and the feature depends on it
  and on the features the name refers to. It takes every extent of
  profiles (mitcad#2033): `distance`, `symmetric`, `to_object`,
  `through_all` (one way or `both_sides`) and `two_sides` of any of
  their sides, each side with its `taper` as for profiles (mitcad#541:
  the outside grows away from the face and its holes shrink with a
  positive taper; up to an object only along the face's normal). Up to
  an object: a plane, a face (its surface continued, or `chained` with
  the faces next to it), a body (its first face reached, or `through`
  it), a point or a line (the plane through it parallel to the face), of
  the face's own body or another one, moved by the side's `offset`; the
  face's prism past it, trimmed where it reaches it (the caps there
  named as the side's far cap). The stepped block's lower top extruded
  `to_object` the higher top's face with `join` fills the step: one
  level body. Through all: past every participant body (all bodies when
  none are listed) from the face, as for profiles (`there are no bodies
  in the extrude direction` when none lies that way). From the face
  (`profile_plane`) or an `offset` along its outward normal, and a
  `direction` of its own (mitcad#541, not in the face's plane; the
  distances along it, a taper growing the face in its plane by
  `d tan(taper)` at distance `d`); no `profiles`, `surface`,
  `curves`, `wrap`, `cut_scope` or start object (refused: `an extrusion
  of a body face starts at the face or offset from it`, `… takes no
  sketch profiles`, `… has no surface, curves or wrap`, `…
  works on the bodies of its own component, without cut_scope`); with
  `thin`, walls around the face's boundary loops ([Thin Extrude of body
  geometry](#thin-extrude-of-a-body-face-or-body-edges-mitcad3535)). Two
  sides built apart (a taper or a target) leave no face between them
  (`mid(<face>)` only where their shapes differ). A face that is gone,
  not planar without a `direction` (`face F3:side0 is not planar: an
  extrusion takes a planar face …`; a curved face goes along a
  `direction` only, as its prism, without a taper or offset), a mesh
  body's, or names several faces fails the feature; no other profile is
  ever taken instead. Operations and participants as
  above (automatic operation too). Faces: `side(<edge>)` from each edge of
  the face, by the edge's name in the body (a surface body's free edge,
  which has none, by its index among the face's edges:
  `side(2)`), `start(<face>)` and `end(<face>)` keyed by the stored face
  reference, the caps as for profiles below:
  `F5:side(E{F2:end(r{…})|F2:side(c1[c4,c2])})`, `F5:end(F2:end(r{…}))`.

### Feature definitions > Profile selections

The `profiles` of extrude, revolve, sweep and helix select an area of
their sketch (mitcad#199), the same in a preview and in the feature:

- A selectable area is one profile region: a face of the planar
  arrangement of the sketch's curves with its holes, as the application
  shows and highlights it. Nested and overlapping shapes are separate
  regions: squares A, B and C, each inside the one before, make the ring
  between A and B (B its hole), the ring between B and C and the square C;
  two overlapping shapes make each one's own part and their overlap.

- A sketch whose plane is a planar body face also uses that face's named
  boundary edges in the arrangement (mitcad#1138). They are transient
  profile geometry, not sketch entities or projections. A line across the
  face splits it; an octagon inside a circular face adds the region between
  them. Construction curves do not split profiles, face holes stay holes,
  and closed sketch regions outside the face remain selectable.
  Such regions carry `"face_bounded": true` in `profiles` and the `sketch`
  query's `regions`. Their keys use `b{<edge>}` for a boundary curve, for
  example `r{b{E{F2:end(r{c2})|F2:side(c2)}}}`. A one-sided open edge
  constructed from a sketch profile instead uses
  `b{O{<source profile face>|<source segment>}}`, for example
  `b{O{F2:patch(r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]})|c1[c4,c2]}}`
  (mitcad#1142). This names the actual source profile segment in its
  creating face's namespace; a profile Patch accepts regions of one
  sketch only. It is not an edge index, a coordinate-derived identity or
  a fictitious pair of adjacent faces. Existing `b{E{...}}` names do not
  change. Intersection ends use the
  same curve names; face edges in a hole also participate in the region's
  key. These are ordinary profile references accepted by Extrude, Revolve
  and the other profile consumers, including previews and joins or cuts.
  Boundaries follow the supporting body on recompute. Redefining the
  sketch onto another plane, or offsetting it off its face, removes them;
  a feature using one then reports `has no profile`, rather than falling
  back to a remaining region sharing only a sketch curve. Source-profile
  boundary provenance follows explicit operation history and survives
  stored results and save/reopen. Ordinary face and edge selections keep
  their existing names; `O{...}` is a profile-boundary reference only.
  A boundary without a usable named edge or unambiguous source-profile
  provenance retains the sketch's own regions and reports a warning that
  face-bounded profiles are unavailable. History that merges distinct
  provenance references or splits one into ambiguous boundary pieces is
  diagnosed rather than numbered by geometry.
  A reference whose key has no boundary curve and is not one of these
  regions (a region of the sketch's own curves that the face's edges cut:
  a design saved before they bounded profiles, or a face that changed
  under the sketch) means the region the sketch's curves bound by
  themselves: it is found exactly, without a warning, not as the
  face-bounded piece most like it (mitcad#1182).

- The face's edges and the outline a sketch got when it was made
  (`sketch.create` with `project_face`, a projection with
  `"automatic": true`) are **automatic boundaries**: geometry the user
  neither drew nor chose, which does not split what the user drew
  (mitcad#2197). The sketch's other profile curves (drawn curves, texts,
  projections the user made) are its **own curves**, and an **own area**
  is a region of the own curves alone, with its holes. An own area is one
  profile region whatever automatic boundaries cross it, keyed as without
  them: a circle across the face's edge is one disc (`r{c5}`), a
  rectangle reaching past the face is one region with its holes, and a
  hole of the face inside it makes no hole in it. Outside every own area
  the automatic boundaries bound regions as above: the face's leftover
  around the shapes, a region closed by drawn lines and the face's edge,
  the face alone. A line across the face still splits it (a line closes no
  area), and so does an edge the user projected: a projection the user
  made is a choice. A 3D sketch on a face follows the same rule. There is
  no preference for it: the regions are part of the design. A reference to
  a piece the rule before made (a key with an automatic boundary inside an
  own area, as designs saved before mitcad#2197 have) still means that
  piece, found exactly and without a warning, so that saved designs keep
  their bodies; new picks take the own area. A face outline projected by
  hand, and the outline of a design saved before the flag existed (it
  cannot be told from a Project of the face as the sketch's first step),
  count as the user's. Curves of the automatic outline the user chose with
  `sketch.set_profile_boundary` (the projection's `boundaries`) are own
  curves too ([Profile Boundary](#profile-boundary-mitcad2551)).

- The selected area is the odd/even (XOR) composition of the selected
  regions: covered by an odd number of them, it is extruded. Regions of one
  sketch never overlap, so that is each selected region once: the outer
  ring alone is A minus B (its hole stays a hole, it is neither filled nor
  taken away twice), the outer ring and C are A minus B plus C (A xor B
  xor C), all three regions are A; the two own parts of overlapping shapes
  leave their overlap out (their xor). The order of the list does not
  matter for the area.

- The list is a set: a reference listed twice is read once (a definition
  keeps it once), and references that find the same region (a key that
  changed with the sketch and the current key) use it once. Neither is an
  error; an empty list is (`no profiles selected`).

- Toggling is the application's: a click on a selected region takes its
  entry out (every entry that finds that region; a click on one piece of
  a region a sketch edit split takes out that piece, the reference's
  other pieces staying listed under their own keys, mitcad#410), a click
  on another one adds it ([app/COMMANDS.md](../../../app/COMMANDS.md), "Selection
  inputs").

- The `profile` query (`sketch`, `region`) gives the region a reference
  means now: `sketch`, `region` (its current key: the same key, or the main
  region found when the sketch changed), `regions` (the current keys of
  every region it means, the main one first: more than one when a change
  split it), `exact` (the key is the region's own); null when no region
  shares a curve with it. `profile_shape` (the bridge) draws all of them.

### Feature definitions > revolve

- `profile_face` (optional, mitcad#539): `{"body": "F2.b0", "face":
  "F2:side(c1[c4,c2])"}`, a planar face of a body as the profile instead
  of `profiles`, as an extrusion's `profile_face`: its bounded area, holes
  kept, turned about the axis by `Kernel::revolve_face`
  (`geometry/src/face_revolve.cpp`). The face is found by its topological
  name on every recompute; the feature depends on its body and on the
  features the name refers to. Extents `angle`, `full`, `symmetric` and
  `two_sides` (as for profiles: a negative single angle turns the other
  way, a side of nothing leaves one side); no `profiles`, `surface`,
  `curves`, `project_axis` or `to_object` (refused: `a revolution of a
  body face …`). A face that is gone, not planar, a mesh body's, names
  several faces, crosses the axis or has the axis through it fails the
  feature; no other profile is taken instead. Faces: `side(<edge>)` from
  each edge of the face off the axis (by the edge's name in the body, an
  edge without one by its index among the face's edges), `start(<face>)`
  and `end(<face>)` keyed by the stored face reference, as for profiles
  below; a full turn has no caps.

### Feature definitions > sweep

- `profiles`: regions of one sketch (touching regions sweep together,
  holes stay holes). The sweep starts where the path crosses the
  profile's plane (the crossing nearest to the profile's regions
  themselves, the first along the path of crossings equally near within
  a micrometre, mitcad#2836), or at the path's point nearest to the
  middle of the profile's bounds; a profile beside the path is swept as it
  is placed against it.

#### Feature definitions > sweep > A body face as the profile

`"profile_face": {"body": "F2.b0", "face": "F2:end(r{…})"}` instead of
`profiles` sweeps a planar face of a body (as an extrusion's and a
revolution's `profile_face`): its bounded area with its holes, found by
its topological name on every recompute, its plane the profile's
(`Kernel::face_sweep`); the body is left as it is. Faces: `side(<edge>)` by
the edges' names in the body (an edge without a name by its index among
the face's edges), the caps `start(<face>)` and `end(<face>)` keyed by
the stored reference. Perpendicular or parallel, with a frame or a fixed
binormal; refused with `profiles`, `curves`, `surface`, a twist, a taper,
an end scale, guide rails or guide surfaces. A face that is gone, not
planar or of a mesh body fails the sweep (`geometry/tests/test_sweeps.cpp`,
`test_face_sweep`). The Sweep command does not open such a sweep (its
profiles are a sketch's); the FreeCAD import's pipes of a face are these.

#### Feature definitions > sweep > Fixed curves of a surface sweep

`"fixed_curves": [...]` (the curves of a path's
[`fixed_curves`](#paths)) with `"surface": true` sweeps curves that no
sketch can hold, lying in no plane, into walls without caps, as a surface
sweep's `curves`: their chains (open or closed) along the path, faces
`side(fixed<n>)` by the curves' places in the list. The sweep starts where
the path meets the plane through the first curve's start square to the
path at its start. Refused with `profiles`, `curves`, `profile_face`, a
solid sweep, a join or cut, a twist, a taper, guide rails, guide surfaces
or a frame. The FreeCAD import's Part sweeps of a section in no plane are
these.

#### Commands > Timeline and parameters > Feature names are not unique

A field that takes a feature by uid or name (a script's `feature` and
`sketch` expectations, `export_sketch`'s `sketch`, the `joint` of
`drive_joint` (also previewed), `add_motion_link`, `add_motion_study`,
`edit_motion_study`, `set_study_key` and `remove_study_key`, the
`profiles` query's `sketch`) reads it so:

- the uid of an existing feature is that feature;

- a name one feature has is that feature (a field of one kind then says
  when it is not of that kind: `Holder is not a joint`);

- a name several features have is refused with their uids and kinds,
  `Holder names several features: F1 (sketch), F2 (extrude); give the
  uid`, unless the field takes only one kind and exactly one of them is
  of that kind: a `sketch` field and one sketch named Holder find that
  sketch.

## Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.create` | `plane` (default `xy`; `xz`, `yz`, a construction plane `"F5"`, `{"face": …, "body": …}` or a curved face `{"face": …, "body": …, "developed": {"angle": …}}`, see [Sketches on cylindrical and conical faces](#sketches-on-cylindrical-and-conical-faces)), `frame`, `name` (optional), `occurrence` and `context` (optional: a plane of another component, see [Geometry of other components](commands-2.md#geometry-of-other-components)), `upright` (default false; see [An upright sketch frame](#an-upright-sketch-frame)), `project_face` (default false: on a planar face, its outline projected into the sketch, linked, in the same undo step; see [The face's outline in a sketch on a face](#the-faces-outline-in-a-sketch-on-a-face)) | result `uid`, `name`; with `project_face`, `projected` (the outline's entities) or `warnings` (why it was not projected) |
| `sketch.add_rectangle` | `corner` [x, y] (a position only: the corner is a new fixed point; `sketch.rectangle` takes point ids), `width`, `height` (values) | a dimensioned rectangle: fixed first corner, horizontal and vertical constraints, `width` and `height` dimensions; result also `curves`, `region` |
| `sketch.add_circle` | `center` [x, y] (a position only: the centre is a new fixed point; `sketch.circle` takes a point id), `diameter` (value) | fixed centre and a diameter dimension; result also `curves`, `region` |
| `sketch.add_point` | `at` [x, y] (a position: the new point; its coordinates may be expressions, mitcad#1897), `fixed` | |
| `sketch.add_line` | `start`, `end` (point inputs), `construction`, `centerline`; `mode` (optional): `two_point` (the default: `start`, `end`) or `midpoint` (`center`, `end`: the line runs through `center` to `end` and as far on the other side; mitcad#1393) | `midpoint` makes a point at `center` (or takes the existing point given) and holds it at the line's middle with a `midpoint` constraint; `made`: the line |
| `sketch.rectangle` | `mode`: `two_point` (`a`, `b` corners), `three_point` (side `a`–`b`, `c` on the opposite side: a position [x, y] only), `center` (`center`, `corner`); `a`, `b`, `center` and `corner` are point inputs (an existing point is that corner, or the centre point held at the diagonal's middle, mitcad#1269); `construction`; `radius` (value, optional: rounded corners, [Rounded rectangles and fillets of several corners](commands-2.md#rounded-rectangles-and-fillets-of-several-corners)) | four joined lines (counter-clockwise), horizontal and vertical (perpendicular for `three_point`), a construction diagonal with the centre at its midpoint for `center`; with `radius` also four arcs (`made`: the lines, then the arcs) |
| `sketch.circle` | `mode`: `center` (`center` point input, `radius`), `two_point` (`a`, `b`: a diameter), `three_point` (`a`, `b`, `c`), `two_tangent` (`lines` [2], `radius`, `near`: a position [x, y] only), `three_tangent` (`lines` [3]); `construction`; `a`, `b` and `c` are point inputs: an existing point is held on the circle with a `coincident` (mitcad#1269) | tangent constraints for the tangent modes |
| `sketch.arc` | `mode`: `three_point` (`start`, `through`, `end`), `center` (`center`, `start`, `end`: the direction of the end, a position [x, y] only, `clockwise`; the result's `inputs.end` is the arc's end point on that side, the end as written also for a clockwise arc, mitcad#3713), `tangent` (`from`: an end point of a curve, `end`), `normal` (`from`: an end point of a line or a circular arc, `end`: the arc leaves `from` square to that curve, toward the side `toward` is on, a position [x, y], else the side `end` is on; mitcad#1393, mitcad#1608); `construction`; the other points are point inputs: `start` and `end` are the arc's ends, `center` its centre point, and an existing point as `through` is held on the arc with a `coincident` (mitcad#1269) | `tangent` adds a tangent constraint; `normal` holds the arc's centre on the line with a `coincident`, or adds a construction line from the circular arc's centre to `from` that the new arc is tangent to |
| `sketch.polygon` | `center`, `vertex` (point inputs, mitcad#1269: an existing point as `center` is the polygon's centre point, no new one is made; as the `vertex` of an inscribed polygon it is the first corner; a circumscribed polygon's `vertex` is a position [x, y] only), `sides` (3–256), `inscribed` (default true; false: `vertex` is a side's middle), `construction` | joined lines that stay a regular polygon (four degrees of freedom: placement, orientation, size; mitcad#303): inscribed, equal sides with the corners on a construction circle; circumscribed, the sides tangent to a construction circle and the corners on a second construction circle around the same centre point (the first circle is the one through `vertex`). Polygons stored earlier keep their constraints |
| `sketch.slot` | `mode`: `center_to_center` (`a`, `b`), `center_point` (`center`, `end`: an end's centre), `arc` (`center`, `start`, `end`: the direction of the far end, a position [x, y] only); `width`; the other points are point inputs: an existing point is that end arc's centre, the slot's middle (held at its centre line's middle) or the arc slot's centre (mitcad#1269); `construction` (bool, default false: the outline is construction geometry too, mitcad#3321) | two end arcs, two tangent sides, a construction centre line or arc with the arc centres at its ends, equal end arcs |
| `sketch.ellipse` | `center` (point input), `major` (end of the major axis; a point input, mitcad#1269), `minor_radius`, `start` and `end` (point inputs; an elliptical arc), `construction` | |
| `sketch.spline` | `points` (point inputs), `degree` (optional), `closed` (optional, mitcad#783), `tangents` (optional, mitcad#2627), `construction` | without `degree` a cubic through the points; with it, a B-spline with these control points; `closed` (fit points only, at least three): the cubic runs on from the last point back to the first and is smooth through it; `tangents` (fit points only): each point's own tangent `[dx, dy]` or `null` ([Tangent handles of fit point splines](#tangent-handles-of-fit-point-splines)) |
| `sketch.conic` | `start`, `end`, `apex` (point inputs: the ends and the shoulder), `rho` (optional, 0.5: a number between 0 and 1, a parameter's name or an expression), `construction` | a conic whose end tangents meet at `apex`; `made` is the conic; refused in words for `rho` outside (0, 1), two of the points at one place and `apex` on the line through the ends; see [Conic curves in a sketch](#conic-curves-in-a-sketch-mitcad2236) (mitcad#2236) |
| `sketch.set_rho` | `curve` (a conic), `rho` (a number, a parameter's name or an expression; `""` stops it following a parameter) | one undo step `Change Rho in <sketch>`; see [Conic curves in a sketch](#conic-curves-in-a-sketch-mitcad2236) |
| `sketch.add_text` | `text`, `at` (or `frame`; `at` is a position [x, y] only: a text has no point there), `height`, `angle`, `font`, `bold`, `italic`, `align`, `valign`, `spacing`, `frame` (three point ids, or `{"corner": [x, y], "diagonal": [x, y]}`: a new construction rectangle, turned by `angle`), `path`, `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing`, `pen_align`, `ink_top`, `no_kerning`, `glyphs` (stored outlines, see the sketch definition's `texts`), `font_file` (a font file's path instead of `font`, mitcad#473: the file's family becomes `font`, its outlines of the text are stored; a file that cannot be read or is not a font is refused), `value` (a text parameter's name or a text expression the text follows, [Text parameters](commands-2.md#text-parameters); `text` may then be left out) | the glyphs bound profiles |
| `sketch.edit_text` | `id`, and any of `text`, `at`, `height`, `angle`, `font`, `bold`, `italic`, `align`, `valign`, `spacing`, `path`, `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing`, `pen_align`, `ink_top`, `no_kerning`, `font_file` (a font file's path; `""` leaves the file for `font`), `value` (a text parameter's name or a text expression the text follows; `""` stops it following one, [Text parameters](commands-2.md#text-parameters)) | a new `text`, `font`, `bold` or `italic` drops the text's stored `glyphs`; for a text in a font file it stores the file's outlines again (refused when the file is not there, or when its path came with the design and no `font_file` is given, mitcad#929), and another `font` leaves the file |
| `sketch.add_constraint` | `constraint`: as in the definition, without `id` | a `coincident` between the end points of two curves merges them into one point (see [Points that become one](#points-that-become-one)): the result has no new constraint, `removed` lists the removed point (and what the merge dropped), and `merged` is `{"kept": "p3", "removed": "p7"}`; a constraint that older geometric constraints imply in part replaces them: `removed` lists them and `implied_removed` is `[{"constraint": "k1", "type": "horizontal"}]` (see [A constraint that replaces one it makes redundant](#a-constraint-that-replaces-one-it-makes-redundant)); `auto` (default false): only when safe, nothing else changes (see [Constraints a drawing tool adds automatically](commands-2.md#constraints-a-drawing-tool-adds-automatically)); `check` (default false): nothing changes, the answer `{"check": true}` says it would be added, else it is refused as it would be (see [A constraint only checked](#a-constraint-only-checked)); `near` (`[x, y]`, optional): where the curves were picked, for a `perpendicular` of a line and a spline (see [Perpendicular to a spline at the picked place](#perpendicular-to-a-spline-at-the-picked-place-mitcad3946)) |
| `sketch.add_dimension` | `dimension`: as in the definition, without `id`, `value`, `driven`; `value` (default: what it measures now), `driven`, `text` [x, y] | |
| `sketch.set_dimension` | `dimension` (`k3`), `value` | a number or an expression changes the dimension's own parameter; a parameter name makes the dimension use that parameter; `name = expression` renames its parameter and sets it (see [Values](#values)); a value that uses the dimension's own parameter keeps that parameter as a user parameter, and its bare name only moves it there (result `user_parameters`, mitcad#1535; see [Values](#values)); a driven dimension becomes driving (its reference parameter becomes its parameter, under the same name) |
| `sketch.set_driven` | `dimension`, `driven` (default true) | driving again keeps the measured value; driven, its own parameter becomes its reference parameter |
| `sketch.set_signed` | `dimension` (a `horizontal_distance` or `vertical_distance`), `signed` (default true) | the point stays where it is: a driving value is negated where `b` lies on the negative side (see [Signed point dimensions](commands-2.md#signed-point-dimensions)) |
| `sketch.set_diameter` | `dimension` (a `radius` or `diameter`), `diameter` (default true; false: a radius) | in place, driving or driven as it is; what uses its parameter keeps its value; undo step `Make Diameter in Sketch1` / `Make Radius in Sketch1` (see [Radius and diameter switched in place](#radius-and-diameter-switched-in-place-mitcad3213)) |
| `sketch.set_dimension_text` | `dimension` (`k3`), `text` [x, y] | where the value is shown; undo step `Move Dimension in Sketch1` |
| `sketch.set_active` | `items` (constraints and dimensions, `k3`), `active` (default true), `reason` (optional, with `active` false) | inactive ones are kept but left out of the solve; activating is refused when the sketch then does not solve or is over-constrained; `made` lists the items whose state changed; undo step `Activate in Sketch1` / `Deactivate in Sketch1` (see [Inactive constraints and dimensions](commands-2.md#inactive-constraints-and-dimensions)) |
| `sketch.redefine_plane` | `plane` (optional, as `sketch.create`), `occurrence`, `context`, `offset`, `x`, `y`, `angle` (values; left out: kept, a plain zero: none), `flip`, `upright` | the sketch moved to another plane or face and placed there; a plane after the sketch is refused; undo step `Redefine Plane of Sketch1` (see [Redefine Sketch Plane](commands-2.md#redefine-sketch-plane)) |
| `sketch.remove` | `items`: `p3`, `c4`, `t5`, `k6` | a point takes the curves that use it, a curve its points no other curve uses; constraints and dimensions on removed entities go too; a curve or point a derived offset computes (a spline or ellipse chain's) is refused, its source goes with the offset (mitcad#361); an offset (`k8`) removed leaves its curves as plain sketch geometry, no longer tied to its source (mitcad#1755, see `offsets` in the sketch definition); a pattern (`k5`) removed leaves its originals and copies where they are as plain sketch geometry (Free Pattern), and a pattern's copy removed leaves its instance out of the pattern (`skipped`, mitcad#2007, see `patterns` in the sketch definition); a projected point that a curve of the sketch's own uses (its end, its centre or another of its points) stays as an ordinary point of that curve, only its projection goes (mitcad#3182, see [Deleting a projected point a curve uses](#deleting-a-projected-point-a-curve-uses)) |
| `sketch.set_construction` | `curves`, `construction` (default true) | |
| `sketch.set_centerline` | `lines`, `centerline` (default true) | |
| `sketch.set_fixed` | `entities`, `fixed` (default true) | |
| `sketch.drag` | `entity`: a point with `to` [x, y], or a curve with `by` [dx, dy] or `radius`; or `entities` (points and curves) with `by` | pulls as far as the constraints allow; a derived offset's curve or point pulls its source chain by as much; `entities` drags a selection together (see [Dragging a selection](#dragging-a-selection)) |
| `sketch.move` | `entities` and/or `texts` (texts moved or copied with them, mitcad#1911; see [Moving and copying texts](#moving-and-copying-texts)), and `by` [dx, dy], or `from` and `to` (point inputs: Point to Point, by `to` − `from`, both read before the move; mitcad#1563), or `rotate` {`center` (point input; left out: the entities' middle, mitcad#1563), `angle`}; `copy`; `hold` (constraints added after the move where it was dropped, a moved entity standing for its copy, mitcad#1645; see [Holding moved geometry where it was dropped](#holding-moved-geometry-where-it-was-dropped)); a move is read once: a coordinate written as an expression in `by`, `from`, `to` or `rotate`'s `center` is refused in words (mitcad#1912) | a move keeps the constraints (the points are dragged); a copy copies the constraints among the entities; a derived offset's curves move their source chain, their copies are ordinary curves; `made` lists the copies; a rotation turns what holds the moved geometry to the axes, see [Rotating sketch geometry](#rotating-sketch-geometry) |
| `sketch.trim` | `curve`, `at` [x, y] | removes the piece around `at` between its cuts: where other curves cross it and at every lone point and other curve's end lying on it (not another curve's centre, an ellipse's major point, a conic's shoulder or a spline's inner point; within a millionth of the sketch's size, at least 1 mm; never its own ends, centre or fit points, and no cut at an open curve's own end), the piece the app's Trim and Break preview (mitcad#3681); a curve with no cut, a closed one with fewer than two, is deleted; a cut at a point lying on the curve ends there in that point, whose point-on-curve constraint on the curve goes; a cut end on an existing point becomes that point, so that both curves of a crossing trimmed there share one end; a projected or computed point holds it with a point-to-point `coincident` instead, and elsewhere (a T) the end is a new point on the crossing curve (mitcad#1191, see [Points that become one](#points-that-become-one)); a joined end that meets a curve there tangentially gets a `tangent` to it, and a `tangent` that held the cut-off end to a curve no longer touching it then goes (mitcad#1220, same section); a curve trimmed in the middle falls into two, a line's pieces `collinear` and an arc's or an elliptical arc's `equal`, so that they stay on one line or curve (mitcad#1314); of a closed spline the rest becomes a spline by control points (mitcad#783); refused for a projected curve (linked or not: `sketch.convert_projected` first, mitcad#357, also for `sketch.extend`, `sketch.fillet` and `sketch.chamfer`); on a curve an offset made (either kind) all of that offset's curves first become plain sketch geometry, no longer tied to the source nor made again from it, with the note `the offset is no longer linked to its source` (mitcad#1755, also for `sketch.extend`, `sketch.fillet` and `sketch.chamfer`; see `offsets` in the sketch definition); on a pattern's curve (an original or a copy) that pattern is first freed into plain sketch geometry, with the note `the pattern's copies are now plain sketch geometry` (mitcad#2007, also for `sketch.extend`, `sketch.fillet` and `sketch.chamfer`; see `patterns` in the sketch definition); a trim or an extension that ends on a derived offset's curve ends in a plain point, since its curves take no constraints (mitcad#361) |
| `sketch.extend` | `curve`, `at` | extends the end nearest `at` (a line or an arc) to the next curve; an arc extended all the way round becomes a circle; reaching an existing point joins it (a shared end; a projected or computed point holds the end with a point-to-point `coincident` instead), elsewhere the end lies on the curve; result `joined`: the point reached, when it joined one (see [Points that become one](#points-that-become-one)) |
| `sketch.extend_to_meet` | `a`, `at_a` [x, y], `b`, `at_b` [x, y] (lines and arcs, each picked on the part that stays), `result` (which result, nearest the picks first: 0, the default; counted round) | extends or shortens both curves to a point where their whole lines and circles meet, the two ends becoming one point; constraints and dimensions on the curves keep their meaning (a length or an arc length takes the new value); refused in words where they never meet; result `joined` (the shared point), `results`, `result`; see [Extend to Meet](#extend-to-meet-in-a-sketch-mitcad2178) (mitcad#2178) |
| `sketch.break` | `curve`, `at` [x, y] (with `mode` `point` also an existing point id), `mode` (`crossings`, the default, or `point`) | splits a curve into pieces that all stay (mitcad#2108): `crossings` (Break) at the cuts that bound the piece around `at`, on one side or both, found as `sketch.trim` finds them: crossing curves and sketch points lying on the curve (mitcad#3681; a crossing end on an existing point becomes that point, elsewhere a new point held on the crossing curve; a cut at a point lying on the curve splits there in that point, whose point-on-curve constraint goes); `point` (Split at Point) at the curve point nearest `at`, or at the existing point `at` names, which becomes the pieces' shared end (a projected or computed point holds a new end with a point-to-point `coincident`); the pieces share one point at each split; a line's pieces are `collinear`, each with the one before; an arc's or an elliptical arc's pieces keep the centre (and an ellipse's major point) and so stay on one circle or ellipse without an `equal`; a spline's pieces become splines by control points, `tangent` where they meet when the sketch still solves with it; a circle or an ellipse breaks between the two cuts around `at` into two arcs (the curve keeps the rest, a new curve the piece around `at`), a closed spline into two splines; constraints and dimensions of the curve go to the piece they belong to: one on an end point keeps naming it (on the piece that has it), a point-on-curve goes to the piece the point lies on, a `tangent` or `smooth` to the piece at its point or the piece that touches the other curve, the rest stay on the first piece, which the others follow (a radius, a horizontal, a parallel); a `midpoint` on the curve goes (no piece has the old middle), and so do a line's `equal`, a `symmetric` of the curve and an arc length, each counted in `notes` in words; a line's `length` becomes a driven `distance` between its old ends, with a note; refused in words for a split at an end of the curve, where nothing crosses it and no point lies on it (`crossings`), for a closed curve with fewer than two cuts or that `point` would open at one point, and for a projected curve (`sketch.convert_projected` first); an offset's or a pattern's curve is first freed with `sketch.trim`'s notes; result: `made` (the pieces in order along the curve, the curve first), `notes`; one undo step `Break` (`Split at Point` for `point`), and a work step `break` (`split`) |
| `sketch.insert_spline_point` | `curve` (a spline), `at` [x, y] | a point on the spline where it is nearest `at`: a fit point between its neighbours, or a control point by knot insertion that keeps the shape exactly; result `made`: the new point; see [Insert Point on a spline](#insert-point-on-a-spline) (mitcad#836) |
| `sketch.remove_spline_point` | `curve` (a spline), `point` (one of its fit or control points) | the point leaves the spline, which stays: a fitted spline is fitted again through the rest, a spline by control points loses the point and one interior knot; constraints and dimensions on the point go with it (unlike `sketch.remove`, which deletes the spline with its point); refused in words where too few points would remain, for a point another curve uses, a projected or derived offset's curve, and the point where a spline by control points closes; see [Remove Point on a spline](#remove-point-on-a-spline) (mitcad#2326) |
| `sketch.fillet` | `a`, `b` (lines, circular arcs, elliptical arcs (mitcad#3233) or conics, ending together when either leg is curved), or `curves` and/or `points` (corners) for several corners; `radius` (value) | a tangent arc with a radius dimension; lines and arcs keep the old corner as a point on their underlying curve ([Fillets at corners of arcs](commands-2.md#fillets-at-corners-of-arcs)), and a length dimension of either line becomes a distance to it; a conic is trimmed to its exact piece with Coincident and Tangent at the join (mitcad#2255); several corners: one arc each, one radius dimension and the others Equal to the first ([Rounded rectangles and fillets of several corners](commands-2.md#rounded-rectangles-and-fillets-of-several-corners)) |
| `sketch.chamfer` | `a`, `b`, `distance`, and `distance2` or `angle` (values) | a line and its distance (and distance or angle) dimensions from the kept corner |
| `sketch.offset` | `curves` (a chain of joined curves, or one closed curve), `distance` (value), `corners` (`"sharp"`, default, or `"round"`: see [Rounded corners of offsets](#rounded-corners-of-offsets-and-partly-implied-constraints)), `constrained` (default `true`; `false`: the same curves as plain sketch geometry) and `construction` (default `false`): see [Offset's Constrain to Source and Geometry Type](#offsets-constrain-to-source-and-geometry-type-mitcad3860) | to the right of the chain direction (a closed curve: positive is out); one parameter for the distance; an `offsets` record (derived with ellipses and splines); result `constraints` [the offset's id] and `warnings`; a curve the same as another counts once, see [Projected outlines and their offsets](#projected-outlines-and-their-offsets); curves that vanish at the distance are left out and their neighbors trimmed to meet, named in the record's `dropped` and the result's `notes` (mitcad#1234, see `offsets` in the sketch definition); lines on one line across them are one result (`merged`), and a closed chain may fall into several outlines in one record (`outlines`, mitcad#1244); `sketch.trim`, `sketch.extend`, `sketch.fillet`, `sketch.chamfer` or `sketch.convert_projected` on one of its curves, or `sketch.remove` of the offset, frees its curves from the source as plain sketch geometry (mitcad#1755) |
| `sketch.edit_offset` | `offset` (`k8`), `distance` (value), `flip`, `corners` (`"sharp"` or `"round"`; left out, as they are) | the distance changes, `flip` moves it to the other side, other `corners` make it again with them (mitcad#1774); the curves keep their ids; when other curves vanish at the new distance the offset is made again, kept curves keeping their ids and a curve that comes back getting a new one (mitcad#1234) |
| `sketch.mirror` | `entities`, `axis` (a line `c4`, or the sketch's own axis `"x"` or `"y"`, made in the same undo step when the sketch has none, see [The sketch's axes and origin as entities](commands-2.md#the-sketchs-axes-and-origin-as-entities); mitcad#876) | copies with symmetric constraints (an ellipse copy also keeps an equal minor radius); points on the axis are shared; the axis line among `entities` is left out (refused only when nothing else is left), and a point whose curve is mirrored too (a circle's centre picked with the circle) gets no symmetry of its own, which would be redundant (mitcad#876); lines, circles and arcs that share points hold each point once (see [Mirror holds each point once](#mirror-holds-each-point-once-mitcad3491)) |
| `sketch.circular_pattern` | `entities`, `center` (point input; a new point is fixed, or, with a coordinate written as an expression, held by signed dimensions from the origin in both coordinates so that it follows the parameters, mitcad#1912), `count` (originals included), `angle` (value, default a full turn; negative: clockwise), `symmetric` (bool, default false: the originals are the middle instance of an odd `count`, the others turned to both sides, over `angle` in all; mitcad#2693), `radial_count` (default 1: rows outward along each turned direction, the first row included, at most 1000 instances in all) and `radial_spacing` (value, positive, needed for more than one row: the distance between rows along the line from `center` through the middle of the originals' points; mitcad#2693) | a `patterns` record; result `constraints` [the pattern's id] |
| `sketch.rectangular_pattern` | `entities`, `direction` (default [1, 0]), `direction2` (the second direction, at any angle to the first but parallel, refused then; left out: a quarter turn counter-clockwise from the first, mitcad#1969), `count` [n1, n2], `spacing` [s1, s2] (values, signed: a negative spacing goes against its direction, mitcad#447; not zero), `symmetric` ([bool, bool], default none: per direction the originals are the middle instance, an odd count, and the copies lie on both sides), `guide` and `size_increment` (mitcad#3525: see "Guided copies and size increments of sketch rectangular patterns") | as above |
| `sketch.edit_pattern` | `pattern` (`k5`), and any of `count` (n, or [n1, n2]), `angle`, `spacing`, `direction`, `direction2` (`null`: back to a quarter turn from the first; left out: kept), `center` (as `sketch.circular_pattern`'s), `entities` (the originals), `symmetric` (a circular pattern's bool, a rectangular one's [b1, b2]), `radial_count` and `radial_spacing` (a circular pattern's; a spacing stays stored when the rows go back to one; mitcad#2693), `guide` and `size_increment` (a rectangular pattern's, `null` takes one away; mitcad#3525) | the copies follow |
| `sketch.project` | `source`: an edge, a face (its outline seen along the sketch's normal: its boundary edges without the seams off the outline, and its silhouettes; see [Projecting a curved face](#projecting-a-curved-face), mitcad#1265) or a vertex of the bodies before the sketch (left out only for a section of a whole `body`, mitcad#736), or a curve or point of an earlier sketch, `{"sketch": "F1", "curve": "c4"}` / `{"point": "p3"}`, or `{"sketch": "F1"}` for all its curves (see [Projecting another sketch's curves and points](commands-2.md#projecting-another-sketchs-curves-and-points), mitcad#904), or a construction plane, axis or point or an origin datum, `{"datum": "F5"}` / `{"datum": "z"}` (a guide line or a point, see [Construction planes, axes and points as sketch references](#construction-planes-axes-and-points-as-sketch-references-mitcad3238)), `body` (optional; none for a sketch's geometry or a datum), `linked` (default false), `occurrence` and `context` (optional: geometry of another component, see [Geometry of other components](commands-2.md#geometry-of-other-components)), `section` (default false: a face's or a body's section curves, or the crossing points of an edge or of another sketch's curves, instead; see [Section curves in sketches](commands-2.md#section-curves-in-sketches)) | fixed reference entities, a curve or point the same as another of the source once; a planar B-spline seen edge on is the line between its extreme points (mitcad#389), as a conic is; a linked projection follows its source when the model changes, each entity the fresh curve of its kind most like it (`by_geometry` in its record, since 0.4.1); a projection without it (files of earlier versions, imports) follows only a source whose curves come back of the same kinds, in the same order and joined the same way, or the same curves listed in another order or from another start, only moved or resized (each pairs with one of its kind, none is left over and nothing tears; mitcad#1303), and otherwise keeps its geometry and warns (mitcad#249); one that cannot follow is repaired by [Project Again](#project-again); joined to the projected geometry already in the sketch, see [Projected outlines and their offsets](#projected-outlines-and-their-offsets) |
| `sketch.import_dxf` | `path` (.dxf), `unit` (of a drawing that names none: `mm` default, `cm`, `m`, `in`, `ft`), `at` (the sketch point the drawing's origin goes to, default [0, 0]), `layers` (only the entities on these layers; all when left out; a layer with nothing on it is refused) | as other edits, and `curves`, `points` (shared points made), `text_count`, `warnings`; undo step `Insert DXF into Sketch1`; see [DXF](#dxf-into-sketches) |
| `sketch.import_svg` | `path` (.svg), `scale`, `at`, `stroke_outline` (mitcad#473) | see [SVG](#svg-into-sketches) |
| `sketch.add_code` | `text` (the content), `at` (the lower left corner, default [0, 0]), `module` (mm, default 1), `angle`, `kind` (`qr`), `ecc` (`L`, `M` default, `Q`, `H`) (mitcad#473) | a text with `code` (see the sketch definition's `texts`), `texts` [its id]; undo step `Add QR Code to Sketch1`; a content no QR code holds (too long for the level) or a module of no size is refused |
| `sketch.edit_code` | `id` (`t5`), and any of `text`, `at`, `module`, `angle`, `ecc` | undo step `Edit QR Code in Sketch1`; refused as `sketch.add_code` |
| `sketch.clean_up_projections` | `merge` (default true: also lines on or overlapping a collinear one) | as other edits, and `cleaned` (`[{"curve", "kept", "how", "link"}]`; `how`: `same`, `on` or `joined`; `link`: the source the removed curve followed when the kept one does not) and `warnings` (what it removed, links lost, regions later features use that change their names); undo step `Clean Up Projections in Sketch1`; see [Clean Up Projections](#clean-up-projections) |
| `sketch.clean_up_stale_projections` | none | as other edits, and `stale` (`{"removed": [curves], "trimmed": [lines], "unlinked": [sources], "kept": [{"curve", "why"}], "preview": {"removed": [{"curve", "type", "geometry"}], "cut": [{"line", "start", "end"}]}}`; `why`: `region`, `user_curve`, `constrained` or `used`; `preview`: the removed curves as they were, geometry as the `sketch` query gives it, and the pieces trimmed off lines, from the old end to the new one, for a preview to draw) and `warnings` (the same in words, and regions later features use that change their names); undo step `Clean Up Stale Projections in Sketch1`; see [Clean Up Stale Projections](#clean-up-stale-projections) |
| `sketch.project_again` | `projection` (optional: its index in the sketch's `projections`, an entity of it such as `"c4"`, or its source's name; all the sketch's linked projections that do not follow when left out), `successor` (optional, mitcad#1784: for one whose source edge is gone, one of its `candidates`, the edge on its curve that took its place, which becomes its source; the projection with that candidate when `projection` is left out) | as other edits, and `again` (one per projection: `{"source", "carried": [{"from", "to"}], "kept": [{"entity", "held_by"}], "left": [constraints and dimensions]}`: the old entities and the new ones that took their place, the old ones kept as construction references with the constraints, dimensions, patterns, offsets, texts and curves that hold them, and the constraints and dimensions that stay on them) and `warnings` (what was kept and why, curves the same as another projection's, regions later features use that change their names); undo step `Project Again in Sketch1`; refused for a projection that follows its source and for one whose source is gone (one with `candidates` asks for a `successor`); see [Project Again](#project-again) (mitcad#1303) |
| `sketch.convert_projected` | `entities`: curves and points; `profiles` (optional, region keys of the sketch, mitcad#2051: the projected curves of their boundaries, and the face's edges that bound them projected first; see [The face's outline in a sketch on a face](#the-faces-outline-in-a-sketch-on-a-face)) | the projected ones become ordinary free sketch geometry, and a curve an offset made frees all of that offset's curves from its source (mitcad#1755); as other edits, and `converted` (the entities converted, an offset's curves too), `kept` (their points that stay projected), `offsets` (the offsets freed, when any; a note says `the offset is no longer linked to its source`) and `warnings`; undo step `Convert to Unlinked Sketch Geometry in Sketch1`; see [Convert to Unlinked Sketch Geometry](#convert-to-unlinked-sketch-geometry) |
| `sketch.explode_text` | `text` (`t5`: a text or a QR code) | the text becomes plain, unconstrained lines and splines (degree 2 or 3) where it is laid out, the pieces of each contour sharing their end points; later features' names of its pieces rewritten to them; result `made` (the new curves), `rewritten`, `warnings`; undo step `Explode Text in Sketch1`; see [Explode Text](commands-2.md#texts-in-a-sketchs-dxf-and-explode-text-mitcad2163) |

### Sketch commands > The face's outline in a sketch on a face

A sketch on a planar face of a body can start with the face's outline,
and a profile can be converted whole (mitcad#2051):

- `sketch.convert_projected` with `profiles` converts the projected
  curves on the boundaries (outer and inner loops) of those regions, with
  their projected points, as `entities` of those curves would; with
  `entities` too, the union. A face edge that bounds such a region (a
  face-bounded region of a sketch without the outline, `face_bounded` in
  `profiles`) is projected first, linked, and converted in the same step.
  One undo step `Convert to Unlinked Sketch Geometry in Sketch2`, the result as
  with `entities`. Refused for a key the sketch has no region for and for
  a region bounded only by ordinary sketch geometry.

### Sketch commands > Sketches on cylindrical and conical faces

`plane` in `sketch.create` (and `sketch.redefine_plane`) takes
`{"face": "F2:side(c1)", "body": "F2.b0", "developed": {"angle": 0.5}}`
(`body` optional, `angle` radians, default 0) for a cylindrical or conical
face of the bodies before the sketch:

- The `sketch` query has `surface` (null on a plane): `kind`
  (`cylinder`, `cone`), `axis` (`origin`, `direction`: a cylinder's at
  the sketch's y = 0 and along its y axis, a cone's at its apex where its
  radius grows), `radius` (a cone's at the sketch's origin), `half_angle`
  and `apex` (a cone), `internal` (the material outside: a bore's wall)
  and `frame`, the *carrier plane*: the sketch's frame (the query's
  `frame` too) is a plane parallel to the axis through the sketch's
  origin, the face's outward normal its normal; a sketch point is wrapped
  from it onto the face as Emboss wraps a sketch (the `emboss` section).
  The `profiles` query's regions and the sketch's own geometry are in
  these flat coordinates.

#### Import and export > .f3d import with the timeline > From the dump IR

| IR `objectType` | MitCad | Fields |
|---|---|---|
| `FilletFeature` | `fillet` | each `edgeSets[]` item a set: `ConstantRadiusFilletEdgeSet` → `constant` (`radius`), `ChordLengthFilletEdgeSet` → `chord_length`, `VariableRadiusFilletEdgeSet` → `variable` (`startRadius`, `endRadius`; `midRadii` with `midPositions` → `mid`), an asymmetric set (`offsetOne`, `offsetTwo`, `isFlipped`) → `asymmetric` (`distance1`, `distance2`, `flip`; `offsetOne` on the face on the left of the file edge's direction, the other face with `isFlipped` (mitcad#3922), the other way round a guess the history may pick); `continuity` Curvature (or legacy `isG2`) → `curvature` with `tangencyWeight` → `tangency_weight`, except on an asymmetric set, which the file rounds with the conic whatever its flag says (that reading only after the conic ones, as a guess, mitcad#3922); `isTangentChain` → `tangent_chain`; `isRollingBallCorner` → `rolling_ball_corners`; entities that are faces → `faces`, a feature → its faces. a variable set takes `"law": "natural"` and, as one edge without a tangent chain, the `start_vertex` at the file edge's start point (mitcad#3687); a set with mid radii is matched within the plain tolerance. G2 and asymmetric sets and setback corners follow MitCad's own conventions, so they are matched against the history within 0.5 %; what the kernel cannot build falls back |
| `ChamferFeature` | `chamfer` | `EqualDistanceChamferEdgeSet` → `equal_distance`; `TwoDistancesChamferEdgeSet` → `two_distances` with `reference_face` = the face left of each edge (sets split by face), `isFlipped` → `flip`; `DistanceAndAngleChamferEdgeSet` → `distance_angle` with `reference_face` = the face right of the edge, `isFlipped` → `flip`; `cornerType` `ChamferCornerType`, `MiterCornerType`, `BlendCornerType` → `corner` `chamfer`, `miter`, `blend` (miter and blend matched within 0.5 %) |
| `ShellFeature` | `shell` | `inputEntities` faces → `faces`, a body → none; `insideThickness`, `outsideThickness`, `isTangentChain`, `shellType` RoundedOffset → `rounded` |
| `DraftFeature` | `draft` | `inputFaces` → `faces` (one feature per body), `plane` (a planar face or a plane) → `plane`, `draftDefinition.angle` → `angle`, `isTangentChain` → `tangent_chain`; `flip` for a face (the `.f3d` file pulls out of the material) or `_ipt_flip` (the `.ipt` decoder's, from the pull direction it read, mitcad#2789), the other way a guess after it; a second angle and a parting-line draft about one face as guesses; a zero angle, several neutral faces or parting faces → fallback (mitcad#1363) |
| `OffsetFacesFeature` (Press Pull) | `offset_face` | `faces` (one feature per body), `distance` |
| `DeleteFaceFeature` | `delete_face` | `deletedFaces` by their names (one feature per body); the faces are found among the replay's by a point on them |
| `ReplaceFaceFeature` | `replace_face` | `targetFaces`: a construction plane → `plane`, one face → `face` (a planar face of a body the replay lacks → a fixed plane), all faces of one body or a body → `body`. Dumps do not record the faces replaced (`sourceFaces` or `inputFaces` are read when a dump has them): the history gives them, the faces of the body the next state changed whose points it no longer has on its faces; listed in full with `tangent_chain` false. Matched against the history within 0.5 %; without a history, or with a target the replay lacks (a curved face of a surface body), fallback |
| `SplitBodyFeature` | `split_body` | `splitBodies` → `bodies`, `splittingTool` → plane / face / body / sketch (a plane the file no longer has comes with the geometry it kept), further tools of the file's selection (`splittingTools`) → `more_tools`, `isSplittingToolExtended` → `extend`; IR body names after the step name the pieces |
| `RemoveFeature` | `remove_body` | `itemToRemove` (a body) → `bodies`; the body leaves the history's states from the replay's on |
| `SplitFaceFeature` | | not translated (fallback) |
| `CombineFeature` | `combine` | `targetBody` → `target`, `toolBodies` → `tools`, `operation` (Join/Cut/IntersectFeatureOperation), `isKeepToolBodies` → `keep_tools` (tools consumed: the history's copies of them are left out from the combine's state on, mitcad#96); `isNewComponent`: the combine goes into the component the import puts the item in |
| `MirrorFeature` | `mirror` | `patternEntityType` + `inputEntities` → `objects` (Faces → faces of one body, Features, Bodies; not Occurrences), `mirrorPlane` (origin `XY`/`XZ`/`YZ` → origin plane; other construction planes → a fixed plane from `geometry`; face fingerprint → face), `isCombine` → `combine` (the stream decoder's, then the other way as a guess; not given: separate copies, then joined), `patternComputeOption` → `compute` |
| `RectangularPatternFeature` | `rectangular_pattern` | `directionOne/TwoEntity` → axes (origin X/Y/Z, edge, fixed from `directionOne/Two` when the entity is null or a sketch line), `quantityOne/Two`, `distanceOne/Two`, `isSymmetricInDirectionOne/Two`, `patternDistanceType` (Extent/Spacing), `patternComputeOption`, `suppressedElementsIds` → `suppressed_elements` matched by `outputs.patternElements[].transform`; without directions (the oldest item version, mitcad#74) the history checks guesses: direction one along an origin axis, two across it at 90°, 60° or 120°, both symmetric or not (`core/import/docs/f3d-history.md`). For this and the circular and path patterns, tapped holes among the features come with their threads, then (inferred) without them: a pattern whose copies the file keeps as plain bores (mitcad#733) |
| `CircularPatternFeature` | `circular_pattern` | `axis` (a sketch circle or arc: the axis through its centre, the line the stream decoder's `_f3d_axis` gives where the sketch faces the other way; an axis entity not found: that line), `quantity`, `totalAngle` → `angle`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds` |
| `PathPatternFeature` | `path_pattern` | `inputEntities` → `objects`, `path` (one sketch curve → `{"sketch", "curve"}`, lines and arcs of one sketch → `{"sketch", "curves"}`; edges are not translated), `quantity`, `distance`, `patternDistanceType`, `startPoint` → `start`, `isFlipDirection` → `flip`, `isOrientationAlongPath` → `along_path`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds` (mitcad#468). The stream decoder gives the flip, orientation and symmetry, and instead of `startPoint` the patterned objects' centre → `start_point`; a pattern of features that made no body → `combine` (mitcad#673). Where a flag is not given: the default, then the other way as a guess the history checks ([core/import/docs/f3d-history.md](../../import/docs/f3d-history.md#path-patterns-mitcad468)) |
| `MoveFeature` | `move` | bodies of `inputEntities`; `transform` (rigid, cm) → `free` matrix, or `moveFeatureDefinition` (`TranslateXYZ`, `TranslateAlongEntity`, `Rotate`, `PointToPoint`, `PointToPosition`) to keep it editable; moves of faces are unsupported |
| `CopyPasteBody` | `move` with `copy: true` | `sourceBody` (decoded from the file's item inputs), an identity `free` move; a cut and paste into another component is not translated, and one whose body the file lost keeps the cached result |
| Align (not in the API) | `move` (`free`) or `align` | |
| `ScaleFeature` | `scale` | `inputEntities` (bodies), `point` (origin point → origin, vertex, else fixed), `isUniform`, `scaleFactor`, `xScale`, `yScale`, `zScale` |
| `Box/Cylinder/Sphere/TorusFeature` | `box`, `cylinder`, `sphere`, `torus` | sizes from `parameters.model` by `createdBy` (`DistanceX` the width and `DistanceY` the length of a box); the placement (not in the API) from the stream decoder: `plane` (the plane or face), `frame` and `placement` (4x4 matrices in cm: the point `p` of the primitive's own frame is at `frame * placement * p`; the box's width along its x, its length along y, its height along z; the cylinder's, sphere's and torus' base or centre at the origin, the axis z), `operation`, `participantBodies`, a torus' `torusPosition`; the matrices are expressed in the frame MitCad gives the plane (a box whose edges run along it and whose base lies in it, an axis along its normal), a face the replay has not (the history state lacks it) by the replay's planar face in the same plane |
| `SweepFeature` | `sweep` | `profile` → `profiles` (as for extrude), `path` → `path`, `guideRail` → `guide_rail` with `rail_point` `plane` (mitcad#469), `orientation` (Perpendicular/ParallelOrientationType), `twistAngle` → `twist_angle`, `taperAngle` → `taper_angle`, `profileScaling` (SweepProfileScale/Stretch/NoScalingOption) → `profile_scaling`, `distanceOne`/`distanceTwo` → `extent` `partial` unless both 1, `isDirectionFlipped` → `flip` (with a guide rail the other way first; then the other direction where a partial extent or a rail makes it differ), `operation`, `participantBodies`; `guideSurfaces` → `guide_surfaces` (mitcad#157: each face found by its fingerprint, as other face inputs, with every piece of it the replay splits; a `guideRail` given with them is not used; perpendicular only; faces without geometry → fallback); a path or guide surface on another component's body → `body_links` (mitcad#161), the sweep in its profile's component; a path edge the replay splits → its pieces in order; `extent` FullExtents and `isSolid` false → fallback. From the stream decoder, which gives a profile's sketch only and neither `orientation`, `profileScaling` nor `isDirectionFlipped`, the history picks among the sketch's regions, `distanceTwo` 0 as none or as given, both directions, perpendicular then parallel (scale, then stretch and none with a rail) |
| `LoftFeature` | `loft` | `loftSections[]` by `index`: `entity` a profile → `profile`, a face → `face`, a path of a body's edges (`PathEntity` items of `BRepEdge`s, or one edge; the section of tangent and smooth conditions) → `face`, the face of that body the edges go round (each of them borders it and it has no others), a sketch point, a construction point or a vertex → `point`; first and last `endCondition`: `LoftFreeEndCondition` → none, `LoftPointSharpEndCondition` → `point_sharp`, `LoftDirectionEndCondition` → `direction` (`angle`, `weight`, `"fit": "quarters"`, mitcad#2794), `LoftTangentEndCondition` → `tangent`, `LoftSmoothEndCondition` → `smooth`, `LoftPointTangentEndCondition` → `point_tangent` (`weight`); `centerLineOrRails` with `isCenterLine` → `centerline`, else `rails`; `isClosed` → `closed`, `isSolid` false → `surface`; `operation`, `participantBodies` (the IR has no ruled loft). A loft with end conditions or rails is kept when it matches the history within 0.5 % (see [loft](#loft)). A profile without its area (the stream decoder gives its sketch only) is each of the sketch's regions in turn, the history picking, at most twelve choices of all sections |
| `PipeFeature` | `pipe` | `path`, `sectionType` (Circular/Square/TriangularPipeSectionType) → `section`, `sectionSize` → `size`, `isHollow` with `sectionThickness` → `thickness`, `distanceOne`/`distanceTwo` → `extent`, `operation`, `participantBodies`. Without `sectionType` and `isHollow` (the stream decoder): a solid circle first, then hollow with `sectionThickness`, square and triangular, the history picking |
| `CoilFeature` | `coil` | the sizes (`parameters.model` by `role`), `coilType` (`PitchAndRevolution`, `RevolutionAndHeight`, `PitchAndHeight`, `SpiralCoilType`) → `helix`, `sectionType` → `section`, `sectionPosition` → `section_position`, `isClockwise` (the default is true: a right-handed helix) → `clockwise` (inverted), `angle` → `angle`, `plane`, `frame` and `placement` as for the primitives (the coil must rise along the plane's normal and start on its x axis), `operation`, `participantBodies` |
| `RibFeature`, `WebFeature` | | not translated (fallback): no inputs are recorded besides thickness and depth |
| `RibFeature` of the `.ipt` decoder | `rib` | (mitcad#2790) `ribCurves` (`PathEntity` items of sketch curves in order along the chain) → `curves`, `thickness`, `thicknessLocation` → `thickness_location`, `extent` (`to_next` or `depth`), `_ipt_flip` (the decoder's flip that grows the rib to the side the file's does) → `flip`, the other side as a guess after it, `participantBodies` → `participants`; `_ipt_rib_error` (what the decoder could not settle) → fallback |
| `BoundaryPatchFeature` of the `.ipt` decoder | `patch` | (mitcad#2790) `profile` (profile references measured by area and centroid, as an extrusion's) → `profiles`, the sketch's regions picked as an extrusion's are; regions alike as guesses |
| `ThreadFeature` | `thread` | `inputCylindricalFaces` (resolved through `point_on_face`) → `faces`; `threadInfo`: `threadType` ISO Metric profile and other metric `M` sizes → `iso_metric`, ANSI Unified → `unified`, BSP Pipe Threads → `whitworth` with `G <size>-<tpi>` → `G <size>`, NPT and ANSI Taper Pipe Threads → `npt`, ISO Taper → `iso_taper` (mitcad#733), others fallback; `threadDesignation` → `designation`, `threadClass` → `class` when MitCad lists it for the face's side (else left out), `isRightHanded` → `right_handed`; `isModeled` true → `modeled` with `diameters` from `majorDiameter`, `minorDiameter` and `pitchDiameter` and the `angle` the next history state shows on each face (one `thread` per face; Whitworth and ISO 7-1 fall back); a taper pipe thread (`isTapered`, the stream decoder's `_f3d_taper`) takes `diameters` where it starts: the pitch diameter at its small end grown by the taper over its length, the height above and below it, tried first without sizing the faces; `isFullLength` false → `length` (`threadLength`), `offset` (`threadOffset`) and `location` (`threadLocation`, swapped where MitCad's cylinder axis runs against the face's `geometry.axis`). First with an `offset_face` of each face to the thread's major (external) or minor (internal) diameter, as the file sizes threaded faces, and one of each chamfer at the face's ends (a cone about its axis from an end circle, narrowing away from a shaft, widening away from a bore) by the radial step times the cosine of its angle to the axis, so that it moves along the radius with the face as in the file (mitcad#335); a rounding at the face's ends (a torus about its axis centred in an end's plane, its tube meeting the face along the end circle, with one other neighbour) keeps its radius and moves with the face, as the file moves the fillet under a screw's head: a `delete_face` of it before the offset and a `fillet` of the edge between the face and that neighbour with its radius after (mitcad#3924); then with a tube between the two radii (`cylinder`s and `combine`s) cut from or joined to the body, then without |
| `HoleFeature` tapped (`holeTapType` Tapped) | `hole` + `thread` | the hole with its diameter (then `tappedHoleInfo.minorDiameter`), and a `thread` on `hole<i>.wall` with the size of `tappedHoleInfo` (as for `ThreadFeature`; for `thread.isModeled` modelled with its diameters and the angle the thread's state shows on each wall, measured on the hole made alone first, one `thread` per angle, mitcad#733), and for `thread.isFullLength` false `length` and `offset` from the hole's start (`low_end`); a taper pipe thread (cosmetic too) with its `diameters` at the start and `low_end` (the hole's start, mitcad#733); then the hole without the thread. The stream decoder takes a hole's thread from its sub-items, else the thread that names the hole; a modelled or taper pipe thread's operations end the hole's state |
| `HoleFeature` | `hole` | `position` (the stream decoder: every point of `_f3d_positions`) on the planar face named by `holePositionDefinition` or through the point, `holeType` Simple/Counterbore/Countersink with `counterboreDiameter`/`Depth` or `countersinkDiameter`/`Angle`, `holeDiameter`, `tipAngle` (180° → `flat`), `extentDefinition` `DistanceExtentDefinition` → `distance`, `ThroughAllExtentDefinition` or `AllExtentDefinition` → `through_all` (others fall back; with the stream decoder's `_f3d_through_all` through all first, checked by the history), `isDefaultDirection` false → `flip`; one hole whose `holePositionDefinition` (`PlaneAndOffsetsHolePositionDefinition`) gives two edges and their distances → `face_offsets` first, on a cylindrical face one face and a distance from it → `cylinder_offset` first (mitcad#719), unless the hole they give does not lie where the item's state has its hole (points round the inside of its wall in the state's material) while the point's does: then after the point (mitcad#733); a tapped hole's modelled thread is checked against the thread's own state (the hole's last); without a position, the holes the history shows (tried after the decoded definitions) |
| `Joint` | `joint` | in the component its occurrence paths start in (`_f3d.context_component`); `occurrenceOne` → `a`, `occurrenceTwo` → `b` (`_f3d.path` of occurrence objects → occurrence uids, occurrences of components of other documents included: they are occurrences of empty components; a level inside one leaves the joint out); each side's stored frame (`_f3d.frames`, else `geometryOrOrigin*`) on geometry of the side's component that gives it (a joint origin, construction geometry, a circular edge, a planar face or a face of revolution, with a `frame_override` for the rest; on a component of another document its `"origin"`), else a fixed plane; `jointMotion` → `kind` (`slide_axis` by the motion's slot), the values the motions have where the file places the occurrences (from the frames, mitcad#87: a joint that cannot hold there is not added), `rotationLimits` → `rz`'s and `slideLimits` → the slide's `limits` where they hold those values (else left out), the values → `position` where the rest value is another; `_f3d.opposed` → `flip`, `angle` → `angle`, `offset` → `offset` (an offset the file stores rounded takes the placements' value, mitcad#81), `offsetX`/`offsetY` move `b`'s origin. Kept only where every occurrence stays where it was or goes where the file places it after the item or at the end of its timeline (the occurrences' `_f3d.placements`, else its last captured position, else its stored transform); else an `as_built_joint` of the placements with a warning ([core/import/docs/f3d-components.md](../../import/docs/f3d-components.md#joints)) |
| `AsBuiltJoint` | `as_built_joint` | `occurrenceOne`/`Two` → `a`/`b`, `relative` from the placements at its point of the timeline (`_f3d.placements` checked against them, a warning where they differ), `jointMotion` → `kind`, its motion frame `origin` the recorded frame (on geometry of `b`'s component, else of `a`'s, else fixed on `b`), its limits where the recorded placement is the file's and they hold 0 (a rest value other than 0 → `position` 0) |
| `RigidGroup` (an as-built joint of motion type 11) | `rigid_group` | `occurrences` → the occurrences of its component they are or are in (members below the top level and inside components of other documents move with them); with the component's own geometry among them, rigid `as_built_joint`s of each to it |
| `JointOrigin` | `joint_origin` | in the owning component: `geometry` → geometry that gives the frame before `angle` and `offsetZ` (`"origin"` for the component's origin point, a face or edge, else a fixed plane), `angle` → `angle`, `offsetZ` → `offset`; checked against the file's frame, else that frame fixed |
| `GroundOccurrence` | | `occurrence` → the occurrence is grounded; with `isGrounded` false (an unground item, mitcad#2706) it is freed again: an occurrence ends grounded where its last ground item grounds it |
| `Snapshot` (captured position) | `capture_position` | one per component whose occurrences it places: `positions[]` (`occurrence` paths from the item's component, `transform` there; for a captured position of joints' values, the occurrences whose `_f3d.placements` name it) → each occurrence at its placement in its parent; positions inside components of other documents and of grounded occurrences are left out (`partial`) |
| `GeometricRelationship` | `constraint_set` | in the component its rows' paths start in, a row per decoded constraint (`rows[]`): side two → `a`, side one → `b` (a point or an axis on a plane: it → `a`, the plane → `b`); each frame (`_f3d.frames`) on geometry of the component the path ends in that gives its plane, axis, circle or point (nearest the picked point first), else fixed geometry with the frame; on a component of another document fixed geometry there; two planes, a plane and a circle, a point or an axis on a plane, two axes → `align`, two circles → `insert`, a centring → `center` (`a`, `a2`, `b`, `b2`), an angle → `angle`; `flip` and the sign of `offset` (the parameter, negated where MitCad's normal is the other way) from the references where the file places the occurrences; a side inside a component of another document whose document is not linked goes on that component's occurrence in this design, its frame moved by where the file places the side's own occurrence inside it (the placement kept with its faces and edges, `_f3d.context`); rows that do not hold there, sides inside components of other documents without that placement and circles on components of other documents are left out with the reason ([core/import/docs/f3d-components.md](../../import/docs/f3d-components.md#assembly-relationships)) |
| `TangentRelationship` | `constraint_set` | one `tangent` row between the planar, cylindrical or spherical faces the file's points lie on (`flip` where they touch inside); else left out with the reason |
| Items the stream decoder names by their class only (`ComponentInsert`, `Group`, `FlangeFeature`, ...) | | those without geometry are skipped with what they are, the others are not translated (fallback) with the reason ([core/import/docs/f3d-components.md](../../import/docs/f3d-components.md#items-without-a-translation)) |

## The outline set

- Regions bounded in part by the supporting face's edges (the face's
  leftover region around the drawn shapes, mitcad#1226) are not part of
  it, and their holes do not count in the depth: a circle drawn on a face
  is in the set. Where the automatic outline lies on the face's edge, the
  leftover region is bounded by that outline, which is the same leftover
  (mitcad#2903, GitHub mitcad/Mitcad#908): while the sketch's own curves
  bound an area, a region bounded in part by the face's edges or by that
  outline is not part of the set and its holes do not count, so a circle
  drawn inside the face is the set, not a hole of the face less the disc
  (before, Extrude started with the face less the disc there, and Cut
  through the body left a plug, Intersect a hole). When the own curves
  bound no area (the outline alone, lines drawn from edge to edge), the
  regions that outline bounds are the set, as any closed curve's. Such a
  leftover row of the `profiles` query has no `outline`, as a
  face-bounded one.

The `sketch` query gives `outline_set` (region keys) and `curves_cross`;
each row of the `profiles` query gives `outline` (true or false) for a
region the sketch's own curves bound in a sketch without crossing curves,
and `curves_cross: true` for every region of a sketch with them. A row
with `"outline": false` is what Show profiles draws without fill.

## Cell Grid

- **The field**: `profiles`, regions of one sketch (a planar one: a sketch
  on a curved face is refused as in Revolve). Their distinct loops nest: a
  point is in the field when an odd number of them encloses it, so an
  outer loop is a field, a loop inside it a keep-out (a region's hole, a
  boss, a screw hole, a label) and a loop inside that a field again. A
  region and the region filling its hole picked together are the same
  field as the first alone (the hole's loop and the filling region's
  outline are one loop). Lines are exact; arcs, circles, ellipses and
  splines are followed within 0.0001 mm, every clearance measured with
  the curve's bulge past its chord, so that a cell never comes closer
  than asked.

## Tutorial pages read the design

A tutorial's page reads the design of its window through the bridge's
`query` ([docs/tutorials.md](../../../docs/tutorials.md#reading-the-design)),
so that a lesson can check the learner's geometry. It is no model query
of its own: `tutorial_query(document, request, open_sketch, design)`
(`tutorial_bridge.rs`) answers an allow-list of the read-only queries
above (`TUTORIAL_QUERIES`), each answer cut to what a lesson checks:

| `query` | Fields | Answer |
|---|---|---|
| `sketch` | `name` (optional: a sketch's name or uid; the open sketch when left out) | `uid`, `name`, `open`, `plane` (as the sketch's definition has it), `origin` and `normal` (its frame in the design, null when it did not evaluate), `solved`, `error`, `dof`, `fully_constrained` (true when it solved with no degree of freedom left), `dimensions` (`id`, `type`, `value` in mm or radians, `driven`, `parameter`, `active` false for an inactive one), `curves` (the curves that make profiles, counted by type), `construction_curves`, `profiles` (each region's `area`, `centroid`, `perimeter`) |
| `feature` | `name` (optional: a name or uid), `type` (optional) | `name` given: that feature (of `type` when given); else the last feature before the timeline marker (of `type`): `uid`, `name`, `type`, `suppressed`, `status`, `error`, `rolled_back`, `operation` and `extent` where its definition has them, `def` (its definition with the parameters' values, mm and radians, in place of their names, cut to what a lesson checks, mitcad#2615: numbers, booleans, words of at most 64 characters without spaces or path separators, and the objects and lists of at most 64 of them, four levels deep; no field whose name has the word name, path, file, url, source, link or text) |
| `bodies` | | `count`, `solids` (how many are solids), `bodies`: `uid`, `name`, `kind` (`solid`, `sheet`, `mesh`, `empty`), `solid`, `volume` (mm³), `visible`, `component` (a component's body) |

## Lofted Flange

- `profiles`: two, each a sketch's `region` (its outer boundary) or
  `curves` of one sketch joined end to end; both closed or both open, on
  sketch planes (parallel or not). They lie on the sheet's front; the
  rules' thickness lies behind it, outwards of a closed transition, along
  the surface's normals for an open one; `flip` puts it on the other side.

## Sheet Cut to a plane

`sheet_cut` mode `plane` trims the free ends of flat faces (panels) of a
sheet to a plane: `plane` is an origin or construction plane or a planar
face, `panels` the faces to trim (at least one, each once), and the
material on the side the plane's normal points to is taken away (`"flip":
true`: the other side). It takes no `profiles`, `stationary`,
`open_bends` or `extent`, and the other modes take no `plane` or `panels`.

## CAM: Points profiles deleted

A lathe setup's points profile
([Points profiles edited, copied and shown](#cam-points-profiles-edited-copied-and-shown-mitcad2767))
is deleted by a `cam_setup_edit` whose `lathe` leaves it out of
`profiles` (GitHub mitcad/Mitcad#850). The application's Browser writes
that edit for its Delete (`app/COMMANDS.md`).

## Portions of sketch curves and profiles assembled across sketches

**Profiles of curves.** `extrude`, `revolve` and `sweep` take
`profile_curves` instead of `profiles`: entries of sketch curves, one
per sketch, of planar sketches or 3D sketches (their curves in the
sketch plane), each with `chain` and `portions` as above:

```json
{"type": "extrude", "profile_curves": [
   {"sketch": "F2", "curves": ["c4", "c5"]},
   {"sketch": "F3", "curves": ["c4", "c5"]}],
 "extent": {"type": "distance", "distance": 5}, "operation": "new_body"}
```

The curves are cut at their joins and joined end to end. A solid
feature takes the areas their closed loops bound in the plane of the
first entry's sketch, as that sketch's profile regions: each loop inside
an even number of others bounds a region, the loops directly inside it
its holes; every option of a profile (extents, tapers, thin walls along
the profile, operations, patterns) is as for regions. Refused at
evaluation in words: `the profile's curves do not close: a curve ends
with no curve going on`, `the profile's curves do not lie in one plane`,
`the profile's curves do not make loops: more than two of them meet at
one point` (agents read the sketch, the curve and the point). The side
faces are named by their segments as a sketch's are, the first entry's
curves `c<n>`, another sketch's `s<sketch>.c<n>` (`F6:side(s3.c4[c5,s3.c5])`,
`CurveId::SketchCurve` in `core/model-base/src/topo.rs`; a copied
feature's names follow the copied sketch). A surface feature (`"surface":
true`, a new body or component) sweeps the loops and open chains, as its
`curves`, its faces `side(<curve>)` named so. `profile_curves` go alone:
no `profiles`, `curves`, `profile_face`, `wrap` or thin walls along
curves (`a profile of curves goes alone: …`); a surface sweep of them
takes no twist, taper, guide rail, guide surfaces or frame, as one of
`curves`.

## Sketch profiles of another component

- Where: `profiles` of Extrude, Revolve, Sweep, Patch, Emboss, Helix, Cell
  Grid, Sheet Face, Sheet Cut and Perforate's `outline`, a Flex item's
  `profile`, and a Loft's `profile` section (`{"type": "profile",
  "sketch": …, "region": …, "link": {…}}`).

## A query's answer from mitcad-cli run

Code: `tools/cli/main.cpp` (`info_or_run`). Test:
`cli.sketch_text_overlap_reported`
(`tools/cli/sketch-text-overlap-reported-test.py`, skipped without the
font file): the case of GitHub mitcad/Mitcad#1175 (mitcad#3465) rebuilt
with the real fonts. One sketch with "Test" and "Roboto Black" in Roboto
Black (the openly licensed font file in the private test files'
`sketch-text-overlap/` under `MITCAD_MITCAD_REPORTED`, found by its
content id) and "Arial Black" in Arial Black where it is installed
(`MITCAD_ARIAL_BLACK`, else the usual Linux path; its text is left out
without it), 10 mm high. Every letter is one region in the sketch's
outline set (an i two: its dot apart) with its counters as regions
outside it (T, t, s none; e, R, A one; B two), no closed curves cross,
and one Extrude of every letter's regions, 5 mm, builds, also after a
Recompute All. Each letter extruded by itself has its regions' area
times 5 mm within 0.1 %: the `profiles` query measures `area` on the
loops' curves (exact since mitcad#3714, see
[Exact profile measures](#exact-profile-measures-mitcad3714); before, on
sampled points, up to about 1.7 % off on these curved letters), while a
filled counter or a missing piece changes it by that whole area. The one
Extrude's volume is the letters' sum and an i's two pieces add up to it,
both to a part in a million, and the saved design opened again (its
texts laid out from their stored outlines) has the same volume.

## The sketch's component in the profiles query

Each row of the `profiles` query names its sketch's `component` (`C0`
for the root's), also when the query asks for one sketch's rows. The
application's profile commands take a region by themselves only of the
active component's sketches (GitHub mitcad/Mitcad#1234: Extrude started
without a selection took the newest sketch of the whole design, in
another component, and the model refused it), and Extrude's Sketch row
shows and replaces the sketch of its profiles
([app/COMMANDS.md](../../../app/COMMANDS.md), "Extrude's Sketch and
Manual Profile Selection"). Profile references and their links are
unchanged.

Code: `model-api/src/lib.rs` (the `profiles` query). Test:
`core/model-tests/api/src/profiles_component_3642_tests.rs`.

## Exact profile measures

The `profiles` query's `area` and `center` (with `"measures": true`) are
measured on the region's curves (GitHub mitcad/Mitcad#1288): by Green's
theorem along each segment of each loop, lines in closed form, arcs,
circles, ellipses, elliptical arcs and splines (rational and periodic
ones too) by five-point Gauss quadrature on pieces of at most π/16 of a
conic and an eighth of a spline's knot span, the holes subtracted: to
rounding, not a polygon's. A Ø5 circle reads 19.634954 (π·2.5²; before,
a 16-gon's 19.134172, 2.5 % short), a slot 4.2857 wide with centres
190.001 apart 828.712870. They agree with the sketch arrangement's own
measure of each region (`Region::area`, `centroid`).

## Extrude's Taper Edges

GitHub mitcad/Mitcad#1349. An `extrude` may lean only the walls of picked
profile edges, each set of them by the side's `taper` or by an angle of
its own, every other wall straight:

- Refused by the check: an extrusion that is a surface, a wrap, a profile
  of `curves` or `profile_curves`; `curves` with a `profile_face` or
  `edges` with sketch `profiles`; a side whose sets hold no edge; a curve
  in two sets; `side2` without `two_sides`. Its angle in Where Used is
  "edge taper" ("edge taper of side 2"). Thin walls of a face, along body
  edges or sketch curves, and a `profile_offset` take Taper Edges since
  mitcad#4001 (its own section below).

## The `.sc` import's offset outlines

Code: `core/import-solidcraft/src/sketch_offsets.rs`, `sketch.rs`
(`profiles`, the retry in `sketch`). Tests: `sketch_offsets_tests`
(`core/import-solidcraft/src/`), the design
`core/solidcraft/tests/designs/sketch-offset-band.solidcraft.json` (ctest
`solidcraft.designs`).

## Autoselect profile groups

This query neither changes selection nor creates features. The
application toggles each candidate against the actual current selection,
preserving unrelated items; hover only previews. Query again after edits,
undo/redo and timeline changes. Keys are current exact identities, not
cached or best-matched references; `profiles` lists the current identities
of all evaluated sketches when pruning stale application selection.

### Sheet Unfold, Refold and Flat Pattern > Cut across bends

`sheet_cut` removes material through the thickness inside closed regions
(mitcad#208, production form mitcad#209). `profiles` may come from several
sketches; each sketch must lie on the front or back surface of the developed
`stationary` panel, and a region whose key no longer exists after a sketch edit
resolves as for extrusions, all pieces of a region the edit split, with a
warning ([Profile references after a sketch change](commands.md#profile-references-after-a-sketch-change)).
Regions may have holes, and several contours may overlap. The listed
`open_bends` are developed while `stationary` stays fixed (bends already open
stay open). Every chart developed into that plane is trimmed in one operation
whose seams are the registered ports, so a contour crossing a tangent line
splits both sides of the seam at the same axial position, and a strip can keep
several material pieces under one bend identity. A contour ending exactly on a
tangent line removes material on one side only: that interval stops being a
seam and becomes a free edge of the other side, also at the seam of a bend
that is not developed, when the panel's boundary keeps one stretch of it
(mitcad#280). The input configuration is
then restored: charts keep their coordinates, so the cut is folded with the
material and survives a later Unfold/Refold, rule edits and sketch edits that
change which seams it crosses. Fragments of one boundary curve get distinct
`piece` numbers ordered by their midpoints.

### Patch, Stitch and Thicken > patch

- `profiles`: regions of one sketch, as an extrusion's (a set); each is a
  new surface body of one planar face `<feature>:patch(<region>)`, its
  normal the sketch's.

### Surface modelling > Surface extrude, revolve, sweep and loft

- `profiles`: the walls the regions' boundaries sweep: the solid
  feature's faces without its caps (`Kernel::open_faces` drops the faces
  `<feature>:start`, `end` and `mid`), so every option of the solid
  feature applies (two sides, tapers, up to an object, partial paths,
  guide rails and surfaces) and the walls keep its names,
  `<feature>:side(<segment>)`. A full revolution is a closed surface
  without caps.

## Auto Fix

A feature whose stored reference is no longer found exactly is computed
with what the model found instead and keeps a warning naming both: a
region `found as` another region or the sum of several ([Profile
references after a sketch change](commands.md#profile-references-after-a-sketch-change)),
a face, edge or vertex a sketch change renamed ([Faces, edges and
vertices a sketch change renamed](commands.md#faces-edges-and-vertices-a-sketch-change-renamed)).
The definition keeps the old reference, so the warning stays. Auto Fix
(mitcad#1223; `core/model/src/document/auto_fix.rs`, `api/auto_fix.rs`)
writes into the definitions what the model found and used, so that the
bodies stay as they are and the warnings go:

- **What it writes** is read from the warnings themselves, which name the
  stored reference and exactly what the computation used: `face F2:side(c1[c4,c2])
  found as F2:side(c1[c4,c9]) after a change in Sketch1` replaces the name
  wherever the definition holds it (a face, the faces of an edge or a
  vertex, a plane or a sketch on the face, a projection). `region r{…}
  found as r{…} + r{…} after a change in Sketch1` gives a reference in a
  list of `profiles` every region it was found as, at its place and in
  that order, each once (a region the list has later moves up); a region
  reference elsewhere (a loft section, a sheet's panel slot) takes the
  main region, the first one named, which is the one the computation used
  there. Only references of the sketch the warning names are changed.

### 3D sketches: `spatial_sketch` and `sketch3d` > Profile regions of 3D sketches

A solved 3D sketch's closed loops in its sketch plane (`|z|` at most 1e-6
mm: its On Sketch Plane geometry and any loop drawn there) bound profile
regions as a planar sketch's curves do, with the supporting face's edges,
its texts and derived offsets, and under the keys a planar sketch's same
curves have (`r{c1[c4,c2],...}`). Loops out of the plane bound none. Extrude,
Revolve, Sweep and Loft profiles and every other profile user take them as
`{"sketch": "F3", "region": "r{...}"}`; the `profiles` query lists them, and
the `sketch3d` query's `regions` names them.
