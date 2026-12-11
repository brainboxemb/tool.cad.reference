{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_generate",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/cam_generate.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/cam_generate.json)

CAM: setups, operations and machines

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/cam_generate.json)

## Native command JSON Schema

Computes the toolpaths of a setup (every setup when left out) and records each operation's fingerprint. Result: setups (each with its operations' state, cut\_length, duration, moves and error, resolved\_bottom and bottom\_source for milling contours and drilling, optional warnings, and the machine check's findings). Its reference: model\_reference \{"command": "cam\_generate"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "cam_generate" ` | Yes |  |  |
| ` setup ` | ` integer \| string ` | No | The setup; every setup when left out: its id (a number) or its name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "cam_generate"
  },
  {
    "cmd": "cam_generate",
    "setup": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Computes the toolpaths of a setup (every setup when left out) and records each operation's fingerprint. Result: setups (each with its operations' state, cut_length, duration, moves and error, resolved_bottom and bottom_source for milling contours and drilling, optional warnings, and the machine check's findings). Its reference: model_reference {\"command\": \"cam_generate\"}.",
  "examples": [
    {
      "cmd": "cam_generate"
    },
    {
      "cmd": "cam_generate",
      "setup": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "cam_generate"
    },
    "setup": {
      "description": "The setup; every setup when left out: its id (a number) or its name",
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "required": [
    "cmd"
  ],
  "title": "cam_generate",
  "type": "object",
  "x-mitcad-restrictions": [
    "Toolpaths are not saved; the cam_toolpaths and cam_post queries compute them again.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

CAM: setups, operations and machines

| Command | Fields | Result |
|---|---|---|
| `cam_generate` | `setup` (every setup when left out) | `{"setups": [{id, name, operations: [{id, name, state (up_to_date, failed, suppressed), cut_length (mm), duration (minutes), moves, error}], findings, spatial_checks_skipped, error}]}`; undo `Generate Toolpaths` when a fingerprint changed |
| `cam_generate` | `setup` (every setup when left out) | `{"setups": [{id, name, operations: [{id, name, state (up_to_date, failed, suppressed), cut_length (mm), duration (minutes), moves, error}], findings (the machine check's; then per operation whose rapids cut the uncut stock when it runs on its own, LK0: `{kind: alone, message, operation (index in the program), move, at}`), error (the setup's own: its work frame, or no machine)}]}`; undo `Generate Toolpaths` when a fingerprint changed; an operation's failure stays in `cam_setups` until its inputs change (mitcad#2841) |

## CAM: live tools on the sub-spindle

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

- **An operation on the main spindle after the sub-spindle's** (its
  first not suppressed one): `cam_generate` refuses it (`state`
  `failed`, `error` "It is on the main spindle after the sub-spindle's
  operations: move it before them.") and computes the others;
  `cam_setups` and `cam_operations` give it a `problem` with the same
  words; `cam_post` and `cam_simulate` refuse the setup with it
  ("Turn Facing 3: It is on the main spindle after …").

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

## CAM: Adaptive Clearing's maximum engagement, no stepover

- **`{"type": "adaptive", "max_engagement"}`:** the largest arc of the
  tool's circumference in the material, in degrees (a value or an
  expression, as the other CAM angles), more than 0 and less than 180.
  Left out (and not written then, so older designs read and write as
  before) it is the engine's 45. `cam_generate` passes it to the
  engine's adaptive pocket (`adaptive.max_engagement`); it is one of the
  operation's values, so a parameter's rename rewrites it and its value
  counts in the toolpath's fingerprint. `cam_operation_add` and
  `cam_operation_edit` refuse a value outside the range with "The
  maximum engagement must be more than 0 and less than 180 degrees."
  (an expression whose parameter later takes it out of the range fails
  its generation with the same words). A design file is read without
  this check, so a value out of range never keeps its CAM from opening.

- **`{"type": "adaptive", "optimal_load"}`:** Optimal Load, the
  engagement set as a width of cut (mm, a value or an expression, as
  the other CAM lengths): the width of a straight cut with that arc, so
  `cam_generate` passes the engine `acos(1 - 2 optimal_load / D)`
  degrees for the operation's tool of diameter `D` (1.2 mm, 10 % of a
  12 mm tool, is about 37 degrees). Left out it is not written.
  `cam_operation_add` and `cam_operation_edit` refuse one not more than
  0 or not less than the tool's diameter with "The Optimal Load must be
  more than 0 and less than the tool's diameter." (generation too, when
  the tool or a parameter later takes it out of range), and one given
  with `max_engagement` with "Set the Optimal Load or the Maximum
  Engagement, not both."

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

## CAM: Duplicate an operation

`cam_operation_duplicate` `{operation}` → `{"operation": id}` puts a copy
of an operation right after it in its setup, to change and use again:

- It is not generated yet (`not_generated`) until the next
  `cam_generate`, which computes it from its own values.

## Auto Bottom of a contour on picked edges

A milling Contour with side `inside` or `outside`, every input of kind
`edges` (closed outlines, and since mitcad#3351 open ones too), an empty
`depths.bottom` and
`auto_bottom_from_selection: true` resolves its Bottom from the opening
beside the edges, the same in `cam_generate`, the toolpath queries,
`cam_auto_bottom` and `cam_operation_auto` (one function):

- The outlines are looked at in several places along each piece (one
  per 5 mm, 3 to 12 a piece; the middle of each piece only when the
  outlines have more than 64 pieces). At each place a vertical line
  0.05 mm to either side of the outline, from 0.05 mm above the edge
  down to below the stock, is crossed with every picked body, each placed
  by its occurrence in the setup's work coordinates (a placement that
  is not a rigid motion or a mirror is refused). A side is the part
  when it starts in material or meets it within 0.05 mm of the edge's
  height; else it is open, with the first material it meets as its floor,
  or none (through).

- One side open: its floor, which must be met at the same height
  0.15 mm from the edge too (level; a fillet or slope at the wall's foot
  is refused), gives `picked_floor`; an opening through gives the stock's
  bottom, `stock_cutout`. The open side must be the one the contour cuts
  (inside the outline for `inside`, outside for `outside`), else "The
  opening beside the picked edges is on the other side of the contour.
  Choose the other side, or set Bottom explicitly for this selection."

- The part on both sides (the lower edge of a wall, on a floor): the
  edge's own height, `picked_floor`.

- Every place must give the same depth (within 1e-6 mm), below the cut's
  top and not below the stock's bottom; the source is `stock_cutout`
  when all places cut through, else `picked_floor`. Otherwise, and when
  both sides are open: "Auto Bottom finds no single depth under the
  picked edges. Set Bottom explicitly for this selection."

- An open outline (one edge or an open chain, mitcad#3351, GitHub
  mitcad/Mitcad#1132) has no inside: cut `outside`, the tool runs on its
  side away from the part (GitHub mitcad/Mitcad#1027), the opening's, and
  takes the depth there; cut `inside`, it runs on the part's side and is
  refused with the other-side message. Each outline is checked on the side
  it is cut on, a flipped one (`flipped_outlines`, mitcad#3018) on its
  flipped side.

## CAM: setups, operations and machines

- **Out of date:** `cam_generate` records in each operation that computes
  the fingerprint of its inputs (`generated`: its definition and its
  setup's but the setup's eye and the values as typed, its tool, the
  work frame and stock, its values as evaluated now, the versions of the bodies and sketches it
  reads and where their occurrences place them). The queries
  give each operation's `state`: `up_to_date`, `out_of_date` (the
  fingerprint differs: the model or the operation changed),
  `not_generated`, `suppressed`, or `failed` with its `error` while the
  last Generate's failure holds for its inputs (mitcad#2841, its own
  section). Toolpaths are not saved.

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
