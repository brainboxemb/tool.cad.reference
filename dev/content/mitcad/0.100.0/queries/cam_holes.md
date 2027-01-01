{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_holes",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_holes.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_holes.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Upstream example (not replay-verified)

```json
{
  "query": "cam_holes",
  "setup": 1
}
```

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_holes` | `setup` (a milling setup), `operation` (a drilling edited), `changes` (its fields as `cam_operation_edit` takes them; a new one's with `kind` and `tool`), `tool_search` (`{smaller, larger, skip}`: the drill for the holes) | `{holes, groups}`, with a drilling also `drilled`, with `tool_search` also `tool`; the design unchanged. Refused on a lathe setup ([the holes of a setup's bodies](#the-holes-of-a-setups-bodies)) |

## The thread of a body scaled after it

A thread of a thread feature or a tapped hole goes with its body through a
`move`, an `align`, a transfer to another component and a `scale` after
it. Its size there is one for the `threads` query, `cam_holes`,
the callouts, the parts placed in the hole and the bolts of a simulation:

- **Its size** goes by the scale across its axis, all scales since the thread
  taken together. At most 5 % smaller or larger, the thread keeps the size it
  was given: a body scaled by 1.02 for a material that shrinks still has its
  M6. By any other scale it has the size a pattern's copy scaled so has: the
  size of its series at or below its major diameter times the scale (an M6
  at 1.5 times is an M9x1.25, at 1.25 times an M7x1), a custom thread its
  major diameter times the scale at its pitch.

- **Its length**, its offset and its `depth` go by the scale along its axis.

- **No thread** is listed on a face that a scale left not round, nor where
  the series has no size that small.

- `radius`, `start` and `end` are those of the body as it is. The geometry of
  a modelled thread is scaled with the body, its pitch too, and is not cut
  again at the new size.

- A joined body's threads have the scales of the body they were on before
  the join and those of the joined one after it. The `threads` query lists
  them on the joined body, callouts on it give them, and a screw whose shank
  was threaded before it was joined to its head is known by its thread; a
  body that a threaded one was only cut out of has none of them. The thread
  of a thread feature or a tapped hole is listed on the body that its own was
  joined to, or on each piece of a split one that has some of it: as long as
  what the join left of its face, a part of the face where it was, measured
  from the ends the face had before. So it is on the body that another was
  joined to, and on a copy of the face whose body, or the original's before
  it was copied, was joined. A straight cosmetic thread on a part of its
  face stays in place, too, where another feature, such as an `extrude`,
  closed or cut off the end of the face it is measured from: it loses what is
  gone of the face. The copy of a thread with an undercut there starts past
  the undercut, as the original does. A cosmetic tapering thread, over its whole face or a part of it, is
  as long as what a `combine`, an `extrude` or another feature left of its
  cone, at its place, and so is a copy of it, whatever became of the
  original's. Where the end it starts at is gone, `start_major_diameter` and
  `start_minor_diameter` are its diameters where it starts now, and
  `gauge_length` counts from there; it is 0, with the major diameter there as
  `gauge_major_diameter`, where the gauge plane is gone too. A copy has what
  its pattern scaled it by and, besides, what the bodies were scaled by; a
  pattern of features builds its copies again, so a scale before it does not
  count for them.

- A part placed with its options has no results to read: its threads go by
  its `scale` features of the same factor every way, and have no known size
  after an uneven one.

### CAM: Drill and holes > The holes of a setup's bodies

`cam_holes` lists the holes and bosses of a milling setup's bodies whose
axes lie along the setup's Z (within 0.1°), in work coordinates, the
design unchanged; a lathe setup is refused.

Tests: `core/model-tests/cam/src/holes_h1a_tests.rs` (a plate with
through holes, a counterbore, a drill point, a half hole at the edge, a
cross hole along X left out, a boss; a floor or a break-out; a setup from
below; a wall in two pieces; a component placed twice; refusals),
`holes_h1c_tests.rs` (a Hole feature tapped M6x1 - 6H at two places beside
a plain one: feature, thread, groups apart; a left-handed thread along
part of the wall), `taper_holes_7229_tests.rs` and
`tools/cli/tests/cam_taper_pipe_holes.json` (1/2-14 NPT holes in plates
thicker and thinner than the taper, a blind and a countersunk one),
`modelled_thread_part_7239_tests.rs` and
`cli.cam_part_thread_holes` (modelled threads along a part of the wall: the
whole hole in `cam_holes`, in Make Hole Operations, in a Helical Bore and
in a Thread Milling), `threaded_bores_7246_tests.rs` and
`cli.cam_threaded_bores` (cosmetic tapering threads, copies of threaded
holes, later cuts over a bore whose thread took the whole wall),
`threaded_walls_7247_tests.rs` and `cli.cam_thread_feature_holes` (holes
with a Thread feature and their copies, smaller copies with their own
size's thread, moved and derived bodies),
`scaled_threaded_bores_7248_tests.rs` and `cli.cam_scaled_thread_holes`
(bodies scaled after the thread, evenly and more along the holes than
across them, there with cylinders kept and with spline walls),
`joined_threaded_bores_7251_tests.rs` and
`cli.cam_joined_thread_holes` (bodies joined to another after the thread,
moved and scaled before and after it, a copy and a body of another component
joined, a hole through both and one the other body fills at its end).

### CAM: Drill and holes > Hole Selection on Drill

A drilling's `kind` takes `holes` (left out: the picks alone): `{mode,
min, max, same_depth, same_top, partial}`. The holes it finds in the
setup's bodies (`cam_holes`) are drilled after the picked ones, found
again whenever the model changes (a new hole of the rule makes the
drilling out of date; Generate drills it).

- A hole is added only when it is `open` (no material over its top from
  the setup's side); never a boss. Each added hole is a `point` input on
  its drilled wall (its smallest step) with its placement's occurrence, so
  Auto Bottom from a blind wall works as for a picked hole (also of a wall
  its thread took, or left a piece of: the floor `cam_holes` finds for it);
  a drilling has one Bottom, so holes of different depths need Bottom set
  or Only Same Hole Depth.

- With a Bottom given, a found blind hole that the drill's tip would go
  deeper than (the Bottom, lowered by the point and Break-Through Depth
  with Drill Tip Through Bottom) is refused, at Generate and in
  `cam_holes`' `drilled`: "Hole Selection found a hole 6 mm deep: the
  drilling's Bottom goes deeper. ...", with the hole as its place (a point
  in the model) and its work X and Y in the detail. A drill-pointed hole lets
  the tip go past its wall by the drill's point length. Picked holes are
  not checked.

### CAM: Drill and holes > Make Hole Operations

`cam_hole_plan` gives Make Hole Operations' plan for a milling setup,
ready for `cam_operation_add`; nothing is changed:

- `rows`: the setup's holes in groups (as `cam_holes`' `groups`) within
  `min` and `max`, each `{group, count, holes, diameter, drill_diameter,
  thread, depth, end, top, steps, tool, ticked, number, reason, note,
  bore, operation}`:
  `drill_diameter` the diameter its drill is chosen for (a tapped group's
  tap drill, 17.473 for 1/2-14 NPT, as the `thread_sizes` query's
  `tap_drill`), `tool` the drill the rule of `cam_holes`' `tool_search`
  picks for it, `number` the machine's tool number when the
  tool is the setup's or the machine's (or the one chosen in `tools`),
  `ticked` false for a group in `skip_groups` or with a `reason` it is not
  drilled here ("Partial holes (cut open at an edge): not drilled here.",
  "Not open from this setup's side.", "No drill this large (the largest
  searched is Ø…): use a Pocket or a Helical Bore."), `bore` the end mill
  at hand that bores the group and `operation` `helical_bore` when it is
  planned so ([Helical Bore in Make Hole
  Operations](#helical-bore-in-make-hole-operations)), `note` for a tapped group
  ("…: tap drill only, tapping later.") or a stepped one ("Stepped
  (counterbore Ø…): drilled only, the counterbore later.").

## The threads CAM reads from the design

CAM takes the threads of a setup's bodies from the resolver of the
`interference` and `threads` queries, by body and face: a Hole
feature's or a Thread feature's, cosmetic or modelled, of this design, of a
linked one or of a library part, on the copies patterns and mirrors made and
on machined occurrences. On a copy at another size it is the size of the
thread's series that suits the copy. They are read once for each revision of
the design. That resolver takes a modelled thread of this design along with
its wall's history: the moves, scales and joins of the bodies it was on
since, so Threading and Thread Milling take it from a picked face there too.
It leaves out the modelled threads of a pattern's copies at another size and
of faces that a pattern put a Thread feature on by their places; `cam_holes`
reads those by the wall's name (`Document::wall_threads`).

- `cam_holes`: a hole's or a boss's `thread` is the one on its drilled wall
  (a boss's largest). Another step's is in that step, `steps[].thread`, the
  same fields. A copy whose original has a thread and that has none itself
  tells why in `thread_problem`, in words.
