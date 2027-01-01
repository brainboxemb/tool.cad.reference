{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_simulate",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_simulate.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_simulate.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Upstream example (not replay-verified)

```json
{
  "query": "cam_simulate",
  "resolution": 0.5,
  "setup": 1
}
```

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_simulate` | `setup`, `until` (`{operation (id), move (index in its toolpath), copy}`; the end when left out), `frames` (moves to take snapshots after, at most 1000), `resolution` (mm), `max_nodes`, `tolerance` (thicknesses up to it count as none; 0.01 mm), `result` (`heights`, the default, or `remaining`), `alone` (also each operation run on its own from the uncut stock; false) | `{setup, work, grid: {origin, step, nx, ny, bottom, top}, until (the last move cut), rapid_cuts: [{message, operation, move, leg, depth, at}], loose_pieces: [{message, size: [w, h], at: [x, y], area (mm²), operation}] (the pieces cut free with nothing holding them; `operation`, the one that frees it, when known), removed (mm³), lowest}`; with `alone`: `rapid_cuts_alone` (the same fields: each rapid that cuts the stock when its operation is the program's only one, from the uncut stock); with `heights`: `initial` and `heights` (runs before and after), `frames: [{operation, move, runs}]` (each the changes since the snapshot before, the first since `initial`) and `part` (runs; with bodies); with bodies: `remaining: {tolerance, max, mean, volume, area, thickest: [{at, model, thickness}], gouge, gouges, beside, beside_volume, part_nodes, beside_nodes}` (the places in work coordinates and in the model, the thickest first, apart by the smallest tool's diameter); a pattern's operations' rows and places carry `copy`. Refused while an operation fails ([stock simulation](#cam-stock-simulation)) |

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

## CAM: Rest Machining

Rest Machining (`{"type": "rest", "from_tool", "source"}`) cuts what
earlier cutting left (docs/cam.md, "Rest clean-up"). It has no stepover.
The kind's `source`:

- **The cut** (from earlier operations): those operations' toolpaths,
  computed as `cam_generate` computes them, are cut into the setup's stock
  on the stock simulation's height map (`cam_simulate`'s, an eighth of the
  smallest tool's diameter, this one's too); the rest cuts its pocket
  loops at each level only where its tool meets material left above the
  level within its areas (more than 0.01 mm). Its areas, depths and stock
  to leave stay its own. Nothing left: no moves.

### CAM: toolpath patterns and Sort by Tool > Toolpath patterns

- Only the setup's program makes the copies (an edited operation changes
  every copy; nothing to regenerate): the post, `cam_simulate`,
  `cam_playback`, `cam_timeline`, the machine check and the run-alone
  check all see them. Each copy's operation is named "<name>, copy k of
  n".

- `cam_setups` gives each pattern's values as they come to now: `count` (all
  its copies), `counts` (along each direction), `spacings` and `directions`
  (work X and Y), or round an axis its `center` and `angle`, and `copies`
  (`{number, shift}` as cut, with `turn`, the degrees it is turned about the
  work zero before the shift, when it is turned), or its `error`; and a
  `warning` when the stock of two copies overlaps, each turned with its copy
  (not refused). `cam_setup_work` with `patterns` in its `changes` gives
  their rows the same way as `patterns` without changing the design;
  `cam_simulate` / `cam_playback` / `cam_timeline` rows and
  places, and the machine and run-alone findings, carry `copy` for a
  pattern's operations (a place may name one: `until: {operation, move,
  copy}`).

## CAM: stock simulation

`cam_simulate` gives the stock as a setup's program cuts it (docs/cam.md
"Stock simulation"): a height map of the stock in work coordinates (a Z
per node of a grid over the stock's box), each move swept by its tool's
cutting end (flat, ball, bull nose, drill point, V-bit), rapids as the
posts write them.

## CAM: posts, machines and tool libraries

| Query | Fields | Result |
|---|---|---|
| `cam_post` | `setup`, `dialect` (another than the setup's), `units` (`millimetres`, `inches`), `operations` (ids of the setup's operations; all when left out: [CAM: Post Process of chosen operations](#cam-post-process-of-chosen-operations)), `after` (ids: the operations that run before them, when they are not the setup's earlier ones: [CAM: Split output by tool](#cam-split-output-by-tool)), `copies` (only these copies of the setup's toolpath patterns, numbered as Skipped Copies counts them; the others skipped for this post alone, the program named "<setup> - copy 3 only"; refused without a pattern, with none named or a number no pattern has), `check`, `write_anyway`, `resolution`, `max_nodes` ([CAM: the post gate](#cam-the-post-gate)) | `{text, extension, dialect, label, units}`: the setup's G-code, starting (after a tape mark) with four comment lines saying that MitCad CAM is highly experimental and the code is to be checked in a simulator and run with care before cutting, written even when comments are off; with a post of your own also `my_post: {name, version, base}`; `warnings` where a drill is larger than its holes (written anyway); `compare` and `record` ([CAM: a repeat post's changed lines](#cam-a-repeat-posts-changed-lines)); `selection` for some operations. Refused while an operation fails or the setup has no machine, or when MitCad does not write for the dialect (the setup's, else its machine's controller): "MitCad does not write G-code for that controller." ("lathe G-code" on a lathe); the refusals of a post of your own: [CAM: posts of your own](#cam-posts-of-your-own) |
| `cam_dialects` | | `dialects`: `[{id, label, extension}]`: the built-in milling dialects (`probes_work_zero: true` on one that probes the work zero when the setup asks: MillenniumOS), the turning dialects with `lathe: true`, then the design's posts of your own: `{id: "my:<id>", label (its name), extension, my_post: true, version}`, a turning post with `lathe: true`, one with `probe` lines with `probes_work_zero: true`, one that cannot be read with its `problem` in words |
| `cam_machines` | | `machines`: each with its `tools` and `used_by` (setup ids) |
| `cam_library` | `project` | `machines`: `[{library, id, name, controller, version, tools, path, in_design}]` of the user's library, the project's, then MitCad's example machines (`library` `examples`, `path` null, `in_design` the design's copy, if any); `posts`: `[{library, id, controller, name, version, lathe, path, in_design}]`; `folders`; `problems` |
| `cam_library_machine` | `library` (`user`, `project`, `examples`), `id`, `project` | `{library, id, version, path, machine: {id, machine, tools}}`: a library's machine whole (`path` null for an example) |
| `cam_tool_uses` | `machine` (the design's machine) | `{machine, uses: [{setup, setup_name, operation, name, tool, role (tool, rest_from), has_tool}], missing}`: the operations of the setups on it with the tool numbers they use; `missing` the numbers they use that no tool of the machine has (none for a machine the design does not keep) |
| `cam_tool_libraries` | `project` | `{libraries: [{library, id, name, version, path, tools: [{id, version, tool}]}], problems}`: the standard tool libraries of the user's folder and the project's |
| `cam_crib_changes` | `library`, `machine`, `project` | `{machine, version, tools: [{number, name, status (crib_only, up_to_date, library_changed, library_tool_gone), source, library_version, changes: [{field, now, then, own}]}]}` |
| `cam_default_tools` | `library`, `project`, `file` | `{tools: [{id, version, tool, changes, edited}]}`: what MitCad's default library `file` (`mitcad-turning-metric`, …) has that the copy in the library folder has not: tools added since it was copied, or deleted from it (`changes` null), and tools of a later version than the copy's (`changes` the fields that differ, `{field, now, then, own}`; `edited` whether the user changed the copy's tool: it is none that MitCad ever gave); none for any other library |
| `cam_crib_groups` | `library`, `project` | `{groups: [{tool, members: [{machine, machine_name, number, name, own}]}]}`: the library's cribs' tools not from a standard library (lathe tools left out) grouped by the same tool (kind and its values, diameter, shank, flute length, flutes and neck to a thousandth) of the same name (case and spaces aside), never two tools of one machine in a group; `tool` the library tool the group would make, `own` the fields a member would keep as its own |
| `cam_design_tool_changes` | `machine` (the design's), `project` | `{machine, crib: {library, id, version} or null, tools: [{number, name, status (same, crib_changed, not_in_crib), changes, used_by: [{operation, name, setup}]}]}` |
| `cam_cutting_calculate` | a tool's row: `tool` (as `cam_tool_put` takes it), `material`, `machine` (a design machine's id, or `{min_rpm, max_rpm, max_feed, max_feed_z, power_kw, rigidity}`); an operation's values: `setup`, `operation` (a new one when left out), `changes` (as `cam_operation_auto` takes them), `material` (the setup's `stock_material` when left out); a `material` is `{"material": "<id>"}`, an id, or a cutting group's word | `{spindle_rpm, feed, plunge_feed, stepdown, stepover, vc, chip_load, power_kw, notes, shop (true when a shop number was used), own_numbers (true when a number of the material's own was used, in `shop`'s place), material (its cutting group), material_id, material_name, cut}`, and for a tool `row: {material, spindle_rpm, feed, plunge_feed}` (its `material` the cutting group, or with `design_row: true` the id of a material with numbers of its own: a row of `design_cutting_data`; worked out with flood coolant for a full-width cut, so safe in every operation using the tool: the table's chip load, never raised for a light stepover), for an operation `changes` (`cutting`, and where it has them `stepover` and the whole `depths` with `step_down`, as `cam_operation_edit` takes them). The shop's numbers from the cutting data (`cam_cutting_data`'s `used`) replace the table's; an operation's own `coolant` slows steel and stainless (Mist 0.9, Air or Off 0.8, said in `notes`). Nothing is changed. Refused in words: a tool kind or operation it does not work out (slot, dovetail and lollipop mills, thread mills, counterbores, boring heads, probes, lathe tools and turning), no material, no machine |
| `cam_cutting_data` | `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The shop's cutting data, the user CAM library's `cam/cutting-data.json`: `{folder, path, version (0: no file yet), mill_materials, router_materials, shop: {<material>: {carbide_vc, carbide_fz10, hss_vc, hss_fz10, carbide_drill_vc, carbide_drill_f10, hss_drill_vc, hss_drill_f10, tap_vc}}, materials: [{material, label, design_material (the built-in material shown for the group), wood, defaults: {the same keys: MitCad's own numbers}}]}`. No file: 8 mill and 6 router materials, no shop numbers; no user library folder: the same with `folder` null. A damaged file is refused in words |
| `cam_tools_place` | `machine` (whole, as it is now), `tools` (as the machines keep them), `reserved` (numbers not to give) | `{machine, placed: [{from, to, name}], left_out: [{number, name, reason}]}`: the tools added as they would be: a tool keeps its number when it is free, within the machine's slots (a lathe's turret stations, else 1 to 999) and not `reserved`, else takes the next free one above it; a lathe tool is left out on a milling machine ("it is a lathe tool and this machine takes milling tools only"), a milling tool on a lathe without live tools; a live tool's `mount` is dropped on a milling machine. Nothing is kept |
| `cam_tools_read` | `path` (a tools file, a machine file, a tool library's JSON or `.tools` file; at most 64 MB) | `{kind (tools, machine, library), machine, tools, skipped: [{number, name, reason}], to_check: [{number, name, reason}]}` (`to_check`: tools read whose record does not say all of them, a thread mill's hand): a tools file's tools (`{"format": "mitcad-cam-tools", "version": 1, …, "tools"}`), a machine file's machine (as a library keeps it, under the `id` it names, else the file's name) with its tools, or a tool library's milling tools in millimetres numbered as the records number them (0: none): flat, face and slot mills as flat end mills, ball and lollipop mills, bull nose and radius mills (`RE`), chamfer and engraving mills (twice `TA`, the `tip-diameter`), drills, spot and center drills (`SIG`); the sizes `DC`, `SFDM`, `LCF`, `LB` (else `OAL`), `NOF`, the holder's description and the first preset's `n`, `v_f`, `v_f_plunge`, converted from inches. Skipped with the reason: holders, lathe tools, tapered mills with a corner radius, a record without a cutting diameter. Refused: "The file cannot be read.", "The file is neither a tools file, a machine file nor a tool library." |
| `cam_tools_export` | `machine` (whole), `numbers` (the tools in this order; all when left out), `format` (`csv`, `tsv`, `tools`, `machine`), `version` (a machine file's) | `{text}`: a CSV table (CR LF lines, fields with a comma, a quote or a line break quoted) or a tab-separated one, their headings with the units (`Diameter (mm)`, `Point Angle (deg)`, `Spindle Speed (rpm)`, `Feed (mm/min)`; a lathe's `Station`, `Kind`, `Holder Size (mm)` and its insert columns after), the values as the machine keeps them; a tools file; or the machine file with its `id` |
| `cam_my_post_template` | `dialect` (a built-in dialect's id, or `my:<id>`), `name` (the copy's name; `My <label>` when left out) | `{id, controller, lathe, post}`: a built-in dialect copied as it writes, with an id made of its name that the design does not use; `generic` the plain post *Generic G-code* that is no controller's own; a post of your own as the design keeps it, one of revision 1 with the lines it writes its cycles by (put again unchanged, it stays as it was). Every milling dialect is copied but `haas_pre_ngc` ("MitCad cannot yet copy the post for Haas pre-NGC into a post of your own: it writes more of its program than a post of your own holds."). Refused: an unknown dialect ("MitCad does not write G-code for that controller.") |
| `cam_my_post_read` | `path` (a post file, at most 4 MB), `lathe` (the kind of machine it is for; either when left out), `project` (the project's folder) | `{id, controller, lathe, post}` for `cam_my_post_put`: the file's post, with the file's name as its id, or the next free one (`-2`, …) where the design, the user's library or the project's has another post of that id. The design is unchanged. Refused in words: no post of your own, one a newer MitCad saved, one with settings this MitCad does not know, one of the other kind (`lathe`) |
| `cam_my_post_export` | `dialect` (`my:<id>`) | `{text, file}`: the design's post as a library's file has it, and a name for the file. Refused for a built-in dialect ("Only a post of your own is exported: save the controller's post as My Post first.") |
| `cam_post_split` | `setup`, `copies` (as `cam_post`) | `{setup, files: [{number, tool, operations, names, after}]}`: a program for each tool of a milling setup, in the order they run ([CAM: Split output by tool](#cam-split-output-by-tool)) |
| `cam_timeline` | `setup`; `operations` (ids; the whole setup when left out, as `cam_post` takes them) | `{setup, work_offset ("G54"…), machine_origin ([x, y, z] or null: machine = work + it), rapid_feed, total (s), tool_changes, operator_stops, operations: [{id, name, tool: {number, name}, spindle_rpm, start, link, duration, moves: [[start, duration, kind, feed, x, y, z]]}], events: [{kind: retract (z) / tool_change (tool, name, previous, change: manual/controller/program) / spin_up (rpm) / park, start, duration}], tools: [{number, name, duration, operations}]}`, with `earlier_left_out` for a selection of operations. Seconds to the µs; move kinds `rapid`, `line`, `plunge`, `arc`; work coordinates. An operation's `duration` (its moves after the first) is `cam_generate`'s, its `link` the first rapid from where the tool was (after a tool change: from above its first point at the safe height); no acceleration, tool changes 0 s (docs/cam.md "Simulation timeline"). A lathe setup (two axes; live tools and the sub-spindle refused in words): `turning: true`, `machine_origin` null, moves at `[x radius, 0, z]` with kinds `rapid`, `line`, `arc`, `thread` and two more columns `rpm`, `per_rev` (null for a rapid), feeds per revolution timed at the spindle's speed of the move, events `reposition` (`to`, the tool change position) before each tool change and at the end, the turret's change `controller`. Refused without a machine or while an operation fails |
| `cam_playback` | `setup`; `at` (`{done, fraction}`: the moves of the program cut and the share of the next; the end when left out); `session` (the one the caller has); `operations` (ids: some of the setup's, as `cam_post` takes them; a session of their own) and `start` (`earlier`, the default: from the stock the operations left out before the last one chosen leave, as Post takes them as cut; `raw`: from the raw stock), `after` (ids, as `cam_post`), the first answer's `selection` `{operations, start, earlier, earlier_cut}`; `resolution`, `max_nodes`, `tolerance` as `cam_simulate` takes them; `per_mm` (a milling setup: the units a millimetre `heights` and `runs` are given in, 1 to 1000000; 1000, micrometres, when left out; `initial` is always in micrometres) | A new session (`session` left out, not the model's, or the design changed): `{session, full: true, setup, work, grid, moves, operations: [{id, name, first, moves}], initial, heights, part, remaining, rapid_cuts (with `index`, the move's in the program), loose_pieces (as `cam_simulate`'s, with `index`, the last move of the operation that frees the piece; not among `problems`, they hold no post), removed, keyframes: {count, interval, bytes}, at, tip}`; within it `{session, full: false, runs, at, tip}`, `runs` the nodes changed since its last answer (`0, -n` for unchanged). The stock is what a straight run to the place cuts, bit for bit; the session is built once (keyframes every 32 moves within 256 MB), reports progress and stops on cancel (docs/cam.md "Simulation playback"). A lathe setup (two axes, as `cam_timeline`): `turning: true`, `section` (the nodes' Z), `initial` and `heights` as `{inner, outer}` radii runs, `runs` the same way, `left`, `left_at`, `gouges`, `rapid_cuts` (`{message, operation, at}`), `zones` and `turret` per operation as `cam_simulate` gives them; the end is `cam_simulate`'s turned stock to the bit. Its `problems` are what the post gate checks ([CAM: the post gate](#cam-the-post-gate)) |

### CAM: turning on a lathe > Lathe toolpaths, programs and simulation

- **`cam_simulate`:** `{"turning": true, work, stock {z, inner, outer},
  left, left_at, gouges, rapid_cuts}`: the stock's section cut by the
  program (radii per Z, `resolution` apart, 0.05 mm), the most material
  left over the part, where tools cut into it and rapids that cut. A
  turning tool's or boring bar's trailing edge rises at its back angle
  behind the nose, so a wall steeper than the tool can follow shows as a
  gouge; a tool without a back angle keeps the flat edge behind the nose.
  `live`, `solid`, `sub_spindle`, `sub_spindle_hits`, `turret_hits`,
  `zones` and `turret` are in the sections of live tools, the sub-spindle
  and the turret.

### CAM: points profiles for turning > A lathe setup without bodies

A setup with no bodies (none picked and none in the design) turns its bar
alone, everything given explicitly, and carries a whole job on an empty
design: `cam_setup_add` with `stock` `{"kind": "around_bodies", "top":
1}` and `lathe` `{"stock_diameter": 30, "stock_length": 60, "profiles":
[...]}`, then Turn Facing, and Turn Roughing and Turn Finishing with
`turning.profile`; `cam_generate`, `cam_post` and `cam_simulate` as for a
modeled part.

## CAM: Reverse Z on a lathe setup

The direction is decided where the setup's frame is built
(`Document::turn_frame`), before anything is derived from it, so:

- the turned profile, the paths, the program, the lathe check and the
  simulation all read that frame (`cam_setups`, `cam_toolpaths` and
  `cam_simulate` give the same `work`).

## CAM: live tools on a lathe's C axis

- **`cam_simulate`:** `live`: per side (the face; each cylinder of the
  diameter; each plane) `{side, operations (ids), grid, initial, heights,
  part (runs, as the milling simulation's), removed, rapid_cuts, remaining
  {tolerance, max, mean, volume, thickest, gouge, gouges}}`: the live
  operations cut out of the turned stock (as the turning before the first
  of them left it) seen from the face, or unrolled on the cylinder with
  heights the distance from the axis, compared with the setup's bodies
  seen the same way.

## CAM: the Y axis and the B head on a lathe

- **`cam_simulate`:** `live` has a group per plane (`side` as above, its
  map the turned stock seen along the tool), and `solid` the whole program
  cut out of the bar in 3D: `{step, cubes, initial, volume, milled, left,
  gouge (mm³), gouges [{at, model}], rapid_cuts [{message, operation (id),
  at, model}], mesh {vertices (x, y, z in the design), triangles (three
  vertex indices each)}}`.

## CAM: the sub-spindle

Code: `core/cam/src/turning/` (`lathe`, `live`, `post`, `check`, `stock`,
`solid`), `core/model-cam/src/document/cam.rs`, `cam/live.rs` and
`cam/turning.rs`. Tests: `core/cam/src/turning/axes_tests.rs` (the exact
Fanuc program of the hand-over), `core/cam/src/turning/sub_live_tests.rs`
(the exact Fanuc program of a pin parted off into the sub-spindle, its
back faced, a hole drilled and a flat milled there, read back; G83; the
sub-spindle's own stop in the check; the codes' and the data's refusals;
the lathe check of the travel, the speeds, the chuck and the turret's
travel; the maps and the stock in 3D), `core/cam/src/turning/sub_body_tests.rs`
(the data kept and refused; where the sub-spindle is as each operation
cuts; the lathe check of its chuck, its housing and a moving zone where it
holds the part and of its chuck where it waits; the exact Fanuc program of
a Z-only control, read back; the mirrored operation),
`core/cam/src/turning/sub_turret_tests.rs` (the data kept and refused; the
profile's body; the outline and where it is drawn; the turret's body
against the chuck and a moving zone; a nose of the profile),
`core/model-tests/cam/src/axes_tests.rs`,
`core/model-tests/cam/src/sub_live_tests.rs` (the api),
`core/model-tests/cam/src/sub_body_tests.rs` (the api: the misplaced
operation at Generate, in `cam_setups` and when posted; a moving zone in
Generate's findings and the simulation; the back's hole's C turned round
for a Z-only control), `core/model-tests/cam/src/sub_turret_tests.rs` (the
api: kept and refused; `cam_simulate`'s `sub_spindle` moving through the
hand-over; the turret's finding at Generate and in the simulation),
`app/tests/cam_sub_order.cpp` and the UI test
`tools/ui-cam-mill-turn-sub-test.sh`.

### CAM: the sub-spindle > Live tools on the sub-spindle

- **`cam_simulate`:** `live` has groups of their own for the
  sub-spindle's live operations (`sub_spindle: true`): their maps of the
  stock as the sub-spindle holds it (the remnant the part-off leaves on
  the main spindle gone, in its coordinates), their places' `model` in the
  design where the part was; `solid` cuts them where their sub-spindle
  coordinates are, the remnant gone at the hand-over.

### CAM: the sub-spindle > The sub-spindle's body and its moving zones

- **`cam_simulate`:**
  - `sub_spindle_hits`: the same findings (`message`, `operation`, `at`),
    the turret's against the sub-spindle among them; without the setup's
    `placement` those of the main spindle's operations are left out
    (where the sub-spindle waits is a machine Z).
  - `sub_spindle` (null on a lathe without a sub-spindle or without a body
    to draw): `outline`, its parts as the view draws them, each a list of
    `[behind, radius]` points along the spindle axis behind its jaws' face
    (the chuck, the housing, the profile; a part without end as long as
    its diameter, at least 20 mm), and `operations`, per program operation
    `{id, face}`: the work Z of its jaws' face on the part where the view
    draws the operation (for the sub-spindle's operations where the part
    was before the hand-over pulled it back, at the grip; for the parting
    off at the grip; for the main spindle's where it waits), `face` null
    where that is not known (without the setup's `placement`).

### CAM: the sub-spindle > Main spindle after the sub-spindle

An operation on the main spindle after the sub-spindle's operations (its
first not suppressed one) is refused at Generate: `cam_generate` gives it
`state` `failed` with the `error` "It is on the main spindle after the
sub-spindle's operations: move it before them." and computes the others;
`cam_setups` and `cam_operations` give it a `problem` with the same words;
`cam_post` and `cam_simulate` refuse the setup with it ("Turn Facing 3:
It is on the main spindle after …"). Such a roughing does not count for a
plunging finish ([Turn Roughing into
undercuts](#turn-roughing-into-undercuts)).

## CAM: turret and zones in the lathe check

- **`cam_simulate`** of a lathe setup gives, besides `sub_spindle` and
  `sub_spindle_hits`: `turret_hits`, the turret's findings against the
  main chuck and the fixed zones (empty without the setup's `placement`);
  `zones`, per program operation `{id, zones: [{name, moving, min, max},
  …]}`, the zones as the view draws them while it cuts (work coordinates
  where the view draws the operation: the fixed zones with the setup's
  `placement` only, those moving with the sub-spindle where it is; Y the
  machine's on a lathe with a Y axis, else 0); and `turret`, per program
  operation with a turret's body `{id, x, z, x_axis}`: the box from the
  tool's point, X along `x_axis` (the machine's X in the work X and Y;
  null: away from the spindle axis through the tool's point, for a live
  tool on the face or the diameter), Z along the work Z.

Code: `core/cam/src/turning/` (`turret`, `drawn`, `lathe`, `check`),
`core/model-cam/src/document/cam/turning.rs`. Tests:
`core/cam/src/turning/turret_tests.rs` (the bodies of single stations kept
and refused; the turret's body against the main chuck and a fixed zone;
the zones' Y, fixed and moving; the zones and the turret as drawn),
`core/cam/src/turning/sub_turret_tests.rs`,
`core/model-tests/cam/src/turret_tests.rs` (the api: kept and refused; the
hits in Generate and `cam_simulate`; `zones` and `turret`) and the UI test
`tools/ui-cam-mill-turn-sub-test.sh`.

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
