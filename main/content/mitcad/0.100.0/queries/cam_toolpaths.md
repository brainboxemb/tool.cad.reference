{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_toolpaths",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_toolpaths.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_toolpaths.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Upstream example (not replay-verified)

```json
{
  "moves": false,
  "operations": [
    1,
    2
  ],
  "query": "cam_toolpaths",
  "setup": 1
}
```

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_toolpaths` | `setup`, `operations` (ids; all when left out), `moves` (`false`: each toolpath's number of moves in place of the list, no findings; true when left out) | `{setup, work, operations: [{id, name, state, toolpath: {moves: [{kind: rapid \| line \| arc, to, feed, center, ccw}]}, tool, spindle_rpm, cut_length, duration, bounds, work_offset, resolved_bottom, bottom_source, warnings, error}], findings, spatial_checks_skipped, checks_partial, spindle_nose}`: computed when asked, in work coordinates (`work` places them in the model); `findings` the machine check's (`{message, operation, at}`) of the operations that computed, with `checks_partial: true` when an operation failed or the program cannot be built ([the machine check](#cam-machines-and-the-machine-check)); with `"moves": false` each `toolpath` is `{moves: <their number>}`, a lathe operation has no `turn_path`, `source_moves`, `work_toolpath` or `live.path`, the checks do not run (no `findings`, no `checks_partial`), and everything else is as in the full answer; the readouts Simulate shows in [Simulate's readouts](#simulates-readouts) |

### CAM: an operation's fields > Automatic Bottom in milling

Successful milling Contour and Drill entries in `cam_generate` and
`cam_toolpaths` include `resolved_bottom` (work Z in mm) and
`bottom_source` (`explicit`, `picked_floor`, `blind_hole`, `stock_cutout`
or `legacy_stock_bottom`). The stock-bottom rule also returns `warnings`
on that operation. Preview and posting use the same depth calculation.

## CAM: 2D Chamfer

**Along a sloped edge chain.** A 2D Chamfer's `edges` inputs may chain
into an outline whose height varies along it (a wall's top edge up a
ramp): the chamfer mill runs beside it at every point at that point's
height, the chamfer as wide across the edge as asked (docs/cam.md
"Operations", "Along a sloped edge chain"). The operation's fields are
those of a level one, and `cam_generate`, `cam_toolpaths`,
`cam_simulate`, `cam_post` and `cam_contour_outlines` (the arrow at the
chain's height halfway along its longest segment) take it as they take a
level one.

### CAM: stock simulation > Simulate's readouts

Simulate steps through the generated moves, says the work offset, the
tool tip, the spindle speed and the feed at the slider's place, and
estimates the run time. `cam_toolpaths` gives what it reads beside the
drawn moves:

- **Every computed operation:** `work_offset`, 1 to 6 for G54 to G59: the
  setup's, on a lathe's sub-spindle (`sub_spindle: true`) the hand-over's
  (`lathe.hand_over.work_offset`, G55 by default), as the program writes
  them.

- **A lathe's operations:** `source_moves`, one number per drawn move
  (`toolpath.moves`): the index of the move it is part of in the
  operation's own moves (`turn_path.moves`, or a live tool's
  `live.path.moves`). The view draws a turning arc, and a live tool's arcs
  and moves round the diameter, as short lines; those lines share their
  move's index, so a drawn move's source move is one of
  `0..=source_moves.last()`, in order without a gap.
  `feed_per_revolution: true` on a turning operation (not a live tool's):
  its drawn moves' `feed` is per revolution (a thread's lead).

- **On the sub-spindle:** `work_toolpath` (`{moves}`), the drawn moves as
  the program has them in the sub-spindle's work coordinates, before they
  are turned round onto the part where it was (Y and Z turned round, Z at
  the part's back); one per drawn move, in the same order.

- **A milling setup:** the operation's `tool` has its `length` (the
  stick-out from the gauge line), and the answer has `spindle_nose`
  (`{diameter, length}`) when its machine's spindle has a nose diameter
  and length: the holder and spindle body above the tool as one cylinder,
  the same the machine check uses.

- **Run time:** Simulate's estimate is the sum of the operations'
  `duration` (minutes, the moves at their feeds and the machine's rapid
  rate), partial when an operation has an `error`.

### CAM: posts, machines and tool libraries > CAM: machines and the machine check

- **The milling machine check:** an assigned machine's spindle and feed
  limits are checked for computed programs. On a machine with a
  `max_feed_z` a move that goes up or down faster is a finding too, a
  ramp's or a helix's feed counted by its height over its length ("Contour 1:
  a move goes up or down faster than the machine's maximum Z feed."); in
  Simulate and Post Process it is a problem of the kind `feed`. The feeds are
  never changed for it. With the setup's optional
  `placement` (`[x, y, z]`, the machine position of work zero in mm), the
  check also covers the travel and the keep-out zones. `cam_generate` and
  `cam_toolpaths` report `spatial_checks_skipped` for milling setups: true
  when an assigned milling machine has no setup placement. The setup's
  `wcs` places the work frame in the design. An operation's own name leads
  the check's findings.

- **A failed operation:** the checks (in `cam_generate` the machine
  check, the run-alone check and the fixture check; in `cam_toolpaths` the
  machine check) run on the operations that computed, the failed one left
  out as a suppressed one is (a finding's `operation` is its index among
  the operations that computed; manual G-code after the failed one keeps
  its place), and the setup says `checks_partial: true`: `findings` cover
  that part of the program only, so no finding is no clean bill until
  every operation computes. A program that cannot be built for another
  reason (a pattern's refusal) gives `findings: []` with `checks_partial:
  true` too. A setup's own failure (its work frame, no machine) stays the
  setup's `error` without `checks_partial`; Post Process still refuses a
  program with a failed operation.

### CAM: turning on a lathe > Lathe toolpaths, programs and simulation

- **`cam_generate`, `cam_toolpaths`:** as for milling, with `"turning":
  true`. A toolpath's `toolpath.moves` lie in the section's plane in work
  coordinates (`[x, 0, z]`, x a radius, arcs as short lines, feeds per
  revolution) for the view; `turn_path` holds the moves as computed
  (`[x, z]`, arcs about `center` with `cw`, threading moves with their
  `lead`, a tapping's way in and way out with its `pitch`, and the `cycle` a post may write).

## CAM: Reverse Z on a lathe setup

The direction is decided where the setup's frame is built
(`Document::turn_frame`), before anything is derived from it, so:

- the turned profile, the paths, the program, the lathe check and the
  simulation all read that frame (`cam_setups`, `cam_toolpaths` and
  `cam_simulate` give the same `work`).

## CAM: live tools on a lathe's C axis

- **`cam_generate`, `cam_toolpaths`:** a live operation's `toolpath` is in
  the setup's work coordinates (the diameter's moves wrapped round the
  axis, as short lines); `live` `{side, path}` is the path as computed:
  `side` `{"kind": "face"}`, `{"kind": "diameter", "radius"}` (the
  cylinder it is unrolled on) or `{"kind": "plane", "c", "b"}`, `path` a
  milling toolpath (feeds per minute) in its frame: on the face the work
  coordinates, on the diameter `[length round the cylinder, work Z,
  distance from the axis]`, on a plane the plane's frame. The lathe check
  (`findings`) also finds a lathe without the C axis and live tools, a
  live speed beyond the live spindle's and a feed beyond `max_feed`, with
  the travel, the zones and the chuck at each point's distance from the
  axis.

## CAM: the Y axis and the B head on a lathe

- **`cam_toolpaths`:** a plane's `live.side` is `{"kind": "plane", "c",
  "b"}`, its `path` in the plane's frame.

### CAM: the sub-spindle > Handing the part over to the sub-spindle

- **A turning operation's `sub_spindle: true`** turns the part's back
  after it: the part turned round about the work X at its back, the stock
  from where the main spindle's last parting off cut it. In
  `cam_toolpaths` such an operation has `sub_spindle: true` and its
  `toolpath` on the part where it was. The sub-spindle's operations,
  turning and live, come after the main spindle's
  ([Main spindle after the
  sub-spindle](#main-spindle-after-the-sub-spindle)).

- **The lathe check** (`cam_generate`'s and `cam_toolpaths`' `findings`
  with the setup's `placement`): the hand-over's jaws' face where it grips
  and where it pulls the part back to within the sub-spindle's `travel`
  ("The hand-over before Parting Off 1: the sub-spindle goes beyond its
  travel.") and the synchronized speed within both spindles' ("… the
  synchronized speed is outside what the spindles can do."); the
  sub-spindle's turning at its speeds ("Turn Facing 2: the spindle limit
  is above what the sub-spindle can do."), and the main spindle's part-off
  the hand-over grips before at both spindles' speeds.

### CAM: the sub-spindle > Live tools on the sub-spindle

- **`cam_toolpaths`:** such an operation has `sub_spindle: true` and its
  `toolpath` on the part where it was (as the sub-spindle's turning);
  `live` keeps its side and path in the sub-spindle's coordinates.

## CAM: turret and zones in the lathe check

The lathe check (`findings` of `cam_generate` and `cam_toolpaths`, with
the setup's `placement`) checks the tool's points, and with a turret's
body the turret round them, against the machine. The design is
[docs/cam.md](../../../../docs/cam.md), "The zones and the turret drawn,
the turret against the main chuck and the fixed zones".

## CAM: Slot Feedrate

The ordinary cuts and the links at the cutting feed are slowed. Plunges, ramps,
helixes, a ramp down the contour and an explicit finish (the last of several
finishing passes, or any wall pass with a `finish_feedrate`) keep their feeds.
What counts as air is what is outside the setup's stock (a stock body's holes
too) and what the operation itself has cut: not what earlier operations
cut, nor another picked area of a Pocket. With a live tool on a lathe there is
material everywhere the operation has not cut. The path is the same, its lines
and arcs split where the feed changes; `cam_toolpaths`, `cam_timeline`,
`cam_simulate`, the durations and the program have the feeds.
