{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_operation_auto",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cam_operation_auto.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cam_operation_auto.json)

CAM: the values of a milling operation's empty fields

## Native reference text

CAM: the values of a milling operation's empty fields

| Query | Fields | Result |
|---|---|---|
| `cam_operation_auto` | `setup` (id or name), `operation` (the id of the operation edited; a new one when left out), `changes` (the fields of `cam_operation_add`'s `operation`, a new one's with `kind` and `tool`; of `cam_operation_edit` for an edited one) | `values`: `{field: entry}` for the fields that can be worked out now |

## CAM: the Auto Bottom of an operation before it is kept

The `cam_auto_bottom` query gives the depth a milling Contour or Drill
cuts to with its Bottom left empty, as Generate, the toolpath preview and
the post resolve it (see "Automatic bottom for milling Contour and Drill"
in the CAM section), for an operation that is not added or changed yet:
the operation panels show the same depth in the empty Bottom field, read
with `cam_operation_auto` (mitcad#2813, below). Nothing is changed.

## CAM: the values of a milling operation's empty fields

The query `cam_operation_auto` gives the values a milling operation takes
for its empty fields, before anything is generated; the operation panels
show them as their Auto values. They are worked out by the code the
toolpath is computed with, so Generate, the toolpath preview and the
post cut with them. The design is unchanged.

```json
{"query": "cam_operation_auto", "setup": 1,
 "changes": {"kind": {"type": "pocket"}, "tool": 1,
             "inputs": [{"kind": "face", "body": "F1.b0", "face": "F2:bottom"}]}}
```

An entry is `{value, source}` in millimetres (work Z for the heights and
depths, millimetres per minute for the feeds, rpm for the spindle speed);
`source` is `set` for a value the operation sets. The fields and the
sources of their empty values:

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

## Adaptive Clearing's Both Ways and the Ramp settings (GitHub #1254)

- **Helical Ramp Diameter:** an `entry` `{"kind": "helix", "diameter",
  "angle"}` gives the helix by the diameter of the circle the tool's
  center follows (a length, more than 0, else refused with "The Helical
  Ramp Diameter must be more than 0."). It is taken in place of
  `radius` when both are given; the engine still takes the radius, half
  of it, so a `diameter` cuts what half of it as a `radius` cuts. A
  design with `radius` loads and cuts unchanged. The Pocket, Adaptive
  Clearing and 3D Roughing panels write `diameter` (the Contour and Rest
  Machining keep `radius`), so an edit there turns a saved radius into
  the equal diameter: a plain value doubled in its unit (`"1.5 mm"` gives
  `"3 mm"`), an expression kept and doubled (`"hr"` gives `"(hr) * 2"`).
  `cam_operation_auto` gives `helix_diameter` beside `helix_radius`, each
  given or worked out from the tool (half and a quarter of its
  diameter).

## CAM: setups, operations and machines

- **Operations:** `kind` `{"type": "facing"}`, `{"type": "contour",
  "side": "outside" | "inside" | "on"}`, `{"type": "pocket"}`, `{"type":
  "drill", "peck", "chip_break", "canned_cycle"}`, `{"type": "adaptive",
  "max_engagement" | "optimal_load", "transition_type", "min_cutting_radius", "no_engagement_feed", "lift_height"}` (mitcad#2824), `{"type":
  "rest", "from_tool", "source"}` (`source` below), `{"type": "chamfer_2d", "side": "outside" |
  "inside", "width", "tip_offset", "clearance"}` (2D Chamfer: lengths, the Chamfer Width more
  than 0, 0.5 mm when left out; the Chamfer Tip Offset 0 or more, left out 0.5 mm for a sharp tip
  and 0 for a flat one; the Chamfer Clearance 0 or more, 0 when left out; Contour's inputs,
  `flipped_outlines`, `lead` and `tangential_extension`; no `depths.bottom`, `depths.step_down`,
  `stock_to_leave` or ramp or helix `entry`; mills only; `cam_operation_auto` gives
  `chamfer_width`, `chamfer_tip_offset` and `chamfer_clearance` with the source `set`,
  `default`, `sharp_tip` or `flat_tip`; docs/cam.md "Operations"); `tool` the number in the setup's machine's
  library (generating refuses a cutter the kind does not take: a flat
  or bull nose end mill, Drill any; a contour with `side` `on` also an
  engraving cutter or a chamfer mill, its tip on the outlines,
  mitcad#2589; a 2D Chamfer only these); `inputs`: `{"kind": "stock"}`, `{"kind": "face", "body",
  "face"}` (a planar face level with the work plane: its loops at its
  height), `{"kind": "region", "sketch", "region"}` (a sketch profile),
  `{"kind": "edges", "body", "edges"}`, `{"kind": "curves", "sketch",
  "curves": ["c3"]}` (the sketch's curves by id; a sketch text's id is
  refused with `A CAM operation cannot follow a sketch text: Explode Text
  turns it into sketch curves to pick instead.`, any other name that is
  no curve's id with `An input of sketch curves names the sketch's curves
  by their ids, as the sketch query lists them.`, neither naming an id,
  mitcad#2588, `text_outline_2588_tests`; `sketch.explode_text` makes a
  text curves),
  `{"kind": "point", "at"}` (a hole: a point
  reference or a cylindrical face's axis), each but the stock with its
  `occurrence` (above); `depths` `{top, bottom,
  step_down}`, `heights` `{clearance, retract}`, `cutting` `{spindle_rpm,
  feed, plunge_feed}` (the tool's where left out), `stepover`,
  `stock_to_leave`, `axial_stock_to_leave` (Axial (floor) Stock
  to Leave, on Contour, Pocket, Adaptive Clearing and Rest Machining: the bottom cut
  this much higher, the floor left for a finishing pass; not below 0, and
  refused when it reaches the top; none: 0, the bottom as it is),
  `stock_contours` (Stock Contours, a Pocket's or an Adaptive
  Clearing's, true or left
  out: each picked area is cleared out to the setup's stock box where the
  part drops away beside it. Its outline is read against the setup's
  part: a stretch the part rises beside is a wall, one where it drops
  away is open. Open all round, it is the floor round bosses: the islands
  the part stands in (a hole going down is cut over) are cleared round out
  to the stock, every such area's in one; with walls and open stretches it
  is an open pocket, its open side run out past the stock by
  `extension_method`; with no open stretch an ordinary pocket. Cleared
  from the outside in: loops at the offsets from the walls and islands,
  the farthest first, cut off a millimetre and the tool's radius outside
  the stock and joined round that edge; every depth starts with a plunge
  in the air outside the stock, the tool staying down between loops
  through what is cut, the walls last. Adaptive Clearing clears the
  same areas from outside in by its fronts: the material is the area
  inside the stock box, the tool's center may go out to a millimetre and
  its radius past it, and the fronts grow in from where the tool is clear
  of the stock (no helix; the entry a plunge there whatever `entry`
  says), so every depth starts in the air outside the stock; where it
  goes up between fronts it comes down on ground already cut at that
  depth, and the finished toolpath is checked for it (refused with "Stock
  Contours: the tool would come down onto uncut stock in this area. Clear
  it with a Pocket instead." otherwise, the place shown); finishing loops wholly clear of the
  stock are left out; refused too where the area falls apart inside the
  stock box. Refused with the boss areas at
  different heights and no bottom, with no boss nor wall at all, where the
  part stands above the bottom inside an open area but its islands, and
  where an extension runs back into the pocket, crosses its walls or the
  other end's), `extension_method` (Extension Method, with
  `stock_contours`: `tangent` (left out) runs the open side's ends on
  along the walls' ends, `closest_boundary` straight to the nearest side of
  the stock, `parallel` square to the open side), `stock_offset`
  (Stock Offset, a length, with `stock_contours`: how much
  farther outside the stock the tool comes down and the outermost cuts
  start, both for the Pocket and Adaptive Clearing; left out 0, below 0
  refused). A Pocket's or Adaptive Clearing's `inputs` may also be edges
  or sketch curves (Pocket Selection by a chain): a closed chain
  is an area as a face's outline is; an open chain is an open pocket,
  its stretches the walls and the straight way between its ends the open
  side, run out past the stock by `extension_method` and cleared from
  outside the stock in; it needs `stock_contours` (refused in words
  without it), and Rest Machining refuses one,
  `direction` (`climb`, `conventional`), `spindle`
  (`cw`, `ccw`), `coolant` (`off`, `flood`, `mist`, `air`), `entry`
  (`{"kind": "plunge"}`, `{"kind": "ramp", "angle"}`, `{"kind": "helix",
  "radius", "angle"}`), `tabs` `{count, width, height}` (contours), `lead`
  `{radius, linear, kind}` (`linear`: the Linear Lead-In Distance, none
  0; `kind` `arc` (default), `perpendicular` or `straight`, LK5a),
  `lead_out` (a Contour's or 2D Chamfer's lead out of its own, the same
  fields; none: Same as Lead-In), `entry_positions` (a Contour's or 2D
  Chamfer's Entry Positions: `point` inputs; Generate's operation `notes`
  says when one is not used), `tangential_extension` (a Contour's, mm; see [A Contour
  beside an open outline](commands.md#a-contour-beside-an-open-outline-mitcad3016)),
  `flipped_outlines` (a Contour's outlines cut on the other
  side of their line, by number:
  [A Contour's outlines each on its own side](commands.md#a-contours-outlines-each-on-its-own-side-mitcad3018)),
  a Contour's finishing (the Passes heading, mitcad#3020):
  `finishing_passes` `{count, stepover}` (Multiple Finishing Passes:
  `count` passes in all, 1 to 100, `stepover` (more than zero) apart from
  the outermost in, the last at the wall, each outline on its own side;
  a pass an inside outline has no room for is left out for that outline,
  the wall pass must fit; more than one pass is refused on the line and
  with holding tabs; with a ramp down the contour each pass ramps down,
  its laps going down at the ramp's feed or the cutting feed, the last
  pass's too, and only the last pass's level lap at the bottom, its
  repeat, overlap and leads at `finish_feedrate`, mitcad#3109),
  `finish_feedrate` (the last pass's feed, more than zero; the cutting
  feed when left out), `repeat_finishing_pass` (the last pass round a
  closed outline twice), `finishing_overlap` (how far the last pass runs
  on past its start round a closed outline, zero or more, short of the
  first tab; such a cut goes up to the retract height and back over its
  start between depths; open outlines ignore the repeat and the
  overlap); refused on other operations; left out or null, the toolpath
  is the one made without them, a Contour's depths:
  `finishing_stepdowns` `{count, stepdown}` (Finishing Stepdowns and
  Finishing Stepdown: the last `count` depths, 0 to 100, `stepdown`
  apart; the depths above them even at the step down; not deeper than the
  cut), `finish_only_at_final_depth` (the last finishing pass once, at the
  bottom; needs two or more finishing passes), `order_by_depth` (every
  pass at one depth before the next depth), `suppressed`. **Defaults:** the top is the stock's top;
  the bottom is the parts' top for facing and a pocket face's or profile's
  height for the clearing operations. Milling Contour and Drill resolve
  an empty bottom as described below. The step down is the smaller of the
  tool's flute length and diameter (drilling: the flutes, or a diameter per
  peck); the clearance
  the setup's safe height above the stock and the retract 2 mm above the
  top. Arcs about the tool axis stay arcs (G2/G3).
