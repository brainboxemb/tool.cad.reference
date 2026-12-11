{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_setups",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cam_setups.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cam_setups.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_setups` | | `setups`: each setup's fields (`visible` always) with `operations` (each with its `state`), `work` (`{origin, x, y, z}` in model coordinates, `stock_min`, `stock_max`, `bodies_top`, `safe_z` in work coordinates; or `{error}`), `effective_dialect` and, when the setup cannot be computed, its own `error` (its work's, or no machine while it has an operation to compute; mitcad#2891); `machines`: `[{id, name, controller, tools}]` |

## CAM: the sub-spindle's body, its moving zones and a Z-only control

- **An operation on the main spindle after the sub-spindle's** (its
  first not suppressed one): `cam_generate` refuses it (`state`
  `failed`, `error` "It is on the main spindle after the sub-spindle's
  operations: move it before them.") and computes the others;
  `cam_setups` and `cam_operations` give it a `problem` with the same
  words; `cam_post` and `cam_simulate` refuse the setup with it
  ("Turn Facing 3: It is on the main spindle after …").

Tests: `core/cam/src/turning/sub_body_tests.rs` (the data kept and
refused; where the sub-spindle is as each operation cuts; the lathe check
of its chuck, its housing and a moving zone where it holds the part and
of its chuck where it waits; the exact Fanuc program of a Z-only control,
read back; the mirrored operation), `core/model-tests/cam/src/sub_body_tests.rs`
(the api: the misplaced operation at Generate, in `cam_setups` and when
posted; a moving zone in Generate's findings and the simulation; the
back's hole's C turned round for a Z-only control),
`app/tests/cam_sub_order.cpp` and the UI test
`tools/ui-cam-mill-turn-sub-test.sh` with
`app.ui-windows-cam-mill-turn-sub` and `app.ui-macos-cam-mill-turn-sub`.

## CAM: Turning limits and the spun target

**The spun target.** A lathe setup's `lathe` takes `spun_target` (true;
left out when off). The turned profile is then the bodies spun about the
spindle axis: the outside at every Z as far from the axis as any body
reaches there at any spindle angle, the bore as near as any reaches
into it (within the bore's Z), so turning leaves every feature off the
section's plane (a boss, a flat, a lug) for the live tools. The stock
`around_bodies` is sized round the spun outside. The live tools'
operations read the bodies as they are; only the turning profile
(`work.turning.part` in `cam_setups`, the turning operations, the
simulation's target) changes.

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

**The query `cam_points_path`** `{setup, points}` (the rows as
`lathe.profiles` keeps them) gives the contour the rows make, as Points
Profile draws it while its panel is open: `{work, toolpath: {moves}}`, a
rapid to the first point, then lines and arcs with the corners, in work
coordinates; `{error}` with the row's refusal; the design unchanged.
`work` is the setup's frame as `cam_setups` gives it (its `error` while
the frame cannot be made: the rows are still checked).

## CAM: A lathe job without a model end to end

- **Refusals** in `cam_setups`' `work.error` (and each operation's error
  at Generate) say what to change:
  - no bar size (or only one of the two): "The setup has no bodies to
    turn: give the bar's diameter and length to turn points profiles
    without a model." (unchanged);
  - a bar no longer than its top margin: "The bar must be longer than
    the stock in front of its face: make Bar Length longer than Top
    Margin.";
  - the work zero at the part's back (`wcs.origin` `part_back`), which
    leaves no part: "With the work zero at the back of the part, a setup
    without bodies has no part to turn: put the work zero at the front of
    the part or of the stock.";
  - a stock body that does not reach past the work zero: "The stock body
    does not reach from the work zero towards the chuck: put the work
    zero at the front of the stock or on the stock body."

## CAM: each failed operation of a Generate marked

`cam_generate` keeps what it could not compute: an operation that fails
for its own reason (its tool not in the machine's tool library, nothing
to cut, a value it cannot use) is given by `cam_setups` and
`cam_operations` with `state` `failed` and its `error` in words, as long
as its inputs are what they were at that Generate (its fingerprint, see
**Out of date** in the CAM section). An edit or an undo that changes its
inputs leaves the failure behind (`out_of_date` or `not_generated`
again); one that brings them back brings it back, as Generate would fail
the same way. A later successful Generate clears it; Generate of one
setup changes only that setup's operations. Up to date and suppressed
operations keep their states. The failures are runtime state of the
open document (a side cache): not saved, not undone, not in the file.

A setup that cannot be computed at all, its work frame not found or no
machine while it has operations to compute, is the setup's `error` in
Generate's answer; its operations are listed failed with that reason
there but are not marked failed in `cam_setups` (the setup's `work`
gives a work frame's error, and the setup's own `error` either reason,
see "CAM: a setup without a machine gives its error (mitcad#2891)").

## CAM: a setup without a machine gives its error

`cam_setups` gives a setup that cannot
be computed at all its own `error`, the one `cam_generate` gives it: its
`work`'s error (the work frame or the stock not found, a lathe's bar too
short), or, on a setup with no machine while it has an operation that is
not suppressed, "Choose a machine for the setup: the tools are in its
tool library.". Its operations keep their own states (they are not
marked failed: the failure is the setup's). The error goes when a
machine is chosen, when every operation is suppressed or deleted, and
with the undo of the change that took the machine away; a setup with no
operations has none. The app's Browser marks the setup's row with it in
the error's color.

## Nest Parts

`nest_parts` works the layout out and keeps it as it is, one undo step
(`Nest Parts`):

- Each sheet has a milling setup named by the nest and the sheet's id
  (`Nest 1 S03`, `nest` `{nest, sheet}` in `cam_setups`): nested again, a
  sheet's setup that is there keeps its operations, a new one copies
  `template`'s machine, post settings and operations (none: a new
  setup's defaults), and the setups of sheets no longer there are
  deleted. A nest setup's bodies are the copies on its sheet where the
  layout places them and its stock is the sheet's box, as thick as the
  job (its own `bodies` and `stock` are not used). An operation's face,
  edges, sketch or point is picked on a part's source in the design; on
  the sheet it machines every copy of that source there, and adds
  nothing on a sheet without one, so that one operation suits every
  sheet. Generate, Simulate and Post Process work on the setup as on any
  other; its work zero is the stock's top corner at the lowest X and Y
  unless it is changed.

## CAM: setups, operations and machines

- **Eye** (`visible`, default true; the file writes it only when false):
  the setup's toolpaths drawn in the view, the Browser's eye, kept in the
  design. `cam_setup_edit` with `{"visible"}` alone is one undo step
  named as a body's eye (`Hide Setup 1`, `Show Setup 1`), checks nothing
  else and marks no toolpath out of date; `cam_setups` reports it on
  every setup.

| Command | Fields | Result |
|---|---|---|
| `cam_setup_add` | `setup`: `{name, bodies, stock, wcs, work_offset (1-6: G54-G59), safe_height, machine, dialect, post, probe_work_zero, placement, visible}`, each optional (`Setup <n>`, the design's only machine, 15 mm above the stock, shown) | `{"setup": id}`; undo `Add CAM Setup`. Refused: an unknown machine, a body not at the marker, a reference or value that does not resolve, an occurrence that is gone or missing (a component placed twice) |
| `cam_setup_edit` | `setup` (id or name), `changes` (the fields of `cam_setup_add`; `machine`, `dialect` and `placement` null to clear) | `{}`; undo `Edit CAM Setup`; `{"visible"}` alone: undo `Hide <setup>` / `Show <setup>`, none when unchanged. Refused: a `dialect` set to one MitCad does not write for ("MitCad does not write G-code for that controller."); one the design file had (another build's) stays through other changes and `cam_post` refuses it (mitcad#2531) |
| `cam_setup_delete` | `setup` | `{}`; with its operations; undo `Delete CAM Setup` |
| `cam_setup_move` | `setup`, `index` | `{}`; undo `Move CAM Setup` |
| `cam_operation_add` | `setup`, `operation` (`kind` and `tool` needed; the fields above), `index` (last when left out) | `{"operation": id}`; named `Pocket 2` and the like unless `name`; undo `Add CAM Operation`. Refused: a tool the setup's machine lacks, an input whose body or sketch is not at the marker, tabs on another than a contour, a ramp or helix on facing or drilling |
| `cam_operation_edit` | `operation`, `changes` (its fields; the optional values null to clear) | `{}`; undo `Edit CAM Operation`. `{"visible"}` alone is the operation's eye (S4b; default true, the file writes it only when false): its toolpath drawn in the view, one undo step named as a body's eye (`Hide Adaptive 1`, `Show Adaptive 1`), nothing checked and no toolpath out of date; a hidden operation still posts and simulates; `cam_setups` reports it when false |
| `cam_operation_delete` | `operation` | `{}`; undo `Delete CAM Operation` |
| `cam_operation_move` | `operation`, `index`, `setup` (another setup to move it into) | `{}`; undo `Move CAM Operation` |
| `cam_operation_duplicate` | `operation` | `{"operation": id}`: a copy right after it, named with the next free number, not generated yet; undo `Duplicate CAM Operation` ([its section](commands.md#cam-duplicate-an-operation-mitcad3019)) |
| `cam_machine_put` | `machine`: `{id, machine: {name, controller, travel, spindle, max_feed, rapid_feed, zones, tool_changer, park}, tools: {tools}}` | `{"machine": id}`; replaces the machine of its id; undo `Set CAM Machine`. Refused: a controller MitCad does not write for ("The machine Router has a controller MitCad does not write for."), a dialect of the other kind of machine ("The machine Router is a milling machine; Fanuc (turning) writes for lathes.", "The lathe Lathe needs a lathe controller; grbl writes for milling machines.", mitcad#2119), two tools of one number. A design file's machine whose controller MitCad does not write for (a design made in another build) is read and kept as it is: the design opens with its setups and toolpaths, and `cam_post` refuses in words (mitcad#2531) |
| `cam_machine_delete` | `machine` | `{}`; refused while a setup uses it; undo `Delete CAM Machine` |
| `cam_tool_put` | `machine`, `tool`: `{number (1-999), name, shape: {"kind": "flat" \| "ball" \| "bull" (corner_radius) \| "drill" (point_angle) \| "chamfer" (angle, tip_diameter) \| "engraver" (angle, tip_diameter) \| "spot_drill" (point_angle) \| "countersink" (angle, tip_diameter) \| "tapered" (taper_angle, tip, tip_diameter) \| "face_mill" (corner_radius) \| "slot_mill" (corner_radius) \| "dovetail_mill" (angle) \| "lollipop" \| "tap" (pitch, left_hand, forming, tap_drill) \| "thread_mill" (angle, pitch) \| "reamer" \| "counterbore" (pilot_diameter, pilot_length) \| "boring_head" (min_diameter, max_diameter) \| "probe" (see docs/cam.md "More milling kinds") \| "router" (profile, radius, angle, quirk, bearing, points: see "Router Edge and router bits")}, diameter, shank_diameter, flute_length (three diameters), length (stick-out: the flutes and 5 mm), flutes, holder, cutting: {spindle_rpm, feed, plunge_feed}, neck: {diameter, length}, tool_material ("hss" \| "cobalt" \| "carbide" \| "insert"), catalog: {vendor, part_number, notes}}`, lengths as values with units | `{"tool"}` as kept, in mm and degrees; replaces the tool of its number; undo `Set CAM Tool` |
| `cam_tool_delete` | `machine`, `number` | `{}`; undo `Delete CAM Tool` |
| `cam_generate` | `setup` (every setup when left out) | `{"setups": [{id, name, operations: [{id, name, state (up_to_date, failed, suppressed), cut_length (mm), duration (minutes), moves, error}], findings, spatial_checks_skipped, error}]}`; undo `Generate Toolpaths` when a fingerprint changed |
| `cam_generate` | `setup` (every setup when left out) | `{"setups": [{id, name, operations: [{id, name, state (up_to_date, failed, suppressed), cut_length (mm), duration (minutes), moves, error}], findings (the machine check's; then per operation whose rapids cut the uncut stock when it runs on its own, LK0: `{kind: alone, message, operation (index in the program), move, at}`), error (the setup's own: its work frame, or no machine)}]}`; undo `Generate Toolpaths` when a fingerprint changed; an operation's failure stays in `cam_setups` until its inputs change (mitcad#2841) |
| `cam_machine_from_library` | `library` (`user`, `project`), `id`, `project` (the project's folder), `as_id` | `{"machine": id}`: the library's machine with its tools copied into the design, with its `origin`; undo `Set CAM Machine` |
| `cam_machine_to_library` | `machine`, `library`, `project`, `as_id` | `{path, version}`: the design's machine written as the next version of its file; the copy names it as its `origin` (undo `Save CAM Machine`; the file stays) |

## CAM: turning on a lathe

- **A lathe setup:** the work Z is the spindle axis, `wcs.z` an axis or
  a cylindrical face (the design's Z through the middle of the bodies
  when left out), pointing away from the chuck; the work zero on the axis
  at the part's front (a stock point, `part_front`), the stock's front
  (`stock_front`: the part's front and the stock in front of it), the
  part's back (`part_back`), or the Z of `wcs.origin`'s point (a point,
  or a flat face or plane across the axis: "The face picked as the work
  zero must be flat across the spindle axis." otherwise); that place
  has the Z of `lathe.origin_z` (0 when left out: the work zero there;
  Z grows away from the chuck, so 5 puts the work zero 5 mm behind it
  and -50 puts it 50 mm in front of it); the profile, the stock (a bar
  or a stock body), the spun target, the toolpaths, the program and the
  checks are all in these work coordinates (mitcad#2761); `stock`
  `around_bodies` is a bar: `side` on the radius, `top` in front of the
  face, `bottom` behind the back; or a stock `body`. `lathe`
  `{"stock_bore" (a diameter: a tube or a drilled hole), "stock_diameter"
  and "stock_length" (with `around_bodies` only: a bar of
  that size, the diameter in place of `side`, the length from the stock's
  face, `top` in front of the part's face, towards the chuck in place of
  `bottom`; each margin when left out; a bar thinner than the part or
  shorter than the part and `top` is refused in words, a stock `body`
  keeps its own size), "change_diameter",
  "change_z" (the tool change position; 50 mm clear of the stock when
  left out), "origin_z" (the Z of the work zero's place), "program_number"
  (O1000), "chuck_gap" (how far the jaws are
  behind the stock's back, for the lathe check), "spun_target" (true: the
  turned profile is the bodies spun about the axis, [Turning limits and
  the spun target](commands.md#cam-turning-limits-and-the-spun-target-mitcad2629)),
  "reverse_z" (true: Z points the other way along the axis, the part
  turned from its other end; written only when set, [Reverse Z on a
  lathe setup](commands.md#reverse-z-on-a-lathe-setup-mitcad2763))}`,
  cleared by null.
  `lathe.profiles`: points profiles, and a setup without bodies turning
  its bar alone ([Points profiles for turning](commands.md#cam-points-profiles-for-turning-mitcad2766)).
  `cam_setups` gives such a setup `"turning": true` and its `work` with
  `turning` `{part, stock_back, change}`: the turned profile (outside and
  bore as chains `{x, z, bulge}`, x a radius) and the stock.
