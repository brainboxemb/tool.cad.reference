{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_toolpaths",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cam_toolpaths.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cam_toolpaths.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_toolpaths` | `setup`, `operations` (ids; all when left out) | `{setup, work, operations: [{id, name, state, toolpath: {moves: [{kind: rapid \| line \| arc, to, feed, center, ccw}]}, tool, spindle_rpm, cut_length, duration, bounds, error}], findings, spatial_checks_skipped}`: computed now, in work coordinates (`work` places them in the model); `findings` the machine check's (`{message, operation, at}`) when every operation computed |

## CAM: live tools on the sub-spindle

- **`cam_toolpaths`:** such an operation has `sub_spindle: true` and its
  `toolpath` on the part where it was (as the sub-spindle's turning);
  `live` keeps its side and path in the sub-spindle's coordinates.

- **The lathe check** (`cam_generate`'s and `cam_toolpaths`' `findings`
  with the setup's `placement`): the hand-over's jaws' face where it
  grips and where it pulls the part back to within the sub-spindle's
  `travel` ("The hand-over before Parting Off 1: the sub-spindle goes
  beyond its travel.") and the synchronized speed within both spindles'
  ("… the synchronized speed is outside what the spindles can do."); the
  sub-spindle's turning at its speeds ("Turn Facing 2: the spindle limit
  is above what the sub-spindle can do."), and the main spindle's
  part-off the hand-over grips before at both spindles' speeds
  (mitcad#2527); its operations' tools, turning
  and live, at their machine places where the sub-spindle holds the part
  (pulled back by the hand-over's `withdraw`) within the turret's travel,
  clear of the zones, of the main chuck and of the sub-spindle's
  ("Drill 1: the tool runs into the sub-spindle's chuck.": behind its
  jaws' face within its diameter); their places in `at` where the view
  draws them. A lathe without a sub-spindle: "Drill 1: the lathe has no
  sub-spindle to hold the part's back."

## CAM: the sub-spindle's body, its moving zones and a Z-only control

- **The lathe check** (`cam_generate`'s and `cam_toolpaths`' `findings`
  with the setup's `placement`): every operation's tool clear of the
  sub-spindle's chuck and housing and of its zones where the sub-spindle
  is as it cuts: where the hand-over left it for its own operations,
  gripping for the parting off it holds the part through, waiting for
  the main spindle's. "Drill 1: the tool runs into the sub-spindle's
  chuck.", "Drill 1: the tool runs into the sub-spindle's housing.",
  "Turn Facing 2: the tool runs into Sub guard, which moves with the
  sub-spindle."; their places in `at` where the view draws the moves.
  The findings come by operation, the hand-over's before its
  operation's own.

## Reverse Z on a lathe setup

The direction is decided where the setup's frame is built
(`Document::turn_frame`), before anything is derived from it, so:

- the turned profile, the paths, the program, the lathe check and the
  simulation all read that frame (`cam_setups`, `cam_toolpaths` and
  `cam_simulate` give the same `work`).

## Simulate's moves and readouts in `cam_toolpaths`

GitHub mitcad/Mitcad#1210: Simulate steps through the generated moves,
says the work offset, the tool tip, the spindle speed and the feed at the
slider's place, and estimates the run time. `cam_toolpaths` gives what
it reads beside the drawn moves; nothing else changes (Generate, the
program, Post Process…).

## CAM: setups, operations and machines

- **Milling machine check:** An assigned machine's spindle and feed
  limits are checked for computed programs. With the optional
  `placement` (`[x, y, z]`, the machine position of work zero in mm),
  the check also covers travel and keep-out zones. Both `cam_generate`
  and `cam_toolpaths` report `spatial_checks_skipped` for milling setups;
  it is true when an assigned milling machine has no setup placement.
  `wcs` places the work frame in the design.

Successful milling Contour and Drill entries in `cam_generate` and
`cam_toolpaths` include `resolved_bottom` (work Z in mm) and
`bottom_source` (`explicit`, `picked_floor`, `blind_hole`,
`stock_cutout` or `legacy_stock_bottom`). A legacy fallback also returns
`warnings` on that operation. Preview and posting use the same depth
calculation.

## CAM: turning on a lathe

- **`cam_generate`, `cam_toolpaths`:** as for milling, `"turning": true`;
  a toolpath's `toolpath.moves` lie in the section's plane in work
  coordinates (`[x, 0, z]`, x a radius, arcs as short lines, feeds per
  revolution) for the view, `turn_path` the moves as computed (`[x, z]`,
  arcs about `center` with `cw`, threading moves with their `lead`, and
  the `cycle` a post may write). The lathe check (`findings`, when the
  setup has its `placement`: its Z is the work zero's machine Z) finds
  the station not on the turret, a spindle speed or limit beyond the
  spindle, a feed (per revolution times the speed) beyond `max_feed`, the
  travel, the zones and the chuck.

## CAM: live tools on a lathe's C axis

- **`cam_generate`, `cam_toolpaths`:** a live operation's `toolpath`
  is in the setup's work coordinates (the diameter's moves wrapped round
  the axis, as short lines), `live` `{side, path}` the path as computed:
  `side` `{"kind": "face"}` or `{"kind": "diameter", "radius"}` (the
  cylinder it is unrolled on), `path` a milling toolpath (feeds per
  minute) in its frame: on the face the work coordinates, on the
  diameter `[length round the cylinder, work Z, distance from the axis]`.
  The lathe check (`findings`) also finds a lathe without the C axis and
  live tools, a live speed beyond the live spindle's and a feed beyond
  `max_feed`, with the travel, the zones and the chuck at each point's
  distance from the axis.

## CAM: the Y axis, the B head and the sub-spindle

- **The sub-spindle:** the setup's `lathe.hand_over` `{grip_z,
  withdraw, rpm, feed, work_offset}` (each its default when left out:
  10 mm from the part's face (at most half the part), 50 mm, 500 rpm,
  1000 mm/min, 2 for G55) hands the part over; a turning operation's
  `sub_spindle: true` turns the part's back after it (the part turned
  round about the work X at its back, the stock from where the main
  spindle's last parting off cut it). Live operations on the
  sub-spindle: "CAM: live tools on the sub-spindle" (mitcad#2375); a
  lathe without one refuses it ("The lathe has no sub-spindle to turn
  the part's back."). In `cam_toolpaths` such an operation has
  `sub_spindle: true` and its `toolpath` on the part where it was.

- **`cam_toolpaths`:** a plane's `live.side` is `{"kind": "plane", "c",
  "b"}`, its `path` in the plane's frame.
