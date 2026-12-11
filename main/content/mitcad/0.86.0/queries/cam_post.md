{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_post",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cam_post.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cam_post.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_post` | `setup`, `dialect`, `units` (`millimetres`, `inches`), `operations` (ids of the setup's operations; all when left out, mitcad#2806: [Post Process of some of a setup's operations](commands.md#cam-post-process-of-some-of-a-setups-operations-mitcad2806)) | `{text, extension, dialect, label, units}`: the setup's G-code, starting (after a tape mark) with four comment lines saying that MitCad CAM is highly experimental and the code is to be checked in a simulator and run with care before cutting, written even when comments are off. Refused while an operation fails or the setup has no machine, or when MitCad does not write for the dialect (the setup's, else its machine's controller): "MitCad does not write G-code for that controller." ("lathe G-code" on a lathe) |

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
  the move in every block; `G97` (a constant speed again, mitcad#2803),
  `M2` and `%` at the end. Read back as LinuxCNC reads it before it is
  given (`cycles` empty). A lathe whose T word is remapped to load the
  tool and apply its offsets has controllers of its own
  ([mitcad#2804](#cam-linuxcnc-on-a-lathe-with-a-remapped-t-word-mitcad2804)).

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

## CAM: LinuxCNC on a lathe with a remapped T word

GitHub mitcad/Mitcad#869: a LinuxCNC lathe whose T word is remapped to
load the tool and apply its geometry and wear offsets reads a bare `T3`
as tool 3 without wear, and a G43 after the change applies the geometry
alone. Two turning dialects write for such a lathe, listed by
`cam_dialects` with `"lathe": true` after `linuxcnc_turning`, taken as a
lathe's `controller`, a setup's `dialect` and `cam_post`'s `dialect`
(opt-in: nothing chooses them by itself):

| Id | Label | Station 3, offset number 13 |
|---|---|---|
| `linuxcnc_turning_t_station_offset` | LinuxCNC (turning, T remap: station, offset) | `T0313` |
| `linuxcnc_turning_t_offset_station` | LinuxCNC (turning, T remap: offset, station) | `T1303` (the order of LinuxCNC's `lathe-fanucy` sample) |

- **`cam_post`:** the `linuxcnc_turning` program line for line (`.ngc`,
  motion, G33 threads with K, `G30` alone before each change with
  `change_g30`, the spindle started again after each change, coolant),
  but each tool change is the T word alone with two digits each, no `M6`
  (the T word is the whole change, as on a Fanuc lathe) and no
  G43 whatever `post.tool_length_offset` says (the remap applies the
  offsets), and the program's list of tools names each tool by the same
  word (`(T0313 THREADING TOOL)`). A tool without an offset number of its
  own takes its station's (`T0303`); a design's machine tool takes its
  own as `offset` ([CAM: a lathe tool's own offset number](#cam-a-lathe-tools-own-offset-number-mitcad2828)).
  Read back as LinuxCNC reads it.

- **Refused in words before posting:** a station or offset number outside
  1 to 99 ("Thread: the tool's turret station and offset number must each
  be from 1 to 99 to fit the remapped T word.", after the tools' own
  check, "A turret station must be from 1 to 99."); the rest as
  `linuxcnc_turning`, naming the dialect ("LinuxCNC (turning, T remap:
  station, offset) has flood and mist coolant here, no air blast.").

- `linuxcnc_turning` and `fanuc_turning` write as before.

Code: `core/cam/src/turning/post.rs` (`LinuxCncTurningRemappedT`,
`TRemap`, `TurningPost::tool_refusal`; everything but the tool change
and the tool list calls `LinuxCncTurning`'s own code). Tests:
`core/cam/src/turning/linuxcnc_tests.rs`
(`a_remapped_t_word_in_either_order`: the reference program's exact text
against `linuxcnc_turning`'s, `T0313` against `T1303`, G30, the
refusals; `a_remapped_t_word_refuses_numbers_it_cannot_hold`),
`core/cam/tests/sim/linuxcnc_lathe_sim.rs` (`core.cam_linuxcnc_sim`:
the shaft through LinuxCNC's interpreter on a remap of each order and on
the installed `lathe-fanucy` sample, each tool change's tool and its
geometry plus wear offsets in X and Z, the threading tool's station 5
and offset number 15 told apart, with G30 too),
`core/model-tests/cam/src/turning_tests.rs`
(`a_lathe_on_linuxcnc_with_a_remapped_t_word`: both controllers saved,
opened again and posted by `cam_post`).

## CAM: A lathe job without a model end to end

The setup without bodies of [Points profiles for
turning](#cam-points-profiles-for-turning-mitcad2766) carries a whole job
on an empty design (GitHub mitcad/Mitcad#853): `cam_setup_add` with
`stock` `{"kind": "around_bodies", "top": 1}` and `lathe`
`{"stock_diameter": 30, "stock_length": 60, "profiles": [...]}`, then
Turn Facing, and Turn Roughing and Turn Finishing with `turning.profile`;
`cam_generate`, `cam_post` and `cam_simulate` as for a modeled part.

## CAM: posts of your own and the changed lines of a repeat post

GitHub mitcad/Mitcad#895. A post of your own ("My Post") is a copy of a
built-in dialect as data, written by its own code: later revisions of
the built-in dialect never change what it writes, and what it cannot
write is refused in words, never written differently. The design keeps
the posts its machines use (the file's `cam.posts`); a machine's
`controller`, a setup's `dialect` and `cam_post`'s `dialect` name one as
`my:<id>`. Post Process keeps the program it last wrote to a file for
each setup (`cam.posted`) and `cam_post` compares a repeat post with it.
What a post holds, its lines and values in braces:
[docs/cam.md](../../../docs/cam.md), "Posts of your own".

| Command | Fields | Result |
|---|---|---|
| `cam_my_post_put` | `id` (letters, digits, `_`, `-`), `post` (as `cam_my_post_template` gives it: `{format: "mitcad-cam-post", revision, version, name, base, milling \| turning}`) | `{controller: "my:<id>", version}`: kept in the design, replacing the post of that id; its version one up when it changed, the same when it did not; undo `Set CAM Post`. Refused in words: a post a newer MitCad saved ("This post was saved by a newer MitCad, which writes programs in ways this MitCad does not know: it refuses to post with it rather than write the program differently."), settings this MitCad does not know, a value in braces its part does not have, a character a controller does not read, a tape mark inside a line, more than 64 posts |
| `cam_my_post_delete` | `id` | `{}`; undo `Delete CAM Post`. Refused while a machine or a setup writes with it |
| `cam_post_record` | `setup` (id or name), `record` (`cam_post`'s `record`: `{dialect, units, program, choices, mitcad}`, with `text`, the program written, and `date`, `2026-12-01`) | `{}`: the program the setup's next `cam_post` compares with, replacing the earlier one (a text over 2 MB is kept by its fingerprint only); undo `Record Posted Program`. No input of the toolpaths: they stay up to date |
| `cam_my_post_from_library` | `library` (`user`, `project`), `id`, `project` (the project's folder) | `{controller}`: the library's post copied into the design as it is |
| `cam_my_post_to_library` | `id`, `library`, `project` | `{path}`: the design's post written to `cam/posts/<id>.json` of the library; the design is unchanged |
| `cam_holder_save` | `body`, `name`, `deviation` (optional), `replace` (optional) | `{id, name, path, gauge_length, diameter, replaced}` (TL6b): the body saved as a holder of the user's own to `cam/holders/<id>.json` of the user's library (`format: mitcad-cam-holder`: name, gauge length, outline and the body's mesh as `cam_holder_from_body` makes them; the mesh `{vertices, triangles}` packed as a point cloud's points are, base64 of little-endian f32 `x, y, h` and u32 corners), the id made from the name. A holder of that name (case and spaces free) is replaced only with `replace`; refused in words otherwise. The design is unchanged; a tool whose holder names it (`cam_tool_put`, a machine from a library) brings a copy into the design (`cam.holders`), which it then uses before the library's |

- **`cam_post`** with a post of your own writes the program as the post
  says (`label` its name, `extension` its own, `my_post: {name, version,
  base}`); on a lathe it is read back as its control reads it. Refused in
  words before anything is written, the machine's controller kept: a post
  the design does not keep ("The controller is a post of your own that
  this design does not keep: put the post into the design again (Save as
  My Post, or from the library) or choose another controller."), one a
  newer MitCad saved, one of the other kind ("The post of your own the
  machine writes with is a turning post: a milling machine needs a
  milling post.").

- **`cam_post`**'s `compare`, against the program last recorded for the
  setup: `{"state": "first"}` without one; else `state` (`same`: the
  same text; `post_changed`: the same program and choices, another text;
  `toolpaths_changed`; `choices_changed`), `posted` (its date), `mitcad`,
  `dialect`, `units`, `lines`, `toolpaths_changed`, `choices_changed`,
  and with `post_changed` the changed lines: `changed` (per run the
  longer side), `removed`, `added`, `changes: [{old_line, new_line, old,
  new}]` (lines 1-based; at most 2000 lines carried) and `complete`.
  `record` is what `cam_post_record` keeps once the text is written.

## CAM: a lathe tool's own offset number

- **`cam_post`** writes it with every tool change and in the program's
  list of tools, each dialect in its own words, station 3 with offset 13:

## CAM: machine libraries edited in place and tool tables

| Query | Fields | Result |
|---|---|---|
| `cam_library_machine` | `library`, `id`, `project` | `{library, id, version, path, machine: {id, machine, tools}}`: a library's machine whole |
| `cam_tool_uses` | `machine` (the design's machine) | `{machine, uses: [{setup, setup_name, operation, name, tool, role (tool, rest_from), has_tool}], missing}`: the operations of the setups on it with the tool numbers they use; `missing` the numbers they use that no tool of the machine has (none for a machine the design does not keep) |
| `cam_tool_libraries` | `project` | `{libraries: [{library, id, name, version, path, tools: [{id, version, tool}]}], problems}`: the standard libraries of the user's folder and the project's |
| `cam_crib_changes` | `library`, `machine`, `project` | `{machine, version, tools: [{number, name, status (crib_only, up_to_date, library_changed, library_tool_gone), source, library_version, changes: [{field, now, then, own}]}]}` |
| `cam_crib_groups` | `library`, `project` | `{groups: [{tool, members: [{machine, machine_name, number, name, own}]}]}`: the library's cribs' tools not from a standard library (lathe tools left out) grouped by the same tool (kind and its values, diameter, shank, flute length, flutes and neck to a thousandth) of the same name (case and spaces aside), never two tools of one machine in a group; `tool` the library tool the group would make, `own` the fields a member would keep as its own |
| `cam_design_tool_changes` | `machine` (the design's), `project` | `{machine, crib: {library, id, version} or null, tools: [{number, name, status (same, crib_changed, not_in_crib), changes, used_by: [{operation, name, setup}]}]}` |
| `cam_cutting_calculate` | a tool's row: `tool` (as `cam_tool_put` takes it), `material`, `machine` (a design machine's id, or `{min_rpm, max_rpm, max_feed, power_kw, rigidity}`); an operation's values: `setup`, `operation` (a new one when left out), `changes` (as `cam_operation_auto` takes them), `material` (the setup's `stock_material` when left out) | `{spindle_rpm, feed, plunge_feed, stepdown, stepover, vc, chip_load, power_kw, notes, material, cut}` and for a tool `row: {material, spindle_rpm, feed, plunge_feed}` (worked out for a full-width cut, so safe in every operation using the tool: the table's chip load, never raised for a light stepover), for an operation `changes` (`cutting`, and where it has them `stepover` and the whole `depths` with `step_down`, as `cam_operation_edit` takes them). Nothing is changed. Refused in words: a tool kind or operation it does not work out (slot, dovetail and lollipop mills, thread mills, counterbores, boring heads, probes, lathe tools and turning), no material, no machine |
| `cam_timeline` | `setup`; `operations` (ids; the whole setup when left out, as `cam_post`) | `{setup, work_offset ("G54"…), machine_origin ([x, y, z] or null: machine = work + it), rapid_feed, total (s), tool_changes, operator_stops, operations: [{id, name, tool: {number, name}, spindle_rpm, start, link, duration, moves: [[start, duration, kind, feed, x, y, z]]}], events: [{kind: retract (z) / tool_change (tool, name, previous, change: manual/controller/program) / spin_up (rpm) / park, start, duration}], tools: [{number, name, duration, operations}]}`, with `earlier_left_out` for a selection. Seconds to the µs; kinds `rapid`, `line`, `plunge`, `arc`; work coordinates. An operation's `duration` (its moves after the first) is `cam_generate`'s, its `link` the first rapid from where the tool was (after a tool change: from above its first point at the safe height); no acceleration, tool changes 0 s (docs/cam.md "Simulation timeline"). A lathe setup (two axes; live tools and the sub-spindle refused in words): `turning: true`, `machine_origin` null, moves at `[x radius, 0, z]` with kinds `rapid`, `line`, `arc`, `thread` and two more columns `rpm`, `per_rev` (null for a rapid), feeds per revolution timed at the spindle's speed of the move, events `reposition` (`to`, the tool change position) before each tool change and at the end, the turret's change `controller`. Refused without a machine or while an operation fails |
| `cam_playback` | `setup`; `at` (`{done, fraction}`: moves of the program cut and the share of the next; the end when left out); `session` (the one the caller has); `operations` (ids: some of the setup's, as `cam_post`; a session of their own) and `start` (`earlier`, the default: from the stock the operations left out before the last one chosen leave, as Post takes them as cut; `raw`: from the raw stock), the first answer's `selection` `{operations, start, earlier, earlier_cut}`; `resolution`, `max_nodes`, `tolerance` as `cam_simulate` | A new session (`session` left out, not the model's, or the design changed): `{session, full: true, setup, work, grid, moves, operations: [{id, name, first, moves}], initial, heights, part, remaining, rapid_cuts (with `index`, the move's in the program), removed, keyframes: {count, interval, bytes}, at, tip}`; within it `{session, full: false, runs, at, tip}`, `runs` the nodes changed since its last answer (`0, -n` for unchanged). The stock is what a straight run to the place cuts, bit for bit; the session is built once (keyframes every 32 moves within 256 MB), reports progress and stops on cancel (docs/cam.md "Simulation playback"). A lathe setup (two axes, as `cam_timeline`): `turning: true`, `section` (the nodes' Z), `initial` and `heights` as `{inner, outer}` radii runs, `runs` the same way, `left`, `left_at`, `gouges`, `rapid_cuts` (`{message, operation, at}`), `zones` and `turret` per operation as `cam_simulate`; the end is `cam_simulate`'s turned stock to the bit |
| `cam_tools_place` | `machine` (whole, as it is now), `tools` (as the machines keep them), `reserved` (numbers not to give) | `{machine, placed: [{from, to, name}], left_out: [{number, name, reason}]}`: the tools added as they would be: a tool keeps its number when it is free and within the machine's slots (a lathe's turret stations, else 1 to 999) and not `reserved`, else takes the next free one above it; a lathe tool is left out on a milling machine ("it is a lathe tool and this machine takes milling tools only"), a milling tool on a lathe without live tools; a live tool's `mount` is dropped on a milling machine. Nothing is kept |
| `cam_tools_read` | `path` (a tools file, a machine file, a tool library's JSON or `.tools` file; at most 64 MB) | `{kind (tools, machine, library), machine, tools, skipped: [{number, name, reason}]}`: a tools file's tools (`{"format": "mitcad-cam-tools", "version": 1, …, "tools"}`), a machine file's machine (as a library keeps it, under the `id` it names, else the file's name) with its tools, or a tool library's milling tools in millimetres numbered as the records number them (0: none): flat, face and slot mills as flat end mills, ball and lollipop mills, bull nose and radius mills (`RE`), chamfer and engraving mills (twice `TA`, the `tip-diameter`), drills, spot and center drills (`SIG`); the sizes `DC`, `SFDM`, `LCF`, `LB` (else `OAL`), `NOF`, the holder's description and the first preset's `n`, `v_f`, `v_f_plunge`, converted from inches. Skipped with the reason: holders, probes, lathe tools, tapered mills, a record without a cutting diameter. Refused: "The file cannot be read.", "The file is neither a tools file, a machine file nor a tool library." |
| `cam_tools_export` | `machine` (whole), `numbers` (the tools in this order; all when left out), `format` (`csv`, `tsv`, `tools`, `machine`), `version` (a machine file's) | `{text}`: a CSV table (CR LF lines, fields with a comma, a quote or a line break quoted) or a tab-separated one, their headings with the units (`Diameter (mm)`, `Point Angle (deg)`, `Spindle Speed (rpm)`, `Feed (mm/min)`; a lathe's `Station`, `Kind`, `Holder Size (mm)` and its insert columns after), the values as the machine keeps them; a tools file; or the machine file with its `id` |

## CAM: Haas mills on the classic control and an example machine

- **`cam_dialects`** lists `{"id": "haas_pre_ngc", "label": "Haas
  pre-NGC", "extension": "nc"}` with the other milling dialects, so a
  milling machine's `controller` and a setup's `dialect` take it, and
  **`cam_post`** writes it (docs/cam.md, *Post-processors*, Haas
  pre-NGC): `%` and the program number `O1000` around the program, every
  length, feed and dwell with its decimal point, no feed mode code (G93,
  G94, G95) at the start or after drilling, `T M6` with `G43 H` and
  nothing moving Z before the first length offset, one M code a line,
  canned cycles with `G98` and `G80`; a rapid across in X and Y together
  as `G1` at the machine's fastest cutting feed (the smaller of
  `max_feed` and `rapid_feed`), because the control's rapids move each
  axis at its own rate and so not in a straight line, and between two
  holes of a cycle across in X and Y the same `G1`, which ends the
  cycle, and the cycle again. Refused in words: mist coolant
  ("Haas pre-NGC has no command for mist coolant; use flood coolant.")
  and air blast ("Haas pre-NGC has no command for air blast.").

## CAM: Post Process of some of a setup's operations

`cam_post` takes `operations`, ids of the setup's operations (GitHub
mitcad/Mitcad#875: a lathe finish run again after measuring, one new
operation proved out in a program that is otherwise known good). Left
out, or naming every operation of the setup, it is the whole program as
before.

## CAM: setups, operations and machines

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
