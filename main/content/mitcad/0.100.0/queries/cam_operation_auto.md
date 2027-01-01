{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_operation_auto",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_operation_auto.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_operation_auto.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_operation_auto` | `setup` (id or name), `operation` (the id of the operation edited; a new one when left out), `changes` (the fields of `cam_operation_add`'s `operation`, a new one's with `kind` and `tool`; of `cam_operation_edit` for an edited one) | `values`: `{field: entry}` for the fields that can be worked out ([Auto values](#auto-values-of-empty-fields)). Refused only for a setup or operation that is not there, or a new operation without `kind` or `tool` |

### CAM: an operation's fields > Automatic Bottom in milling

**Before an operation is kept:** `cam_auto_bottom` gives the depth a
milling Contour or Drill cuts to with its Bottom left empty, as Generate,
the toolpath preview and the post resolve it, for an operation that is
not added or changed yet; the operation panels show the same depth in the
empty Bottom field, read with `cam_operation_auto`. Nothing is changed.

#### CAM: an operation's fields > Automatic Bottom in milling > Auto Bottom of a contour on picked edges

A milling Contour with side `inside` or `outside`, every input of kind
`edges` (closed outlines or open ones), an empty `depths.bottom` and
`auto_bottom_from_selection: true` resolves its Bottom from the opening
beside the edges, the same in `cam_generate`, the toolpath queries,
`cam_auto_bottom` and `cam_operation_auto` (one function):

- The outlines are looked at in several places along each piece (one per
  5 mm, 3 to 12 a piece; the middle of each piece only when the outlines
  have more than 64 pieces). At each place a vertical line 0.05 mm to
  either side of the outline, from 0.05 mm above the edge down to below
  the stock, is crossed with every picked body, each placed by its
  occurrence in the setup's work coordinates (a placement that is not a
  rigid motion or a mirror is refused). A side is the part when it starts
  in material or meets it within 0.05 mm of the edge's height; else it is
  open, with the first material it meets as its floor, or none (through).

- One side open: its floor, which must be met at the same height 0.15 mm
  from the edge too (level; a fillet or slope at the wall's foot is
  refused), gives `picked_floor`; an opening through gives the stock's
  bottom, `stock_cutout`. The open side must be the one the contour cuts
  (inside the outline for `inside`, outside for `outside`), else "The
  opening beside the picked edges is on the other side of the contour.
  Choose the other side, or set Bottom explicitly for this selection."

- The part on both sides (the lower edge of a wall, on a floor): the
  edge's own height, `picked_floor`.

- Every place must give the same depth (within 1e-6 mm), below the cut's
  top and not below the stock's bottom; the source is `stock_cutout` when
  all places cut through, else `picked_floor`. Otherwise, and when both
  sides are open: "Auto Bottom finds no single depth under the picked
  edges. Set Bottom explicitly for this selection."

- An open outline (one edge or an open chain) has no inside: cut
  `outside`, the tool runs on its side away from the part, the opening's,
  and takes the depth there; cut `inside`, it runs on the part's side and
  is refused with the other-side message. Each outline is checked on the
  side it is cut on, a flipped one (`flipped_outlines`) on its flipped
  side; a lone outline's own side decides, so a flipped exterior is no
  cut-out.

- On the Line, faces, sketch picks and mixed picks follow the general
  rules above; an explicit Bottom, the Drill's rule and saved operations
  without `auto_bottom_from_selection` are not affected.

### CAM: an operation's fields > Auto values of empty fields

`cam_operation_auto` gives the values a milling operation takes for its
empty fields, before anything is generated; the operation panels show
them as their Auto values. They are worked out by the code the toolpath is
computed with, so Generate, the toolpath preview and the post cut with
them. The design is unchanged.

```json
{"query": "cam_operation_auto", "setup": 1,
 "changes": {"kind": {"type": "pocket"}, "tool": 1,
             "inputs": [{"kind": "face", "body": "F1.b0", "face": "F2:bottom"}]}}
```

An entry is `{value, source}` in millimetres (work Z for the heights and
depths, millimetres per minute for the feeds, rpm for the spindle speed);
`source` is `set` for a value the operation sets. The fields and the
sources of their empty values:

## CAM: 2D Chamfer

`{"type": "chamfer_2d", "side": "outside" | "inside", "width",
"tip_offset", "clearance"}`, mills only ("A 2D Chamfer is cut on a
mill."):

- `cam_operation_auto` gives `chamfer_width`, `chamfer_tip_offset` and
  `chamfer_clearance` with the source `set`, `default`, `sharp_tip` or
  `flat_tip` (docs/cam.md "Operations").

## CAM: Deburr

- `cam_operation_auto` gives `deburr_width`, `deburr_tip_offset`,
  `deburr_min_angle` and `deburr_clearance` with the source `set`, `default`,
  `sharp_tip`, `flat_tip` or `ball`.

## CAM: Adaptive Clearing

**Moves between cuts** (in its kind):

- `no_engagement_feed` (No-Engagement Feedrate, a length per minute, more
  than 0): the feed of the ways from one cut to the next where the tool
  stays down, given to a way only when it cuts nothing (the first level
  replayed on the material, each way checked to remove none at the
  simulation's grid); the other ways and all cuts keep the cutting feed.
  Left out, the machine's maximum feed, never less than the cutting feed
  (`cam_operation_auto` gives it with the source `machine_max_feed`;
  older versions went at the cutting feed, so an older design's
  operation posts quicker once generated again). 0 or less is refused with
  "The No-Engagement Feedrate must be more than 0.". Passed to the engine
  as `adaptive.no_engagement_feed`.

**Ramps** (in its kind, with a helix entry, `entry` `{"kind": "helix"}`,
or for `ramp_clearance` a zig-zag `ramp` too):

- `min_ramp_diameter` (Minimum Ramp Diameter, a length, more than 0):
  where the helix into a closed area would have to be made smaller than
  this to fit it (or where the tool would plunge or ramp for want of
  room), the area is left uncut, the others are cleared and the
  operation's notes say so: "Left uncut: 1 area. The helix into this area
  cannot be made: the Minimum Ramp Diameter is … mm, and at most … mm fits
  here. Use a smaller tool or a smaller Minimum Ramp Diameter." With nothing else to clear, generating is refused in those words,
  the area's place given with the refusal and shown in the view (no
  coordinates in the words). Left out, a fifth of the tool's diameter, at
  most the helix itself (`cam_operation_auto` gives it). A helix asked for
  smaller than it is
  refused: "The helix is smaller than the Minimum Ramp Diameter: set a
  larger Helical Ramp Diameter.". Areas entered from outside the stock
  (Stock Contours) need no helix.

### CAM: Drill and holes > Drilling

`{"type": "drill", …}`:

- **Cycle Type** (`cycle`) picks the cycle; left out, `peck` and
  `chip_break` decide. `drill`: in one go (G81). `spot`: in one go, with
  `dwell` when given (G81 / G82). `dwell` (Counterboring): G82, refused
  without a `dwell` ("Counterboring dwells at the bottom: give it a
  Dwelling Period."). `peck`: full retract (G83). `chip_break`: partial
  retract (G73). `auto`: a spot drill tool spots; otherwise by depth over
  diameter, up to 1 in one go, up to 4 chip breaking, deeper full retract;
  `cam_operation_auto` gives its choice as `drill_cycle`.

### CAM: Drill and holes > The holes of a setup's bodies

- With a drilling, `operation` (the one edited) and/or `changes` (its
  fields as `cam_operation_edit` takes them; a new one's with `kind` and
  `tool`, as `cam_operation_auto`), the answer also has `drilled`:
  `{picked, added}` the ids of the holes it picks and its Hole Selection
  adds, or `{error}` with the rule's refusal, and its `fix` where one is
  known: `{bottom}` for a found blind hole too shallow, the deepest Bottom
  (work Z, rounded up to 0.01 mm) that keeps the tip in every found blind
  hole. The Drill panel offers it as a button.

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

## CAM: Trace

- `cam_operation_auto` gives `trace_line_width`, `trace_axial_offset` and
  `trace_depth` (below the line) with the source `set` or `default`, and
  `bottom` with the source `lines`, or `lines_by_line` as `{min, max}` when
  the lines differ.

## CAM: V-Carve

- `cam_operation_auto` gives `vcarve_start_depth`,
  `vcarve_sharp_corner_angle`, `vcarve_tolerance` and
  `vcarve_flat_stepover` with the source `set` or `default`; `step_down`
  has no Auto value (one pass).

## CAM: V-Carve Clearance

- `cam_operation_auto` of a V-Carve with a Flat Depth, a pointed V-bit
  and no V-Carve Clearance yet gives `vcarve_clearance_tool`
  (`{value: <tool number>, source: "offered"}`): the largest flat end
  mill of the setup's machine not wider than the V-bit. The speeds and
  feeds calculator works a V-Carve Clearance out as a pocket.

### CAM: Helical Bore > A Helical Bore's holes and their bottoms

- `cam_operation_auto` gives `bottom` as `{value, source}` (`blind_hole`,
  `stock_cutout`, `picked_floor`) or, for holes of different depths, `{min,
  max, source: "picks_by_hole"}`; and `bore_angle` (`default`, or `{source:
  "none"}` beside a `pitch`), `bore_pitch` (`angle`: what the angle gives
  in the widest hole) and `bore_finish_stock` (`default`).

### CAM: Thread Milling > A Thread Milling's worked out values

`cam_operation_auto` gives `thread_name` `{value, source, inside,
left_hand}` (`source` `model`, `table` or `set`), `thread_diameter`,
`thread_crest` (the diameter it starts from) and `thread_pitch`,
`thread_depth` (`thread` or `set`), `thread_passes` `{value, each, source}`
(`material` or `set`) and `bottom` (`thread`, `set`, or `{min, max, source:
"picks_by_hole"}`).

## CAM: Slope Finishing

Without a boundary it covers the bodies all over, to the tool's radius
round them. `direction` is climb or conventional along the walls,
`depths.bottom` the lowest the tool goes. The tool: a ball or bull nose
end mill; a flat end mill only with both `stepover` and `step_down` set.
`cam_operation_auto` gives `slope`, `cusp`, `stepover`, `step_down` and
`overlap` as they come out.

## The threads CAM reads from the design

- `thread_notice` of an operation of `cam_setups` and `cam_operations`, and
  among the `values` of `cam_operation_auto`: a `turn_thread` or a
  `thread_mill` whose thread is not the one the model has on its picks.
  `{message, changes}`; `changes` go to `cam_operation_edit` as they are and
  take the model's thread. They are left out where the operation cannot cut
  it (Threading and a thread of several starts). A fit is no difference: a
  typed diameter within 0.35 of the pitch. `cam_post` lists the message among
  its `warnings`.

```json
{"query": "cam_operation_auto", "setup": 1, "operation": 4, "changes": {}}
```

## CAM: Inlay

- `cam_operation_auto` gives `inlay_bottom_gap`, `inlay_surface_gap`,
  `inlay_border_width` and `inlay_side_clearance` beside the V-Carve's
  values.

## CAM: Texture

- `cam_operation_auto` gives each value as `texture_min_depth`,
  `texture_max_depth`, `texture_min_length`, `texture_max_length`,
  `texture_max_overlap`, `texture_variation`, `texture_angle` and
  `texture_boundary_offset`.
