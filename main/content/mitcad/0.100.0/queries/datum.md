{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "datum",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/datum.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/datum.json)

Datum queries: datums and datum

## Upstream example (not replay-verified)

```json
{
  "query": "datum",
  "uid": "F3"
}
```

## Native reference text

Datum queries: datums and datum

| Query | Fields | Result |
|---|---|---|
| `datum` | `uid` (`F3`, or an origin datum by id or name in any case: `"xy"`, `"XY"`, `"xz"`, `"yz"`, `"x"`, `"y"`, `"z"`, `"origin"`) | `type` `plane`: `origin`, `normal`, `x_axis`, `y_axis`; `axis`: `origin`, `direction`; `point`: `point`; `display_size`, `display_offset`, `screen_size` and `drawn` as `datums` gives them |

## Preview

`preview` takes an `add_feature` or `edit_feature` command and evaluates
it on a copy of the document without committing it. An `add_feature`'s
`component` evaluates it in that component, as
`add_feature` would add it there; the active one when left out. The
result:

- A pattern adds `elements`: every element's transform as 3 rows of 4 by
  element number, suppressed ones too, and `element_points`: where each
  element is, by the same numbers ([Where a pattern's elements
  are](solid-features.md#where-a-patterns-elements-are)). A construction feature adds its
  `datum`. A sweep adds `sweep_path`, where its profile lies on its path
  ([sweep](sweeps-surfaces.md#sweep)); a pipe too, with the number of its
  path's sharp corners ([pipe](sweeps-surfaces.md#pipe)).

## Dependencies of a design object

A branch whose child's definition names geometry on the parent (a
constraint's or a joint's faces, a fillet's edges, the face a sketch lies
on, what a sketch projects) lists it in `geometry`, with `used_by`, the
feature that uses it (the child). A branch that names none (a profile, a
whole body, a parameter, a cut scope, a placement) has neither. Each item
has its `kind`, its names, and `source`, the occurrence path from the root
it was picked at (`O1/O3`; `""` in the root; the placement the feature's own
component is first shown at for its own geometry; left out when that
component is placed nowhere):

- `datum`: `feature`, construction geometry or an axis or a point a feature
  makes;

### Feature definitions > construction_plane, construction_axis, construction_point

Named `Plane1`, `Axis1`, `Point1`; they make no bodies. Their result is a
datum, which follows parameter edits and is cached like a body. The
`preview` of a construction feature adds its `datum` (the `datum` query's
form). Inputs that do not fit (parallel lines, collinear points, lines that
pass each other) fail the feature with a message.

#### Feature definitions > construction_plane, construction_axis, construction_point > Path limits in the preview

The preview of a `construction_plane` of type `along_path` and of a
`construction_point` of type `along_path` (`add_feature` and
`edit_feature`) reports, beside its `datum`, where its path begins and
ends and where the datum stands on it, for the panel's markers at
Distance 0 and 1 and its Distance handle (an arrow for a point) that drags
the datum along the path:

```json
"datum": {"type": "point", "point": [25, 0, 0]},
"path_limits": {"start": [0, 0, 0], "end": [60, 40, 0], "length": 100, "closed": false,
                "at": 25, "tangent": [1, 0, 0]}
```

- `start`, `end`: the path's points at the fractions 0 and 1 (with
  `physical`, at the lengths 0 and `length`), through the same path
  evaluation as the datum (`EvalContext::path_point`): the chain's order,
  `reversed` (its stored direction), the occurrences the path is linked
  from; in the datum's coordinates, as `datum.origin` is.

- `length`: the path's length in mm, as its fractions measure it
  (`resolve_path_length`, `core/model/src/features/geom_ref.rs`): the sum of
  a sketch chain's pieces, a 3D sketch's route or an Intersection Curve
  measured along it; for a path of body edges how far the fraction 2 lies
  past the fraction 1 along the end tangent, as the kernel's chain goes on
  straight past its end.

- `closed`: the two points one, within the join tolerance of where they
  lie (`join_tolerance_of`): a closed sketch chain, a circle, a closed
  route.

- `at`: how far along the path the datum stands, in mm from its start:
  the `distance` times `length`, or with `physical` the `distance` itself.
  The value the preview was made with, so that the handle starts from the
  place the preview shows (not from a value typed since).

- `tangent`: the path's unit tangent there, the way the distance grows,
  in the datum's coordinates (for a plane its normal before `flip`; with
  `flip` the `datum`'s normal points against it).

#### Feature definitions > construction_plane, construction_axis, construction_point > Display size and Keep Screen Size

- A preview (`preview` of `add_feature` or `edit_feature`) takes the same
  `display_size`: its `datum` `drawn` is at that size (`source`
  `display_size`); null draws it fitted, left out an edited feature's own
  size (`Document::preview_drawn`). `display_offset` likewise;
  `screen_size` is taken and changes nothing in `drawn`.

- The `feature` query lists a construction plane's or axis's
  `display_size` and `display_offset` (left out when none) and
  `"screen_size": true` (left out
  when off): an edit panel reads them while the timeline is rolled back.
  The `datums` and `datum` queries list `"screen_size": true` too.

### Feature definitions > coordinate_system

- **Its datum** is a plane with the frame (as a joint origin's): the
  `datum` and `datums` queries give `type` `plane`, `origin`, `x_axis`,
  `y_axis` and `normal` (Z). So everything that takes a plane with its
  frame takes it: a sketch on it (`sketch.create` with `"plane": "F5"`:
  the sketch's x and y along the frame's X and Y, also with `upright`, and
  its YZ and XZ planes as own frames: [An upright sketch
  frame](sketch-geometry.md#an-upright-sketch-frame)), a joint's or joint
  origin's geometry (the frame itself), Align's plane, and another
  coordinate system's `z_axis` (its Z).

## Datum queries: datums and datum

**Where a construction plane or axis is drawn (`drawn`).** Without a
`display_size` a construction plane or axis is drawn at the size and shape
of what it is made from, worked out with the feature
(`features/construction/drawn.rs`), so it follows the model. The `datums`
and `datum` queries (and a construction feature's preview, under `datum`)
give it as `drawn`:

| Field | Meaning |
|---|---|
| `source` | `fitted` (what it is made from), `display_size` (its resize handles' size) or `default` (nothing to measure) |
| `rect` | a plane's: `center`, `x_axis`, `y_axis` (unit, in the plane), `width`, `height` (mm, the margin included) |
| `segment`, `length` | an axis's: `start`, `end` (along its direction), and the distance between them |
| `size` | with `display_size` and `default`: the square's side, a rectangle's `[width, height]` or the line's length |

- A plane made on or from a face (`offset`, `offset_through_point`,
  `angle`, `tangent`, `tangent_at_point`, `midplane`): a rectangle over
  the faces' outlines seen along its normal (`Kernel::face_boundary`,
  else `Kernel::face_outline`), along their longest straight edge, else
  along the plane's `x_axis`; made from another construction plane, over
  that plane's extent (without its margin).

- A plane through edges or points (and one on a face without an
  outline, and `perpendicular_at_point`, edge-on to its face): a square
  over where it cuts the boxes of the bodies its references are on, else
  over the referenced geometry.

- A plane made through a point (`three_points`, `edge_and_point`,
  `normal_to_line`, `normal_at_point`, `offset_through_point`,
  `tangent_at_point`, `perpendicular_at_point`) is drawn at the size above
  (or the default one), centred on its point as seen along its normal, the
  first one of three.

- An axis: along its edge's, faces', planes' or points' extent, else
  where it passes through their bodies' boxes.

- The margin all round: 5 % of the larger side, at least 3 mm. Nothing
  to measure (a `fixed` or `flange_wall` plane, an offset of an origin
  plane, a `fixed` axis): `default`, 100 mm about the datum's origin.

- A `display_size` draws a square of that side or a rectangle of that
  width and height (a line of that length) about the middle of the fitted
  extent (about the origin, or the point it is made through, without one);
  null brings the fitted extent back. Origin datums, points, joint
  origins and coordinate systems have no `drawn`.

- A plane's `display_offset` moves the `rect` from there and is in its
  `center`; `source` still says what sets the size.

- With Keep Screen Size on, `drawn` is still the size in millimetres.

- Tests: `core/model-tests/api/src/datum_drawn_extent_tests.rs` (a plane
  off a face and one off that plane, an axis along an edge, the default,
  a display size over it, a rectangle, a shift that follows the face and is
  reset, a plane about its first point, the file, an edit followed), the unit tests in
  `features/construction/drawn.rs`; `app.ui-*construction-size`.

### Measure > Selections by names and as entities

They take what an agent has at hand without looking up ids first, and
every refusal names the values that would be taken (`api::analysis`
`resolve_selection`, `occurrence_path`, `selection_transform`):

- **Origin datums by name.** `datum` (and a text selection) takes the
  origin datums by id or name in any case: `"xy"`, `"XY"`, `"xz"`,
  `"yz"`, `"x"`, `"y"`, `"z"`, `"origin"`; with `occurrence` it is that
  occurrence's own origin datum. Anything else that is no construction
  feature is refused as `invalid datum top: a construction feature
  ("F5") or an origin datum ("xy", "xz", "yz", "x", "y", "z", "origin")`.
  The `datum` query takes them the same way.

- **The entity form.** A selection can be an entity as `ui_state` lists
  the selection and `ui_select` takes it: `kind`, `owner`, `name`,
  `occurrence` (its `geometry`, `reference` and `text` are taken and not
  used, so an entity can be passed on unchanged). `face`, `edge` and
  `vertex` are `{"body": owner, kind: name}`, `body` is `{"body":
  owner}`, `plane`, `axis` and `point` are `{"datum": owner}` (`name`
  empty), each with the entity's `occurrence`; so `{"kind": "point",
  "owner": "origin", "name": "", "occurrence": "O1/O3"}` is that
  occurrence's origin point. `sketch_curve` and
  `sketch_point` are `{"sketch": owner, "curve" | "point": name}`. Other
  kinds (profiles, components, sketches, features) are refused (`a sketch
  entity cannot be
  measured: …`), as is an entity that also gives `body`, `face`, `edge`,
  `vertex`, `datum`, `opening`, `at`, `sketch`, `curve` or `point`.

### Section Analysis > The section query and the shapes

`analysis_shape(request)` returns a shape handle for display, null when
there is none:

| `shape` | Fields | Shape |
|---|---|---|
| `datum` | `uid` (`F3`, `xy`), `size` (default 100) | a square face, an edge or a vertex |
| `section` | `plane`, `body`, `occurrence` (optional), `curves` (default false) | the section faces, or curves |
| `clip` | `plane`, `body`, `occurrence` (optional) | the body without the half-space on the plane's normal side; what is left of its faces, edges and vertices keeps the body's names (picks on the clipped view refer to the body), faces on the plane stay whole, and the caps have no names. A body the plane does not reach is not cut: one behind the plane (touching it at most) is the body's own shape, one wholly on the normal side an empty compound |
| `interference` | `a`, `b` (each a body uid, its component's only placement, or `{"body", "occurrence"}`) | their overlap where the design places them, in the design's coordinates ([Interference](#interference)); with `"threads": true` what is left of it without the overlap of [mating threads](#interference-of-threaded-joints) |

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

### Picks on drawing views > What a click takes

`drawing_pick` and a command's picks given as sheet points take only what
the view draws, for every `type` and `want` but `snap` (`snap` takes any
point):

- **A straight edge drawn along a round face's axis** (both its ends on
  the axis's line, within 0.05 mm of paper): a click on the axis (within
  half the radius) for `any`, `dimension` or `datum` takes that edge
  rather than the face, whichever is nearer the eye; `round` and `circle`
  take the face.

- **A line the view draws is its straight edge's**: a click for anything
  (`want` `any`, `dimension` or `datum`, the Dimension tool's Auto, a
  linear dimension, a note) that finds a round face seen from the side on
  its outline, nearer the outline than half its radius from its axis,
  takes the straight edge drawn along that outline within 3 mm of paper,
  parallel to the axis: where a rounded tube's corner meets its flat side
  the edge lies on the tube's long line, which is also the round face's
  outline, and alone it gives the tube's length. A click on the face's
  axis keeps the face, and the `radius`, `diameter` and centre mark types
  (`want` `circle`) pick the face on its outline too.

### Picks on drawing views > The choices of a press held still

- **Within reach, as a click takes it**: points within 2 mm, edges,
  circles, round faces and cut lines' pieces within 3 mm, where the view
  shows them (inside a detail's circle, beside a break's bands), and also
  what a plain click leaves out ([What a click takes](#what-a-click-takes):
  seams, edges seen end on, rim points, unmarked centres, hidden and
  tangent lines and round faces the view does not draw), with the
  circles' and round faces' rim points along the view's x and y also
  without `from`. What is taken follows the want as the click's does:
  `dimension` and `any` (and `datum`) points and wholes, the Dimension
  tool's centre pattern circles too; `round`/`circle` circles and round
  faces; `straight`/`line` straight edges (and for `straight` the centre
  lines the view draws); `point` and `snap` points (for `point` a circle's
  or a round face's centre within reach too); `edge` model edges whole.
  With `from` (a dimension's first pick) the extreme points along the
  line from it are among them, as for the click.

## Annotations

Dimensions and leader notes kept in the design
(`core/model/src/document/annotations.rs`, `core/model-api/src/annotations.rs`,
`iso286.rs`), grown from the [measurement objects](construction-measure.md#measurement-objects):
every measurement object is an annotation and the measurement commands are
short forms of these. ISO 129 style and millimetres. An annotation is a
dimension (`kind` one of the measurement kinds), a leader note (`kind`
`note`), a datum label (`datum`), a feature control frame (`frame`)
([Datums and feature control frames](#datums-and-feature-control-frames)),
a hole callout (`hole_callout`, [Hole callouts and the reference
look](#hole-callouts-and-the-reference-look)), or a material or process
note (`material`, `process_note`: [Material and process
notes](app-and-agents.md#material-and-process-notes)). It has the
measurement's `name`, `color`, `visible` and picks (`a`, `b`), and:

| Field | Meaning |
|---|---|
| `number` | its own number in the design, given when it is added and never again: what a [link of the Notebook](app-and-agents.md#notebook) names, and what the view shows with `shows` `number`. Read only. |
| `shows` | how the model shows it: `full` (the default), `name` (its name at its place) or `number`; `visible` false hides it. |
| `group` | a group's name (`Manufacturing`), trimmed; left out for none. The application shows and hides a group at once and snapshots one. |
| `plane` | the plane it lies in: `{"normal": [x, y, z]}` (a direction in the first pick's own coordinates, so that it turns with the pick's occurrence; a length's plane is turned square to its ends), with `"x"` for a note or a diameter (the direction its text runs along, likewise), or `{"pick": <pick>}`, a planar face or a datum plane it lies parallel to and follows. Left out: chosen from the picks — a length's plane is square to the coordinate axis least along it (Z, then Y, then X), or, where a planar face at a pick holds the length and is not parallel to that, the face's nearest it; a note's is its face's plane (else XY). A radius and an angle lie in the plane of their circle or rays and take no `plane`; a diameter does too unless it has one, which is its leader's (one added in a view takes the view's: a leader from outside with its text level in that plane). |
| `line_offset` | a length's dimension line from its ends, mm, signed across the ends in the plane; left out, outside its bodies' extent in the plane ([Annotations' look](#annotations-height-colour-and-placement): 6 text heights past the bodies, stacked outside parallel lines; without a body, a quarter of the length, at least 1 mm); an angle's arc radius, more than 0 (half the distance from the corner to the nearer pick's point, else five text heights). None for a radius, a diameter or a note. |
| `text_offset` | `[along, across]`, mm in the plane: a dimension's text from its default place (the dimension line's middle; a circle's one and a half radii out along `across` of its axis, at least three text heights past its rim; outside an angle's arc's middle, its near edge 1 mm clear of the arc); a note's (a datum's, a frame's, a hole callout's) text from its arrow's point (four and three text heights when left out). |
| `format` | a dimension's `{"decimals"` (0 to 6; up to three without trailing zeros when left out), `"prefix"` (in place of the kind's: `Ø` for a diameter, `R` for a radius; `""` for none), `"before"`, `"after"` (own text, e.g. `4 x`, `THRU`), `"replace"` (a text in place of the value and its tolerance), and the length display of [Drawing settings that annotations follow](#drawing-settings-that-annotations-follow) (`length_display`, `fraction_precision`, `alternate_units`)`}`; left out when all are defaults. |
| `tolerance` | a dimension's `{"type": "symmetric", "value"}` (±), `{"type": "deviations", "upper", "lower"}` (signed, upper more than lower), `{"type": "limits", "upper", "lower"}` (the same deviations written as the largest and smallest size), or `{"type": "fit", "code", "deviations"}` (an [ISO 286 code](#iso-286-fit-codes) on a length, `H7` a hole's, `g6` a shaft's, of the size as written (its range by the value rounded as shown) — a radius' of its diameter's size, with half its deviations; `deviations: true` writes them in brackets); millimetres for lengths, degrees for angles. |
| `text` | a note's text, lines split at `\n`. `{Mass}`, `{Material}` and the other properties, and `{param:width}`, are filled in as on [drawings](parameters.md#properties-in-drawings-notes-and-texts), with the component of the note's pick; `label` has the words as shown, `text` as written, and `label`'s `warning` names a parameter that is not there. |
| `at` | a note's, a datum's, a frame's or a hole callout's point as picked, in the pick's own (its component's) coordinates: the arrow follows the pick's occurrence and stays on the pick when the model changes ([A leader's point on edited geometry](#a-leaders-point-on-edited-geometry)). |
| `letter` | a datum label's letter ([Datums and feature control frames](#datums-and-feature-control-frames)). |
| `frame`, `on` | a feature control frame's tolerance, and the dimension or hole callout (its name) it stands under instead of a leader. |

### Annotations > `add_annotation`

| Command | Fields | Result |
|---|---|---|
| `add_annotation` | `a`, `b`, `kind` (as `add_measurement` chooses it when left out; `note` when a `text` is given; `datum` when a `letter` is given; `frame` when a `frame` is given; `hole_callout`, `material` and `process_note` only when given), `name` (the kind's next free one: `Distance1`, `Note1`, `DatumA`, `Frame1`, `HoleCallout1`), `color` (`#rrggbb` or `auto`, the default), `group`, `visible`, the fields of [Annotations](#annotations), `view`, `preview` | `name`, `kind`; undo step `Add Distance1`; with `preview`, the annotation it would add, nothing stored |

### Annotations > Datums and feature control frames

- **`datum`**, a datum label (ISO 5459) on a planar face, an edge, a
  round face (its axis) or a datum plane or axis: its `letter`, one or two
  capitals but I, O and Q, each letter once in the design and its
  drawings; left out, the first free one (A, B, C, … Z, then AA, AB, …).
  Its default name is `Datum<letter>` (`DatumA`). Its leader ends on the
  feature in a filled triangle (its `terminator` is `datum`). The label is
  `{"text": "A", "datum": "A"}`.

## Annotations on drawing views

| `type` | Picks | Shows |
|---|---|---|
| `dimension` | one or two | the dimension its picks choose, stored as that type ([Dimensions chosen by their picks](#dimensions-chosen-by-their-picks)) |
| `linear` | two | the distance of the picks along the view's x (`"along": "horizontal"`), its y (`"vertical"`) or `"aligned"` (square to a straight edge picked, else along the line between them), or along or square to a reference edge (`"parallel_to_edge"`, `"perpendicular_to_edge"` with `reference`: [Linear dimensions aligned to an edge](#linear-dimensions-aligned-to-an-edge)); left out, from the placing click ([Linear and ordinate dimensions](#linear-and-ordinate-dimensions)); a straight edge stands for its middle, its extension line starts at its end nearer the dimension line |
| `angle` | two straight edges, circles or arcs seen edge on, free-form edges drawn as straight lines, centre lines, edge extensions' lines or straight lines drawn in the view | the angle of one sector of their crossing as seen, an arc about their corner (refused for parallel ones) with an arrow at each end, each along the chord from its tip to the arc's point an arrow length back so that its base's middle lies on the arc; the value outside the arc's middle, across its bisector, its near edge 1 mm clear of the arc whatever the text's height ([Angles](#angles)) |
| `radius`, `diameter` | a circle or a round face, or a centre pattern's circle | its true radius or diameter: end on, a line from the centre (across for a diameter) to the rim, run on to the text on a shoulder; from the side, a linear dimension across it ([Radii and diameters](#radii-and-diameters)) |
| `ordinate` | an origin and a point | the point's coordinate from the origin along the view's x or y (`along`), on a leader to the origin's level |
| `center_mark` | a circle seen end on, or a round face from the side | crossed centre lines beyond the rim, or the face's centreline ([Centre marks, centrelines and extensions](#centre-marks-centrelines-and-extensions)) |
| `centerline` | a round face, two circles or points, two parallel edges, or two concentric arcs | the axis; the line through the centres; the line halfway between the edges, over both; a curved slot's centre arc. A circle seen edge on counts as the straight line it is drawn as: two of them, or one beside a straight edge or a section's cut line, whose lines are parallel and not one line give the line halfway between those lines, over both (a turned part's end faces' rims: square to its axis, as long as the larger rim); two drawn on one line keep the line through their centres. A circle seen tilted (drawn as an ellipse, as on an isometric view or on an inclined face) is no such line: it counts by its centre, so two of them give the line through their centres |
| `center_pattern` | one circle seen end on, or several | the pattern's circles found from one, with the circle or the line through their centres |
| `edge_extension` | two straight edges, or one | thin lines running the edges on to where they meet, or one edge beyond its ends |
| `note` | one | `text` (lines split at `\n`) on a shoulder, a leader to the pick's point nearest where it was clicked ([Leaders and symbols](#leaders-and-symbols)) |
| `datum` | one | the letter (`letter`; the first one neither the drawing's datum labels nor the model's have) in a square on a leader ending in a filled triangle (ISO 5459; a filled dot on a face picked face on, `terminator`): the triangle's base along the pick at the tip (an edge's direction, a circle's tangent, a round face's outline; square to the leader on a point), on the square's side of it; the leader from the triangle's apex to the middle of the square's side that faces it (bottom, top, left or right), never through the square or its letter |
| `frame` | one | `frame`'s cells (the characteristic's symbol drawn as lines, the zone, the datums) on a leader from the end of the frame its arrow lies beyond, else from the middle of its lower or upper side, never through the frame |
| `finish` | one; none on the sheet | ISO 1302's symbol on the surface: `finish` `{"process": "any" \| "removal" \| "no_removal", "text": "Ra 1.6", "rotation": 30, "stand": "left"}`, square to its pick on the side away from the material unless turned by `rotation`; without `view`, with `sheet` and `at`, a symbol of the sheet |
| `hole_callout` | a hole's circle seen end on, or its round face from the side | the lines the model's hole callout writes for that hole, on a shoulder with a leader to the pick ([Hole callouts on drawing views](#hole-callouts-on-drawing-views)) |
| `weld` | one: an edge, a corner or a joint's edge | a weld symbol by ISO 2553 or AWS A2.4 as the drawing's standard says ([Weld symbols on drawing views](#weld-symbols-on-drawing-views)) |
| `edge_break` | one: an edge or a corner | an edge break symbol by ISO 13715 ([Edge break symbols on drawing views](#edge-break-symbols-on-drawing-views)) |
| `hole_table`, `parts_list`, `bend_table` | none, or a hole table's origin | a table ([Tables on drawing views](#tables-on-drawing-views)) |
| `balloon` | one: an edge or a face of a component's body | that component's number in a parts list, in a circle on a leader to the pick |
| `line`, `arc`, `rectangle`, `hatch`, `text` | none (`refs` for a drawn item's points) | lines, arcs, rectangles, hatches and texts drawn outside the model, in a view or on the sheet ([Lines, arcs, texts, rectangles and hatches](#lines-arcs-texts-rectangles-and-hatches)); a `text` on the sheet is a text note |

### Annotations on drawing views > Picks on drawing views

A pick may also be:

- **A point on a face** (`on_face`). A Datum Label click inside a planar
  face's outline, where the view sees the face face on and no edge, point
  or round face is within reach (`drawing_pick`'s `type` `datum`, or its
  `want` `datum`; `seen` `face`), picks the face with the point:
  `{"body", "face", "on_face": [u, v]}`, the point in the face's own
  coordinates (millimetres from its plane's origin along axes chosen from
  the plane's normal, in its body's coordinates), so it keeps its place on
  the face when the model or the view changes. The face nearest the eye
  wins. `on_face` is refused with an edge or a point.

#### Annotations on drawing views > Picks on drawing views > What a click picks

A plain click takes only what the view draws, for every `type` and
`want` but `snap`:

- **A straight edge on a round face's outline or axis wins.** A click for
  anything (`want` `any`, `dimension` or `datum`, Auto, a linear
  dimension, a note) that finds a round face seen from the side on its
  outline, nearer the outline than half its radius from its axis, picks
  instead the straight edge drawn along that outline within 3 mm of
  paper, parallel to the axis (the edge where a rounded tube's corner
  meets its flat side; alone it is the tube's length); a click on the axis
  (within half the radius) takes a straight edge the view draws along the
  axis (both its ends on the axis's line within 0.05 mm of paper), rather
  than the face, whichever is nearer the eye. The `radius`, `diameter`,
  centre mark types (`want` `round`, `circle`) take the face.

**Where a round ends.** A circle or an arc seen edge on and a
round face seen from the side are drawn as straight lines, whose ends are
often no vertex of the model: the top of a plate with a rounded end seen from
its side, the corners of a turned part. Each such end is a point a click
takes, for whatever takes a straight edge's end (`want` `any`, `dimension`,
`datum`, `point`, `snap` and the types that ask them):

- its pick is the edge, else the round face, with the direction the end lies
  in as `extreme`, so that it follows the model; the answer says `corner:
  true`, and the application names it as a sharp corner (*Corner of Base1*).
  An end that is the arc's own start or end stays that; where the lines of an
  edge and of a face end in one place, the edge's is the pick; where another
  point a click takes lies there, that point;

- a round face has an outline only on a side it reaches round to: none below
  the axis of a plate's rounded top;

- a click (not a snap) takes it only where the view draws the corner: its
  line drawn up to it, and there ending or met by another line. The rim of a
  hidden hole on a plate's edge, which runs on past it, ends in no corner;

- it reaches as a corner on a circle seen edge on does (below): within a
  click's reach and at most a sixth of the line from it past the click, so
  that the rest of the line picks the circle or the round face;

- `snap` takes each line's middle too (`middle: true`), except where the click
  is nearer the round face's own axis, whose centre line it then goes onto.

`datum` takes any point within 2 mm first, before a circle too.

**A held press** (`choices`) lists every distinct reference within the
click's reach that the `type` or `want` takes, each as the answer gives
the click's pick, with `name`, the body's name as the view shows it (its
occurrence's where it has one); the click's own pick first. Within reach
as a click takes it: a point within 2 mm of paper, an edge, a circle, a
round face or a cut line's piece within 3 mm, where the view shows it;
what is taken follows the want as the click's does (`dimension`, `any` and
`datum` points and wholes, Auto's centre pattern circles too;
`round`/`circle` circles and round faces; `straight`/`line` straight
edges, for `straight` the centre lines the view draws; `point` and `snap`
points, for `point` a circle's or a round face's centre within reach too;
`edge` model edges whole); with `from` the extreme points along the line
from it. It also lists what a plain click leaves out (seams, end-on edges,
rim points, unmarked centres, hidden and tangent lines and round faces the
view does not draw, each with its words), the extreme points of whole
circles, a thread's lines, and, for Auto, `linear` and `ordinate`, each
crossing within 2 mm of the press (3 mm for a `want` `point`) of two
edges picked whole within that reach, where both are drawn as visible
lines beside it (a step of 0.5 mm of paper along each), the view sees the
point and no edge ends there, nor the line of a round (`intersection`: `{"first": "edge" |
"circle", "second": "edge" | "circle", "one_body": bool, "second_name":
"Body5"}`, `items` the two edges' marks before the point's). A round
face's outline seen from the side crosses edges and other outlines the same
way and is an `edge` in the answer; the pick then names the
face with the `side` of its axis the outline lies on (a direction in the
body's coordinates) in place of its `edge`, on the pick itself or in its
`crossing`. One of a
kind: picks of one body (in one occurrence) that the view sees as the
same point, line, circle or axis (within 1e-6 mm) are one choice; another
body's never merge, nor a centre line the view draws with the model's.
Order: the click's pick, then the nearest (within the click's tie of 0.25
mm of paper as near), of those as near the ones on a visible line, then
the ones nearest the eye; at most 20. With `choices` the answer has
`choices` also when the click itself takes nothing (`"pick": null`) but
something undrawn lies within reach.

### Annotations on drawing views > Colours, letters and hidden annotations

**Colour.** Every annotation on a view takes a colour of its own
(`AnnotationType::takes_color`): a dimension (`linear`, `angle`,
`radius`, `diameter`, `ordinate`), `hole_callout`, `center_mark`,
`centerline` and `center_pattern`, a leader `note`, the symbols (`datum`, `frame`, `finish`,
`weld`, `edge_break`), a `balloon`, an `edge_extension` and the tables
(`hole_table`, `parts_list`, `bend_table`); so does a text, a surface
finish symbol and a custom table on the sheet (stored as the note's
`color`). An annotation of what is drawn on the sheet takes one too.
`edit_drawing_annotation`'s `color`, one of `red`, `yellow`, `green`,
`cyan`, `blue`, `magenta`, `gray`; `null` sets it back to Auto (the
sheet's ink). It is stored as the annotation's `color` (left out for Auto)
and listed in the `drawing` query's annotation entries, each of which says
whether it takes one (`takes_color`) and a text colour
(`takes_text_color`), what the Drawing panel shows its rows by. A line,
an arc, a hatch or a text drawn in a view or on the sheet keeps its pen in
the sheet's ink and is refused a colour (`only an annotation, a text on
the sheet, a symbol or a table has a color of its own: …`). A table's
colour is its grid's and its texts'; a balloon's its circle's, leader's
and number's; a symbol's its lines', leader's and texts'.

### Drawing annotations' commands and queries > `drawing_pick`

| Query | Fields | Result |
|---|---|---|
| `drawing_pick` | `drawing`, `sheet` (0), `view` (the smallest drawn view there when left out), `at` (a sheet point), `type` (an annotation type: what it picks) or `want` (`any`, `point`, `line`, `circle`, `snap`, `datum`, `edge`, `dimension`, `round`, `straight`; neither given: `dimension`, the Dimension tool's Auto), `outline`, `from`, `from_edge`, `tangent`, `choices`, `quadrants`, `break`, `pick`, `prepare` | `view`, `pick`, `seen`, `at`, `items`, and what the pick is (below); `"pick": null` where the click picks nothing |

`want`: `any` (a point near the click if there is one, else an edge or a
face; when a circle or an arc nearer than the point is taken: "Which
comes first" under [What a click picks](#what-a-click-picks)), `point` (an
edge's end or a circle's centre; a circle's rim gives its centre), `line`
(a straight edge), `circle` (a circle or a round face), `snap` (a point a drawn item snaps to), `datum` (as `any`, else a
planar face seen face on with the click inside its outline), `edge` (a
model edge, whole, whatever its curve: what Edit Line changes),
`dimension` (as `any`, and a centre pattern's circle), `round` (what a
radius or a diameter measures: a circle, a round face or a centre
pattern's circle), `straight` (what an angle is between: a straight edge,
a circle or an arc seen edge on, a free-form edge drawn as a straight
line, a centre line the view draws, an edge extension's line or a straight line
drawn in the view). A `type` picks what that type wants (`radius` and
`diameter` as `round`, `angle` as `straight`, `center_pattern` circles,
`edge_extension` straight edges, `hole_callout` a circle or a round
face). What a click takes, its reach and order: [What a click
picks](#what-a-click-picks).

### Drawing annotations' commands and queries > `drawing`

**Groups and pens.** With `geometry` the sheet asked for gives its
`groups` as the export writes them (`class`, `id`, `color`, `items`:
`{"line": [a, b], "pen"}`, `{"arc": {"center", "radius", "start",
"end"}, "pen"}`, `{"polyline": points, "closed", "pen"}`, `{"fill":
points}`, `{"shade": points, "from", "to", "colors"}` (a linear gradient:
`colors[0]` at `from`, `colors[1]` at `to`, sRGB 0–1), `{"text", "at",
"height", "width", "angle", "anchor"}` (`width`: how wide the layout
measures the text in sheet millimetres, Helvetica's advances as the PDF
writes it; the application paints it that wide), `{"image", "format",
"at", "size"}`) and `pens`, the writers' widths and dashes of the pens in
sheet millimetres (`{"thick": {"width": 0.35, "dashes": []},
"extra_thick": {"width": 0.7, …}, …}`; the application draws the sheet
with them): `thick`, `extra_thick`, `thin`, `hidden`, `hatch`, `chain`,
`frame`, `dashed_thick`, `dashed_extra_thick`, `chain_thick`,
`chain_extra_thick`, `phantom`, `phantom_thick`, `phantom_extra_thick`.
Groups: `view` (`id` `view-front`, … by its direction, `view-section`,
`view-detail`, else `view-V<id>`; each view drawn names the `group` of its
lines), `view-label`, `section-line`, `detail-circle`, the annotations'
(`dimension`, `center-mark`, `edge-extension`, `note`, `hole-callout`,
`datum`, `feature-control-frame`, `surface-finish`, `balloon`,
`weld-symbol`, `edge-break-symbol`, `hole-table`, `parts-list`,
`bend-table`, `sketch`, each `A<id>`; `model-annotation`, `M:<name>`;
`retrieved-dimension`), `frame`, `zones` ([A sheet's
zones](drawing-views.md#a-sheets-zones)), `title-block`, `revision-table`.
A group drawn faded on the screen has `alpha`, its opacity from 0 to 255
(128); left out, it is opaque. It is a line, an arc, a text or a hatch of
the sheet's own (`sketch`) on a locked layer, or beside a block or an
external reference edited in place in that sheet's paper space. Plots and
exports draw it as it is.

### Point clouds > Survey point clouds

| Query | Fields | Result |
|---|---|---|
| `terrain_volume` | `name` (the cloud), `cell` (mm), `datum` (mm, 0), `boundary` or `profiles` (as `extract_contours`'s) | `above_mm3` (cut: heights above the datum times the cell's area), `below_mm3` (fill), `net_mm3`, `area_mm2`, `cells`, `empty_cells` (inside the boundary without a height, left out), `filled_cells`, `low_mm`, `high_mm`, `points`, `name` |

### Visibility and display > Display size of planes and axes

- The `datums` and `datum` queries list `"display_size"` for a datum that
  has one (left out otherwise); the design file keeps it on the feature
  (`"display_size": 40` or `[220, 30]`, left out when not set), a design
  comparison lists it as a `display_size` change. Deleting the feature
  forgets it; a file with a size on another feature, or two sides on an
  axis, reads without it, a size that is not a positive number or two is
  refused. A plane's `"display_offset": [40, -10]` is listed, kept,
  copied, compared, exported and forgotten the same way.

- **Where it is drawn:** without a `display_size` a construction plane or
  axis is drawn at the size and shape of what it is made from; the
  `datums` and `datum` queries give it as `drawn` ([Datum queries: datums
  and datum](construction-measure.md#datum-queries-datums-and-datum)).

## Folders of sketches and construction

- The `timeline` and `feature` queries list `"folder"` for a feature in one
  (left out otherwise), `datums` and `datum` for construction geometry.
