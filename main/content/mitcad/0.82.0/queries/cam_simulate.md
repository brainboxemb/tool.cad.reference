{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "cam_simulate",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/cam_simulate.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/cam_simulate.json)

CAM: stock simulation

## Native reference text

CAM: stock simulation

| Query | Fields | Result |
|---|---|---|
| `cam_simulate` | `setup`, `until` (`{operation (id), move (index in its toolpath)}`; the end when left out), `frames` (moves to take snapshots after, at most 1000), `resolution` (mm), `max_nodes`, `tolerance` (thicknesses up to it count as none; 0.01 mm), `result` (`heights`, the default, or `remaining`) | `{setup, work, grid: {origin, step, nx, ny, bottom, top}, until (the last move cut), rapid_cuts: [{message, operation, move, leg, depth, at}], removed (mm³), lowest}`; with `heights`: `initial` and `heights` (runs before and after), `frames: [{operation, move, runs}]` (each the changes since the snapshot before, the first since `initial`) and `part` (runs; with bodies); with bodies: `remaining: {tolerance, max, mean, volume, area, thickest: [{at, model, thickness}], gouge, gouges, beside, beside_volume, part_nodes, beside_nodes}` (the places in work coordinates and in the model, the thickest first, apart by the smallest tool's diameter). Refused while an operation fails |

## CAM: turning on a lathe

- **`cam_simulate`:** `{"turning": true, work, stock {z, inner, outer},
  left, left_at, gouges, rapid_cuts}`: the stock's section cut by the
  program (radii per Z, `resolution` apart, 0.05 mm), the most material
  left over the part, where tools cut into it and rapids that cut.

## CAM: live tools on a lathe's C axis

- **`cam_simulate`:** `live`: per side (the face; each cylinder of the
  diameter) `{side, operations (ids), grid, initial, heights, part
  (runs, as the milling simulation's), removed, rapid_cuts, remaining
  {tolerance, max, mean, volume, thickest, gouge, gouges}}`: the live
  operations cut out of the turned stock (as the turning before the
  first of them left it) seen from the face, or unrolled on the
  cylinder with heights the distance from the axis, compared with the
  setup's bodies seen the same way.

## CAM: the Y axis, the B head and the sub-spindle

- **`cam_simulate`:** `live` has a group per plane (`side` as above,
  its map the turned stock seen along the tool), and `solid` the whole
  program cut out of the bar in 3D: `{step, cubes, initial, volume,
  milled, left, gouge (mm³), gouges [{at, model}], rapid_cuts [{message,
  operation (id), at, model}], mesh {vertices (x, y, z in the design),
  triangles (three vertex indices each)}}`.

## CAM: live tools on the sub-spindle

- **`cam_simulate`:** `live` has groups of their own for the
  sub-spindle's live operations (`sub_spindle: true`): their maps of the
  stock as the sub-spindle holds it (the remnant the part-off leaves on
  the main spindle gone, in its coordinates), their places' `model` in
  the design where the part was; `solid` cuts them where their
  sub-spindle coordinates are, the remnant gone at the hand-over.

## CAM: the sub-spindle's body, its moving zones and a Z-only control

- **`cam_simulate`:** `sub_spindle_hits`, the same findings (`message`,
  `operation`, `at`); without the setup's `placement` those of the main
  spindle's operations are left out (where the sub-spindle waits is a
  machine Z).

- **An operation on the main spindle after the sub-spindle's** (its
  first not suppressed one): `cam_generate` refuses it (`state`
  `failed`, `error` "It is on the main spindle after the sub-spindle's
  operations: move it before them.") and computes the others;
  `cam_setups` and `cam_operations` give it a `problem` with the same
  words; `cam_post` and `cam_simulate` refuse the setup with it
  ("Turn Facing 3: It is on the main spindle after …").

## CAM: the sub-spindle drawn in Simulate, the turret's body against it, its own profile

- **The lathe check** and **`cam_simulate`'s `sub_spindle_hits`**: the
  profile as a third part ("Drill 1: the tool runs into the sub-spindle's
  body."); with a `turret_body`, at each of the tool's points the box
  against the chuck, the housing, the profile and the moving zones, one
  finding per operation and part after the tool's: "Turn Facing 2: the
  turret runs into the sub-spindle's chuck.", "… the turret runs into the
  sub-spindle's housing.", "… the turret runs into the sub-spindle's
  body.", "Turn Facing 2: the turret runs into Sub guard, which moves
  with the sub-spindle."; `at` the tool's place where the view draws it.

- **`cam_simulate`'s `sub_spindle`** (null on a lathe without a
  sub-spindle or without a body to draw): `outline`, its parts as the
  view draws them, each a list of `[behind, radius]` points along the
  spindle axis behind its jaws' face (the chuck, the housing, the
  profile; a part without end as long as its diameter, at least 20 mm),
  and `operations`, per program operation `{id, face}`: the work Z of its
  jaws' face on the part where the view draws the operation (for the
  sub-spindle's operations where the part was before the hand-over pulled
  it back, at the grip; for the parting off at the grip; for the main
  spindle's where it waits), `face` null where that is not known
  (without the setup's `placement`).

Tests: `core/cam/src/turning/sub_turret_tests.rs` (the data kept and
refused; the profile's body; the outline and where it is drawn; the
turret's body against the chuck and a moving zone; a nose of the
profile), `core/model-tests/cam/src/sub_turret_tests.rs` (the api: kept
and refused; `cam_simulate`'s `sub_spindle` moving through the hand-over;
the turret's finding at Generate and in the simulation),
`app/tests/cam_sub_drawn.cpp` and the UI test
`tools/ui-cam-mill-turn-sub-test.sh` with
`app.ui-windows-cam-mill-turn-sub` and `app.ui-macos-cam-mill-turn-sub`.

## CAM: the zones and the turret drawn in Simulate, the turret against the main chuck and the fixed zones

- **`cam_simulate`** of a lathe setup gives besides `sub_spindle`:
  `turret_hits`, the turret's findings above (empty without the setup's
  `placement`); `zones`, per program operation `{id, zones: [{name,
  moving, min, max}, …]}`, the zones as the view draws them while it cuts
  (work coordinates where the view draws the operation: the fixed zones
  with the setup's `placement` only, those moving with the sub-spindle
  where it is; Y the machine's on a lathe with a Y axis, else 0); and
  `turret`, per program operation with a turret's body `{id, x, z,
  x_axis}`: the box from the tool's point, X along `x_axis` (the
  machine's X in the work X and Y; null: away from the spindle axis
  through the tool's point, for a live tool on the face or the diameter),
  Z along the work Z.

Tests: `core/cam/src/turning/turret_tests.rs` (the bodies of single
stations kept and refused; the turret's body against the main chuck and
a fixed zone; the zones' Y, fixed and moving; the zones and the turret as
drawn), `core/model-tests/cam/src/turret_tests.rs` (the api: kept and
refused; the hits in Generate and `cam_simulate`; `zones` and `turret`),
`app/tests/cam_machine_drawn.cpp` and the UI test
`tools/ui-cam-mill-turn-sub-test.sh` with
`app.ui-windows-cam-mill-turn-sub` and `app.ui-macos-cam-mill-turn-sub`.

## CAM: manual G-code in a lathe setup

- **`cam_simulate`** and the lathe check do not see the blocks' moves.

## CAM: Turn Finishing into undercuts

The finish takes the undercut in one pass, so with `"tool"` and `"free"`
the depth it goes under the bridged contour (radius, measured along X at
every point of the contour, between the vertices of an arc too) must not
pass the insert's depth of cut (the tool's `flute_length`), unless a
roughing before it leaves less there (mitcad#2549). The
operation fails with the depths in words, "The undercut is 2 mm deep
(radius), 1 mm deeper than the insert's depth of cut (1 mm): rough it
first with a Turn Roughing that plunges, finish it with Don't plunge, or
with an insert that cuts that deep.", the deepest
point of the contour as its place (a point, painted on hover), and the
detail for agents with where it is: "The undercut at Z -12 is 2 mm deep
(radius), 1 mm deeper than the insert's depth of cut (1 mm)." (work Z;
in the raw `error`'s placed tail). A plunging finish is a G70 only where its contour is the
roughing's (a part without an undercut); otherwise `cam_post` writes it
move by move. `cam_simulate` draws a turning tool's or boring bar's
trailing edge rising at its back angle behind the nose, so a wall
steeper than the tool can follow shows as a gouge; a tool without one
keeps the flat edge behind the nose.

## Reverse Z on a lathe setup

The direction is decided where the setup's frame is built
(`Document::turn_frame`), before anything is derived from it, so:

- the turned profile, the paths, the program, the lathe check and the
  simulation all read that frame (`cam_setups`, `cam_toolpaths` and
  `cam_simulate` give the same `work`).

## CAM: Points profiles for turning

**A setup without bodies** (none picked and none in the design) turns
its bar alone, everything given explicitly: the spindle axis (`wcs.z`,
an axis; the design's Z when left out), the work zero on it
(`wcs.origin` a point; else where the axis passes the design's origin,
or the axis's own point), and the bar: `stock` `around_bodies` with
`lathe.stock_diameter` and `stock_length` (its face `top` in front of
the work zero), or a stock `body`; `stock_bore` makes it a tube. The
turned part is the bar from the work zero towards the chuck: Turn Facing
cuts what is in front of the zero; roughings and finishes need a points
profile ("The setup has no bodies to turn: choose a points profile as
the operation's geometry."). Without the bar's size `cam_setups` gives
the setup's `work` the error "The setup has no bodies to turn: give the
bar's diameter and length to turn points profiles without a model.". A
bar that does not reach past the work zero is refused saying what to
change ([A lathe job without a model end to
end](#cam-a-lathe-job-without-a-model-end-to-end-mitcad2816)), and so is
the sub-spindle's hand-over ("The sub-spindle takes a part over only in
a setup with bodies to turn."). `cam_simulate` compares the turned stock
with the profile of the last finish of each side on the main spindle
(else of the last roughing).

## CAM: Rest Machining from earlier operations

Rest machining (`{"type": "rest"}`) can work from what earlier operations
actually cut instead of what a bigger tool could reach (mitcad#2821,
GitHub mitcad/Mitcad#883; docs/cam.md, "Rest clean-up"). The kind's
`source`:

- **The cut:** those operations' toolpaths, computed as `cam_generate`
  computes them, are cut into the setup's stock on the stock simulation's
  height map (`cam_simulate`'s, an eighth of the smallest tool's
  diameter, this one's too); the rest cuts its pocket loops at each level
  only where its tool meets material left above the level within its
  areas (more than 0.01 mm). Its areas, depths and stock to leave stay its
  own. Nothing left: no moves.

## CAM: A lathe job without a model end to end

The setup without bodies of [Points profiles for
turning](#cam-points-profiles-for-turning-mitcad2766) carries a whole job
on an empty design (GitHub mitcad/Mitcad#853): `cam_setup_add` with
`stock` `{"kind": "around_bodies", "top": 1}` and `lathe`
`{"stock_diameter": 30, "stock_length": 60, "profiles": [...]}`, then
Turn Facing, and Turn Roughing and Turn Finishing with `turning.profile`;
`cam_generate`, `cam_post` and `cam_simulate` as for a modeled part.
