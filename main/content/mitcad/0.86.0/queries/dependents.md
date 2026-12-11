{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "dependents",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/dependents.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/dependents.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `dependents` | `uid` | `dependents`: `uid`, `name` of the features that refer to it, directly or through others, in timeline order (what `delete_feature` with `dependents` deletes too); a cut-scope exclusion is no reference, so a cut that only excludes the feature's component or body is not listed (mitcad#1236) |

#### Feature definitions > extrude > Assembly scope for Extrude Cut

Exclusions are no references (mitcad#1236). An occurrence in `excluded` or a
body in `excluded_bodies` names what the cut leaves alone, so it makes the cut
a dependent of no feature that builds that occurrence's bodies or that body:
the `dependents` query does not list the cut for them, `delete_feature`
deletes them without refusing, `delete_feature` with `"dependents": true`
does not take the cut along, and they may be suppressed or moved after the
cut. An exclusion of an occurrence that is not placed yet at the cut, or of a
body that is not there at the cut, leaves nothing alone there and does not
fail it. When a delete (`delete_feature`, `delete_occurrence`, `build_remove`) takes the
excluded occurrence or body out of the design, or the feature that made the
body, the exclusion is dropped from the scope: the cut keeps working, and the
command's result has an `info` notice about the cut (`target`: its uid) for
each exclusion dropped. Undo restores it. The real references keep their
dependencies: an explicit scope's `included` components, `participants`,
`object_links`, the profile's sketch and its projections, and planes on
another component's geometry. The cut scope is the only stored list of what
something leaves out: `combine` (its tools and `tool_links`), `split_body`
(its tools and `tool_links`), the moves (the bodies and occurrences they
move), the patterns (their objects) and Section Analysis (its plane's and
axis' occurrences) name only what they use, so what they name stays a
reference; the `interference` query's `bodies` are a query's input, not
stored in the design.

### Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `add_feature` | `def`, `name` (optional), `component` (optional: a component's uid or name; the active component when left out), `after` or `index` (optional: where in the timeline, see [Adding a feature in the middle of the timeline](commands-2.md#adding-a-feature-in-the-middle-of-the-timeline)); `fit_faces` and `shared` (a thread, at the marker: its faces fitted to it in the same undo step, [Fitting the face to the thread](#fitting-the-face-to-the-thread-mitcad1632)); `uid` (optional: the feature's uid instead of the next one, refused when a feature has it; counting goes on after the larger of the two, [Scripts from the timeline](#scripts-from-the-timeline-mitcad2245)); `pieces` (optional, with `uid`: what the feature remembers of the pieces of its splits, as the design file's `split_pieces`, mitcad#2268) | `uid`, `name`, `parameters` (created); with `fit_faces` `fitted` and `fit_left`; for a new-component operation placed beside a component that takes no components `placed_in`, `instead_of`, `placement_warning` ([Design policy](commands-2.md#design-policy)) |
| `edit_feature` | `uid`, `def` (same type) | `parameters` (created); `user_parameters` and `notes` when a value that uses its slot's own parameter kept that parameter as a user parameter ([Values](#values), mitcad#1536); when the edit makes a new component placed beside a component that takes no components `placed_in`, `instead_of`, `placement_warning` ([Design policy](commands-2.md#design-policy)) |
| `delete_feature` | `uid`, `dependents` (default false) | `deleted`: uids in timeline order; `notices` for the cut-scope exclusions it dropped ([Assembly scope for Extrude Cut](#assembly-scope-for-extrude-cut)). What a joint that goes as a dependent placed stays where it is (mitcad#1820) |
| `suppress_feature` | `uid`, `suppressed` (default true), or `expression` (a condition the suppression follows; [Bindings](commands-2.md#bindings-values-from-expressions)); `dependents` (default false: with `suppressed: true`, the active features that use it too, [Suppressing with the dependents](#suppressing-with-the-dependents-mitcad2314)) | with `dependents` `suppressed`: the uids whose suppression changed, in timeline order |
| `reorder_feature` | `uid`, `index` (new timeline index) | |
| `rename_feature` | `uid`, `name` | |
| `rename_body` | `uid` (body), `name`; or `formula` instead of `name`: a text formula the name follows ([Names by formulas](#names-by-formulas-mitcad3861)) | with `formula`: `name`, the name it gives |
| `set_marker` | `position`: the number of features before the marker; `temporary` (default false) | |
| `add_parameter` | `name`, `value` (number in mm, or an expression) or `expression`, `unit` (optional), `comment`, `min`, `max`, `step`, `strict` ([Parameter limits](commands-2.md#parameter-limits)), `group` (a path nested with `/`, made when it does not exist; [Parameter groups](#parameter-groups-mitcad2180)), and the form fields of `set_parameter` but `reset` ([Parameter forms](#typed-parameters-and-parameter-forms-mitcad2691)), one undo step | |
| `set_parameter` | `name`, and any of: `value` (number in mm or rad, written in the parameter's unit, or an expression; `true`/`false` for a boolean) or `expression`, `unit`, `comment`, `favorite`, `min`, `max`, `step`, `strict` ([Parameter limits](commands-2.md#parameter-limits)), `group` (a user parameter's; `""` takes it out of its group, [Parameter groups](#parameter-groups-mitcad2180)), `type`, `published`, `label`, `help`, `widget`, `value_labels`, `value_pictures`, `visible_when`, `formula`, `reset` ([Parameter forms](#typed-parameters-and-parameter-forms-mitcad2691)); one undo step | `changed`: parameters whose values changed, the text parameters whose texts changed among them, whether `value` or `expression` was given |
| `rename_parameter` | `name`, `new_name` | |
| `remove_parameter_name` | `name`: a dimension's or a feature's parameter (or a driven dimension's reference) | `name`: its automatic name now (the next free `d<n>`), `rewritten`: the parameters whose expressions were rewritten ([Values](#values), mitcad#1577) |
| `delete_parameter` | `name` (only when no feature and no other parameter uses it) | |
| `add_parameter_group` | `group`: a path nested with `/` (`Cabinet/Doors`); the parent groups it lacks are made too ([Parameter groups](#parameter-groups-mitcad2180)) | `group`: its path |
| `rename_parameter_group` | `group`, `new_group` (the whole new path) | `group`: the new path |
| `delete_parameter_group` | `group`: its parameters move to its parent group, its subgroups up a level | `moved`: the parameters that were in it |
| `set_parameter_group` | `names` (user parameters), `group` (`""`: out of their groups) | `group` |
| `set_parameter_group_properties` | `group`, any of `label`, `help`, `icon`, `collapsed`, `visible_when`, `published`, `order` ([Parameter forms](#typed-parameters-and-parameter-forms-mitcad2691)) | `group` |
| `order_parameter_group` | `group` (`""`: the top), `parameters` and/or `subgroups` in form order | `group` |
| `set_units` | `length`: the document's length unit (`mm`, `cm`, `m`, `in`, `ft`, …); `sketch_length_decimals` (optional): decimal places of sketch lengths by unit, 0 to 12 each ([Sketch length decimal places](#sketch-length-decimal-places-mitcad3401)) | `changed` |
| `group_features` | `features` (uids of a run of features next to each other in the timeline, in any order, none in a group yet), `name` (default the next free `Group<n>`) | `name` |
| `ungroup` | `name` | the features stay |
| `rename_group` | `name`, `new_name` | |
| `recompute` | `all` (default false): every feature evaluated again from the start, without cached or stored results ([Recompute All](#recompute-all-mitcad1982)) | `notices`: one information for each drawing of a design file written before mitcad#1293 whose views were pinned to the bodies shown (*Drawings in the design*), when there are any; with `all`, `changed` |
| `sketch.*` | see [Sketch commands](#sketch-commands) | |

- `delete_feature` refuses while other features refer to the feature
  (`Extrude1 is used by Fillet1; …`); with `"dependents": true` they go
  too (the `dependents` query lists them). A cut whose `cut_scope` only
  excludes the feature's component or body does not refer to it
  (mitcad#1236): the delete goes ahead, the cut stays, and an exclusion of
  a body the feature made is dropped with an `info` notice.
  A joint that goes as a dependent (one on a face, an edge, a frame or a
  joint origin of what goes) leaves what it placed where it is
  (mitcad#1820), as `build_remove` and `delete_occurrence` do
  (mitcad#1811): its sides keep their pose, a move of them on the
  timeline taken into account (`Document::held_placements`); only the
  joints to what goes are removed, and undo brings back the features,
  the joints and the occurrences' own placements. A free part of a
  flexible occurrence such a joint placed stays as that occurrence's own
  placement of it (mitcad#2017, [Flexible
  subassemblies](#flexible-subassemblies-mitcad1793)). A joint deleted by
  itself (its own `uid`) still lets what it placed go back where it was
  placed.

#### Commands > Timeline and parameters > Suppressing with the dependents

A suppressed feature leaves the features that use it active, and they
fail: a cut whose body no longer exists at that point of the timeline.
`{"cmd": "suppress_feature", "uid": "F2", "dependents": true}` suppresses
the feature and every active feature the `dependents` query lists for it
(those that refer to it, directly or through others), in one undo step,
`Suppress Extrude1 and the features that use it` (`Suppress Extrude1` when
none was active). Its result `suppressed` lists the features whose
suppression changed, in timeline order; an empty list changed nothing and
adds no undo step.

- A dependent whose suppression follows a condition (`expression`) is
  left to its condition; the feature's own condition is removed, as
  `suppress_feature` without `dependents` removes it.

- `dependents` is refused with `suppressed: false` and with `expression`:
  nothing records which features a suppression with the dependents took,
  so they are brought back one by one, or by Undo.

- Without `dependents` (or with `false`) the command does what it did
  before: only the feature changes, and the result is empty.

### Joints > Flexible subassemblies

- **Free parts** (mitcad#2016). In a flexible occurrence, an occurrence
  placed in its component that the component's joints, rigid groups and
  grounding do not place is free in the parent: a unit of its own there
  too (with what a rigid group of the component ties to it), which the
  parent's joints place alone. So a Gantry with a Carriage and two
  joiners and no joints of its own, made flexible, takes one rigid joint
  of the parent from each joiner to a rail carriage: each joiner moves
  onto its rail carriage, the Carriage stays where the Gantry places it,
  and a rigid group of the Carriage and a joiner moves the two together.
  With no joint of the parent on it, a free part stays where the
  component places it (or where a drag left it). Through the model API
  (`drag_occurrence`, `joint_drag`) such a part drags freely, for the
  flexible occurrence alone, as an occurrence with no joints in its parent
  component does (mitcad#2017); the application refuses both drags with a
  status message, as components move only through joints there
  (mitcad#150). The
  parent's `dof` lists the free parts (`names`, `under`, six motions each
  while nothing holds them), so loose parts show and can be tied by a
  rigid group or joints. A joint of the parent that works against an
  inner rigid group fails naming the group among the joints (`… and
  RigidGroup1 work against each other and cannot all hold`), the group's
  parts its places; one against an inner joint names both joints.
  The design file keeps it as the occurrence's `flexible` `free_parts`
  (true). A flexible occurrence saved before (0.63.0 and earlier) has
  none: a joint of the parent on a part its component's joints do not
  place moves the whole occurrence there, as it did, so such designs open
  with the same positions; made rigid and flexible again it has free
  parts. A drag (`drag_occurrence`) keeps where it leaves a free part as
  the flexible occurrence's own `placements` (`path` of uids from it
  through nested flexible occurrences to the part, and its `transform` in
  the component it is placed in, `linear` rows and `translation`), from which the
  joints solve as from an occurrence's own placement; the component's
  design and its other occurrences do not change. They follow the parts
  by uid (a part added, a component renamed, a linked design read again);
  one whose part is gone is left out without an error, and the design file
  no longer has it. A `move_occurrence` of the component that moves a free
  part moves it from there too, for the flexible occurrence as for the
  component's own placement of it (mitcad#2025): a kept placement is where
  the part is before those Moves, so the part follows a Move as it is
  edited and goes back to its kept placement when the Move is suppressed
  or deleted. When the joints of the parent that place a free part
  go with what they are joined to (`delete_occurrence`, `delete_feature`
  with `dependents`, `build_remove`), the part stays where they left it,
  kept the same way (mitcad#2017, `Document::held_free_parts`), as an
  occurrence of the parent keeps its pose then (mitcad#1811, mitcad#1820);
  undo brings the joints back and drops it. A joint deleted by itself lets
  the part go back, as it does for an occurrence of the parent: where a
  drag left it, else where its component places it.

## 3D sketches: `spatial_sketch` and `sketch3d`

| Command | Fields | Result |
|---|---|---|
| `sketch3d.create` | `support` (default `xy`; `xz`, `yz`, a construction plane `"F5"` or a planar face `{"face", "body"}`: the face's frame is stored in it as `placed`, see [A face sketch keeps its place when the face tilts](commands.md#a-face-sketch-keeps-its-place-when-the-face-tilts)), `name` (optional) | `uid`, `name` (`3DSketch1`) |
| `sketch3d.add_point` | `at` [x, y, z] (its coordinates may be expressions, mitcad#1912), `source` (optional: a source point the point is attached to, or a source curve or a face of a body it is put on; see "Linked references" and "Points on faces" below), `fixed` (default false: a Fix where it is) | `made` the point |
| `sketch3d.add_line` | `start`, `end` (point inputs: a new point's coordinates may be expressions, see [Point coordinates as expressions in 3D sketches](#point-coordinates-as-expressions-in-3d-sketches-mitcad1912)), `construction`, `axis` (`x`, `y` or `z`: the line stays along that frame axis) and `sense` (`positive`, the default, or `negative`: from start to end), `length` (a driving true length), `offsets` ([dx, dy, dz]: driving signed offsets from start to end, `null` leaves one free), `start_source`, `end_source` (attachments, as `add_point`'s `source`) | `made` the line, `start`, `end`; a new end starts where the axis and length or the offsets put it |
| `sketch3d.add_arc` | `mode`: `three_point` (`through` [x, y, z]: a position the arc passes, not stored), `center` (`center` point input, `normal` [x, y, z], or `normal_axis` alone for an axis's direction; a new end is placed on the arc's circle) or `tangent` (`from`: the line, arc or spline whose end `start` is; the arc continues it tangentially, in the plane of that tangent and `end`, with a `tangent` relation); `start`, `end` (point inputs), `construction`, `normal_axis` and `normal_sense` (`Keep Plane`: the normal along a frame axis), `radius`, `arc_length` (driving), `start_source`, `end_source` | `made` the arc, `center`, `start`, `end`; it runs counter-clockwise about its normal from start to end |
| `sketch3d.add_circle` | `center` (point input), `radius` (value), `normal` [x, y, z] or `normal_axis` (with `normal_sense`: kept along that axis), or `plane` (`xy`, `yz` or `zx`: bound to the plane square to that axis, mitcad#1550), `through` (existing points held on it), `dimension` (default true: a driving radius dimension; false: the radius is a plain number and only starts the solve), `diameter` (the dimension and `radius` a diameter), `construction` | `made` the circle |
| `sketch3d.add_spline` | `points` (point inputs), `degree` (left out: a cubic through the points, chord-length parameters; given: a B-spline by these control points, clamped uniform knots, weights 1), `closed` (fit points only: periodic through the first point), `ends` ([start, end] of an open fit-point spline: `natural`, the default, or `free`), `construction` | `made` the spline, `spline_points` its points in order; a fit-point spline's hidden control points are the solver's, not addressable |
| `sketch3d.add_constraint` | `constraint`: as in the definition without `id`: `coincident` (`a`, `b`: points), `fix` (`point`; `at` left out: where it is now), `attach` (`point`, `source`), `align` (`line`, `axis`, `sense`), `point_on` (`point`, `curve`: a line between its ends, an arc's full circle, a spline within its range), `midpoint` (`point`, `curve`: a line or an arc), `tangent` (`a`, `b`: curves, `at`: their shared point; `sense` left out: taken from the geometry and then kept), `equal` (two lines' lengths or two arcs' or circles' radii), `normal_align` (`curve`, `axis`, `sense`: an arc's or circle's free normal), `on_sketch_plane` (`points`: their elevation groups join the sketch's one On Sketch Plane relation), and `parallel`, `perpendicular`, `symmetric`, `concentric`, `curvature` and `on_plane` (see "3D relations and dimensions" below, mitcad#1661) | `made` the relation (the On Sketch Plane relation it joined); in-plane relations are a converted sketch's only and refused |
| `sketch3d.add_dimension` | `dimension`: as in the definition without `id` and `value`: `length` (`line`), `offset` (`a`, `b`: points, `axis`: the signed `b - a`), `radius`, `diameter`, `arc_length` (`curve`), `spline_length` (`curve`: driving or driven, mitcad#1661), `angle` (`a`, `b`: two lines, or a line and an arc or circle whose normal is the direction, or two normals; radians strictly between 0 and pi, a person's value in degrees; no intersection implied, mitcad#1661), `tangent_magnitude` (`curve`: an open spline, `end`: `start` or `end`; `abs(C'(t))` in its parameter, the stored tangent's length, mm; a fit-point spline's end must be free or held by a tangency or curvature continuity, mitcad#1661); `value` (default: what it measures now), `driven` (default false; a driven one takes no `value`; it gets a read-only reference parameter `d<n>` that the features after the sketch and the sketch's own driving dimensions may use, mitcad#1661) | `made` the dimension; a driving one's value is a parameter owned by the sketch, or the named parameter given |
| `sketch3d.set_dimension` | `dimension` (`k3`), `value` | a number or expression changes its own parameter, a parameter's name binds it to that parameter, `name = expression` renames its parameter and sets it; a value that uses the dimension's own parameter keeps that parameter as a user parameter, and its bare name only moves it there (result `user_parameters` and `notes`, as `sketch.set_dimension`'s; see [Values](commands.md#values)); a driven one becomes driving; undo step `Edit Dimension in 3DSketch1` |
| `sketch3d.set_driven` | `dimension`, `driven` (default true) | driven: it only measures, its parameter goes when nothing else uses it; driving: at its measured value |
| `sketch3d.set_construction` | `curves`, `construction` (default true) | |
| `sketch3d.fix` | `points`, `fixed` (default true) | Fix where each point is now; `fixed: false` (Unfix) removes the Fix only, an attachment stays (`removed`) |
| `sketch3d.detach` | `points` | removes each point's attachment, or its Point on Curve and Midpoint relations with reference curves (a reference curve nothing uses any more goes with them); the point stays where it is, free as far as the other relations allow (`removed`) |
| `sketch3d.release_from_plane` | `points` | their elevation groups (coincident points, a plane-bound curve's points) leave the On Sketch Plane relation, which goes when it is empty; `released`: the representatives taken out |
| `sketch3d.release_plane` | `curves` (plane-bound arcs and circles, as a converted sketch has them) | `Release Plane`: the normal starts along its axis and is free from then on |
| `sketch3d.remove` | `items` (`p3`, `c4`, `k5`), `dependents` (default false) | relations and dimensions, then curves (with their own relations; their points stay where another curve or relation uses them), then points; a point that a curve or relation not listed uses is refused naming them, unless `dependents`; a relation that only lists a point in a plane (`on_sketch_plane`, `on_plane`, a plane-bound shape's) is no use of it: the point leaves its list and the others stay (mitcad#1834) |
| `sketch3d.drag` | `points` [{`point`, `to` [x, y, z]}], `tangents` [{`curve` (an open fit-point spline), `end` (`start` or `end`), `to` [x, y, z]: the wanted end tangent C'(t), the spline's parameter running from 0 to 1}] (mitcad#1526: a tangent handle's drag, at an end that is free or held by a tangency; a natural end is refused), at least one of the two; `preview` (default false) | pulls the points and the end tangents toward the targets as far as the relations allow (soft goals: no relation is stored; a tangent reached is kept with the spline as its `tangents`), one undo step `Drag in 3DSketch1`; `preview`: only `points` (every point where it would go), `curves` (each curve's `geometry` as the query gives it, where the drag would take it) and `status`, nothing changes |

**Editing** in the application (mitcad#1526, app/COMMANDS.md "3D sketch
editing") sends these commands as an API client would: a relation or a
dimension added from the selection (`sketch3d.add_constraint`,
`sketch3d.add_dimension` without `value`: at what it measures; several
alignments merged into one step), `sketch3d.set_dimension` and
`sketch3d.set_driven` from the list, `sketch3d.remove` of a relation, a
dimension or the selection (`dependents` once the user takes them),
`sketch3d.fix`, `sketch3d.detach`, `sketch3d.attach` and
`sketch3d.replace_reference` with a source picked in the view, and
`sketch3d.drag` with `preview` while a point, a curve (its points by one
offset) or a tangent handle is dragged, without it on release. Tests:
`core/model-tests/api/src/sketch3d_tests.rs`
(`tangent_handles_curves_and_dimensions_are_edited`),
`core/model/src/spatial_sketch_tests.rs` (`a_dragged_tangent_handle_stays`)
and CLI `sketch3d_edit` (W2, W3 and W17 through the commands).
