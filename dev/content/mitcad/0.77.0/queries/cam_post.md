{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "cam_post",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/cam_post.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/cam_post.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_post` | `setup`, `dialect`, `units` (`millimetres`, `inches`) | `{text, extension, dialect, label, units}`: the setup's G-code, starting (after a tape mark) with four comment lines saying that MitCad CAM is highly experimental and the code is to be checked in a simulator and run with care before cutting, written even when comments are off. Refused while an operation fails or the setup has no machine, or when MitCad does not write for the dialect (the setup's, else its machine's controller): "MitCad does not write G-code for that controller." ("lathe G-code" on a lathe) |

## CAM: setups, operations and machines

| Command | Fields | Result |
|---|---|---|
| `cam_setup_add` | `setup`: `{name, bodies, stock, wcs, work_offset (1-6: G54-G59), safe_height, machine, dialect, post, probe_work_zero, placement, visible}`, each optional (`Setup <n>`, the design's only machine, 15 mm above the stock, shown) | `{"setup": id}`; undo `Add CAM Setup`. Refused: an unknown machine, a body not at the marker, a reference or value that does not resolve, an occurrence that is gone or missing (a component placed twice) |
| `cam_setup_edit` | `setup` (id or name), `changes` (the fields of `cam_setup_add`; `machine`, `dialect` and `placement` null to clear) | `{}`; undo `Edit CAM Setup`; `{"visible"}` alone: undo `Hide <setup>` / `Show <setup>`, none when unchanged. Refused: a `dialect` set to one MitCad does not write for ("MitCad does not write G-code for that controller."); one the design file had (another build's) stays through other changes and `cam_post` refuses it (mitcad#2531) |
| `cam_setup_delete` | `setup` | `{}`; with its operations; undo `Delete CAM Setup` |
| `cam_setup_move` | `setup`, `index` | `{}`; undo `Move CAM Setup` |
| `cam_operation_add` | `setup`, `operation` (`kind` and `tool` needed; the fields above), `index` (last when left out) | `{"operation": id}`; named `Pocket 2` and the like unless `name`; undo `Add CAM Operation`. Refused: a tool the setup's machine lacks, an input whose body or sketch is not at the marker, tabs on another than a contour, a ramp or helix on facing or drilling |
| `cam_operation_edit` | `operation`, `changes` (its fields; the optional values null to clear) | `{}`; undo `Edit CAM Operation` |
| `cam_operation_delete` | `operation` | `{}`; undo `Delete CAM Operation` |
| `cam_operation_move` | `operation`, `index`, `setup` (another setup to move it into) | `{}`; undo `Move CAM Operation` |
| `cam_machine_put` | `machine`: `{id, machine: {name, controller, travel, spindle, max_feed, rapid_feed, zones, tool_changer, park}, tools: {tools}}` | `{"machine": id}`; replaces the machine of its id; undo `Set CAM Machine`. Refused: a controller MitCad does not write for ("The machine Router has a controller MitCad does not write for."), a dialect of the other kind of machine ("The machine Router is a milling machine; Fanuc (turning) writes for lathes.", "The lathe Lathe needs a lathe controller; grbl writes for milling machines.", mitcad#2119), two tools of one number. A design file's machine whose controller MitCad does not write for (a design made in another build) is read and kept as it is: the design opens with its setups and toolpaths, and `cam_post` refuses in words (mitcad#2531) |
| `cam_machine_delete` | `machine` | `{}`; refused while a setup uses it; undo `Delete CAM Machine` |
| `cam_tool_put` | `machine`, `tool`: `{number (1-999), name, shape: {"kind": "flat" \| "ball" \| "bull" (corner_radius) \| "drill" (point_angle) \| "chamfer" (angle, tip_diameter) \| "engraver" (angle, tip_diameter)}, diameter, shank_diameter, flute_length (three diameters), length (stick-out: the flutes and 5 mm), flutes, holder, cutting: {spindle_rpm, feed, plunge_feed}}`, lengths as values with units | `{"tool"}` as kept, in mm and degrees; replaces the tool of its number; undo `Set CAM Tool` |
| `cam_tool_delete` | `machine`, `number` | `{}`; undo `Delete CAM Tool` |
| `cam_generate` | `setup` (every setup when left out) | `{"setups": [{id, name, operations: [{id, name, state (up_to_date, failed, suppressed), cut_length (mm), duration (minutes), moves, error}], findings, error}]}`; undo `Generate Toolpaths` when a fingerprint changed |
| `cam_machine_from_library` | `library` (`user`, `project`), `id`, `project` (the project's folder), `as_id` | `{"machine": id}`: the library's machine with its tools copied into the design, with its `origin`; undo `Set CAM Machine` |
| `cam_machine_to_library` | `machine`, `library`, `project`, `as_id` | `{path, version}`: the design's machine written as the next version of its file; the copy names it as its `origin` (undo `Save CAM Machine`; the file stays) |

## CAM: turning on a lathe

- **`cam_post`:** the program in the lathe's dialect (Fanuc: `%`, the
  program number, X as a diameter, G99 feeds per revolution, G50/G96/G97,
  G71/G70 and the two-block G76 when `post.canned_cycles`, else G1, G2,
  G3 and G32), read back by the program check before it is given, with
  its `cycles` (`[["G71", line], ...]`). A program the check refuses is
  refused in words ("The written program does not read back as meant:
  ...").

## CAM: live tools on a lathe's C axis

- **`cam_post`:** before the first live operation the main spindle stops
  (M5), the C axis is switched on (`c_axis_on`), feeds go per minute
  (G98) and the live tool starts (`live_cw`); a drilling (cuts only
  along the tool) is written with the C axis indexed (`G0 X C` on the
  face, `G0 Z C` on the diameter, C in degrees) and clamped for each
  hole, or as `G83` (face) and `G87` (diameter) with `R` the retract's
  distance from the clearance and `Q` the peck in micrometres, ended by
  `G80`, when `post.canned_cycles`; any other path on the face in polar
  interpolation (`G17`, `G12.1` … `G13.1`, `G18`: X a diameter, C the
  length across, arcs with I and J), on the diameter in cylindrical
  interpolation (`G19`, `G7.1 C<radius>` … `G7.1 C0.`, `G18`: Z and C in
  degrees, arcs with R), their rapids as G1 at the machine's fastest
  feed (G0 is not taken there). Before the next turning operation and at
  the end: `live_stop`, `c_axis_off`, G99. The program check reads all
  of it back (`live_moves`: `{line, mode, motion, x, c, z, feed}`) and
  refuses a G0 or a tool change in interpolation, a cut at feeds per
  revolution while the main spindle stands (or per minute while it
  turns), a program that ends in interpolation.

## CAM: the Y axis, the B head and the sub-spindle

- **`cam_post`:** a plane: `G0 C` with `c_clamp`, then `G17` (B 0: X a
  diameter, Y, Z; arcs with I and J) or `G19` (B 90: Y, Z, X the depth
  as a diameter; arcs with J and K) with G0 to G3, `G18` after; a tilted
  plane: `b_unclamp`, `G68.2 X0. Y0. Z0. I90. J<b> K-90.`, `G53.1`,
  `b_clamp`, X, Y and Z in its frame, `G69`, `G18`; a tool in the head
  elsewhere first `G0 B` between the clamp codes. Drilling with
  `canned_cycles`: `G83 X Y Z R (Q) F` (`G87 Z Y X …` across). The
  hand-over: the turret at its change position, `G97 S<rpm> M3`,
  `sync_on`, `sub_chuck_open`, `G0 A<grip + withdraw>`, `G98`, `G1
  A<grip> F`, `G99`, `sub_chuck_close`, the parting off, then
  (`main_chuck_open` without one) `G0 A<grip + withdraw>`, `sync_off`,
  `M5`, `sub_stop`, `G55`; the sub-spindle's operations start their
  spindle with `sub_cw` (`G96 S… M203`) and stop it with `sub_stop`. The
  program check reads them back (`live_moves` of `mode` `plane` with `y`,
  or `tilted`) and refuses a Y move while the main spindle turns, `G68.2`
  without its six words, `G53.1` without it, a tool change or the end in
  it, a cut from an unknown place, the sub-spindle's or the head's axis
  in a block with the tool's.

## CAM: live tools on the sub-spindle

- **`cam_post`:** before its first live operation the sub-spindle stops
  (`sub_stop`), its C axis goes on (`sub_c_axis_on`), feeds go per minute
  (`G98`) and the live tool starts; every side is written as on the main
  spindle (indexed and clamped with `sub_c_clamp` and `sub_c_unclamp`,
  `G83`/`G87`, polar and cylindrical interpolation, planes with `G17`,
  `G19`, `G68.2`), in the sub-spindle's work offset; before the next
  turning operation and at the end `live_stop`, `sub_c_axis_off`, `G99`.
  The program check reads it back with the lathe's own codes: their
  `sub_stop` stops the spindle that holds the part, as `M5` does.

## CAM: the sub-spindle's body, its moving zones and a Z-only control

- **`cam_post`** with `sub_mirror_z_only`: the live tools on the
  sub-spindle are written in the control's senses: their Y and C turned
  round (the C axis indexed or clamped at the angle turned round, polar
  and cylindrical interpolation's C, the planes' Y and C, the drilling
  cycles' places), their arcs across Y the other way (G2 for G3); the
  turning, X and Z and the hand-over as they are.

- **An operation on the main spindle after the sub-spindle's** (its
  first not suppressed one): `cam_generate` refuses it (`state`
  `failed`, `error` "It is on the main spindle after the sub-spindle's
  operations: move it before them.") and computes the others;
  `cam_setups` and `cam_operations` give it a `problem` with the same
  words; `cam_post` and `cam_simulate` refuse the setup with it
  ("Turn Facing 3: It is on the main spindle after …").

## CAM: LinuxCNC on a lathe

A lathe's `controller` may be `linuxcnc_turning` ("LinuxCNC (turning)",
`.ngc`; GitHub mitcad/Mitcad#669), listed by `cam_dialects` with
`"lathe": true` after `fanuc_turning`; a setup's `dialect` and
`cam_post`'s `dialect` take it too. The milling dialect `linuxcnc` still
does not post a lathe setup ("MitCad does not write lathe G-code for that
controller."), and `linuxcnc_turning` on a mill is refused as a turning
dialect ("The machine Router is a milling machine; LinuxCNC (turning)
writes for lathes.").

- **`cam_post`:** every operation longhand, also with
  `post.canned_cycles` (the program says so in a comment): `%`, no
  program number, `G21 G18 G7 G90 G91.1 G40 G80 G95` (diameter mode,
  feeds per revolution), `G64 P` with `post.arc_tolerance`, the work
  offset; per tool change the change position's rapid and `T<station> M6
  G43` (`G43 H<offset>` for a tool with an offset number of its own;
  `T<station> M6` alone with `post.tool_length_offset` false, for an M6
  remapped to apply the offset); the spindle `G96 D<limit> S<m/min> M3`
  (ft/min in inches) or `G97 S<rpm> M3`, started again after each change
  (M6 stops it there); coolant `M8`, mist `M7`, `M9`; G0 to G3 (X a
  diameter, I a radius); threads as `G33 Z K` passes, K the lead along
  the move in every block; `M2` and `%` at the end. Read back as LinuxCNC
  reads it before it is given (`cycles` empty).

## CAM: manual G-code in a lathe setup

- **`cam_post`:** each block after its operation (blocks after one
  operation in their order), the last ones before the program's end:
  before it the coolant off, the live tool and the C axis off, the rapid
  to the tool change position, the spindle stopped; its lines as they
  are, trimmed, blank ones left out, numbered with the others when
  `post.line_numbers`, between `(MANUAL CODE BEGIN: <NAME>, NOT SIMULATED
  OR READ BACK)` and `(MANUAL CODE END)` (written even without comments);
  after it the dialect's modes, the work offset (the sub-spindle's after
  the hand-over), `M9` and the spindle's stop, and the next operation from
  its tool change. The result gains `manual`: `[{name, from, to}]`, the
  lines (from 1) of each block's opening and closing comments; the lines
  between are not read back. A setup without blocks posts as before (no
  `manual`).

- **Refused at `cam_post`, in words** ("The manual G-code Bar pull cannot
  be written for Fanuc (turning): its line 2 has M30, the program's end;
  the post writes the end after the operations."): characters other than
  printable ASCII (tabs too), a comment not closed, `%`, an N word, M2 and
  M30, the fencing comments' text; on Fanuc controls an O word, M99 and
  lower case letters outside comments; on LinuxCNC an O word other than
  `o<name> call`. A block between the parting off and the first operation
  on the sub-spindle (inside the hand-over, both spindles holding the
  part): "The manual G-code Bar pull is inside the hand-over to the
  sub-spindle, while both spindles hold the part: put it before the
  parting off or after the first operation on the sub-spindle."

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

## CAM: Turn Roughing into undercuts

With `"tool"` or `"free"` the roughing goes into the undercuts:

- **Written as moves**: a G71 cannot plunge. A roughing without a plunge
  stays a G71 where the post writes cycles, in the same program too;
  `cam_post` writes the plunging one's generated moves.
