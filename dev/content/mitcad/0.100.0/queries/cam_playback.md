{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_playback",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_playback.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_playback.json)

CAM: posts, machines and tool libraries

## Upstream example (not replay-verified)

```json
{
  "at": {
    "done": 120,
    "fraction": 0.5
  },
  "query": "cam_playback",
  "setup": 1
}
```

## Native reference text

CAM: posts, machines and tool libraries

| Query | Fields | Result |
|---|---|---|
| `cam_playback` | `setup`; `at` (`{done, fraction}`: the moves of the program cut and the share of the next; the end when left out); `session` (the one the caller has); `operations` (ids: some of the setup's, as `cam_post` takes them; a session of their own) and `start` (`earlier`, the default: from the stock the operations left out before the last one chosen leave, as Post takes them as cut; `raw`: from the raw stock), `after` (ids, as `cam_post`), the first answer's `selection` `{operations, start, earlier, earlier_cut}`; `resolution`, `max_nodes`, `tolerance` as `cam_simulate` takes them; `per_mm` (a milling setup: the units a millimetre `heights` and `runs` are given in, 1 to 1000000; 1000, micrometres, when left out; `initial` is always in micrometres) | A new session (`session` left out, not the model's, or the design changed): `{session, full: true, setup, work, grid, moves, operations: [{id, name, first, moves}], initial, heights, part, remaining, rapid_cuts (with `index`, the move's in the program), loose_pieces (as `cam_simulate`'s, with `index`, the last move of the operation that frees the piece; not among `problems`, they hold no post), removed, keyframes: {count, interval, bytes}, at, tip}`; within it `{session, full: false, runs, at, tip}`, `runs` the nodes changed since its last answer (`0, -n` for unchanged). The stock is what a straight run to the place cuts, bit for bit; the session is built once (keyframes every 32 moves within 256 MB), reports progress and stops on cancel (docs/cam.md "Simulation playback"). A lathe setup (two axes, as `cam_timeline`): `turning: true`, `section` (the nodes' Z), `initial` and `heights` as `{inner, outer}` radii runs, `runs` the same way, `left`, `left_at`, `gouges`, `rapid_cuts` (`{message, operation, at}`), `zones` and `turret` per operation as `cam_simulate` gives them; the end is `cam_simulate`'s turned stock to the bit. Its `problems` are what the post gate checks ([CAM: the post gate](#cam-the-post-gate)) |

## CAM: Deburr

- A `lollipop` (no `tip_offset`) or a `dovetail_mill` breaks the edges
  underneath instead, from below: the lower rims of through holes, down the
  hole's middle, and what it reaches from beside the part. The tool needs a
  `neck` (or a shank narrower than its head), which says how far it reaches.
  Nothing is assumed cut: a way down through what the setup's stock still has
  after its earlier operations is left out and told, and so is one whose head
  would go into stock left on a wall, and an edge with stock under it. The
  notes say how far the tip goes below the part; where that is into the
  machine's table (its `position` and the setup's `placement` given),
  `cam_playback` has a problem of `kind` `table`, which holds a checked
  `cam_post`.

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

### CAM: posts, machines and tool libraries > CAM: Post Process of chosen operations

`cam_timeline` and `cam_playback` take the same `operations`. The app: an
operation's Browser row has Post Process… (the operations of its setup
selected with it, else it alone; app/COMMANDS.md "The CNC group").

### CAM: posts, machines and tool libraries > CAM: Split output by tool

- **`after`** (`cam_post`, `cam_playback`; with `operations` only): the
  operations that have run before the program, in place of the setup's
  earlier ones. The program's name counts them and the check starts from
  the stock they leave.

### CAM: posts, machines and tool libraries > CAM: the post gate

`cam_post` takes `check` (true: a milling program is checked first as
Simulate checks it, on the grid of `resolution` and `max_nodes` as
`cam_playback`'s; Post Process asks for it) and `write_anyway` (never the
default).

- Checked with problems: `{blocked: true, message, checks}`, no `text`
  ("Not written: Simulate finds a problem in this program. Fix it, or write
  it anyway."), `checks` as `cam_playback`'s `problems`.

- **A rack changer's own moves** (`tool_changer` of `kind` `macro`): read
  back from the program as posted and checked against the setup's
  fixtures, the machine's keep-out zones and the stock, with the travel
  after each change. A contact is a problem of `kind` `tool_change` in
  `checks` and in `cam_playback`'s `problems`: `message`, `operation` (the
  one the change is for), `move` 0, `index` and `last` (its first move in
  the program), `at`, and `change` (`{step: unload | load, line}`, the line
  in the changer's list from 1, or `{step: travel}`). The checked `cam_post`
  answer and `cam_playback`'s first one then have `spatial_checks_skipped`:
  true when the setup has no `placement`, and nothing of the changer was
  checked. `tool_changes_not_checked` says why in words, for that and for a
  program with a line the check does not follow. It also says, beside the
  contacts found, before which operations some of the changer's moves were
  not checked and why, a line (`\n` between) for each reason: the program's
  first way to the rack, before it gives X and Y; the way there after manual
  G-code; a line of the changer's that homes, probes, changes the tool (T
  alone too, on RepRapFirmware, MillenniumOS and RichAuto DSP; not `T1 P0`
  on the first two, which runs no macro) or calls a subprogram. Without the field every one of the changer's moves was
  checked. None of these holds the program. With a manual or a controller's changer there are no such
  problems and neither field. `cam_generate` does not check tool changes.

## CAM: tool shapes, holders and fixtures

| Query | Fields | Result |
|---|---|---|
| `cam_tool_shape` | `tool` (as `cam_tool_put`'s) | `{tool, back_angle, insert, holder, nose_radius_from_code, outline: {insert, holder}}`: the tool as `cam_tool_put` would keep it, resolved by the same rules and refused in the same words; for a turning tool or boring bar with an insert, its back angle (180 − approach − tip, degrees: the steepest wall falling towards the chuck it can follow down without its trailing edge cutting the wall behind it), the codes as read (`insert`: `{text, shape, shape_name, tip_angle, clearance, edge_length, inscribed_circle, thickness, nose_radius}`, `holder`: `{text, bar, clamping, shape, style, approach_angle, hand, size}`, null without a code), whether the nose radius is the insert code's, and the outline of the insert and of its holder as `[x, z]` polygons from the controlled point: a boring bar below the axis (the bore's side), a left-hand tool towards −Z ([CAM: a turning tool's insert and holder](#cam-a-turning-tools-insert-and-holder)). For a grooving, parting or threading tool `tool` and `outline`: its insert and holder from the same point (a grooving or parting insert's corner towards the chuck, a threading insert's tip), to size in the insert's width and corners or the thread's angle and tip, the depth of cut and the holder's size, the rest in usual proportions; right hand, or left hand when the part number (without one, the name) starts with a left-hand holder's or insert's code such as MGEHL, SEL or 16EL. For a turning tool or boring bar without an insert only `tool`, and for a milling tool `profile`: its revolved outline as `[r, h]` points in millimetres from the tip up (tip, neck, shank; null for a router bit), `tool_holder`: its holder of the holder library as `cam_holders` gives it (null without one) and `holder_note`: a shank outside what the holder grips ("BT40-ER16-70 grips shanks of 1 to 10 mm, not 12 mm.") or a holder named in words ("Shrink fit is not in the holder library: the simulation draws the machine's spindle nose above the tool."), null otherwise. Nothing is kept, and the design is unchanged |
| `cam_lathe_code` | `code` | `{code}`: what the holder's or insert's code of a grooving, parting or threading tool says, or both with a semicolon between them (docs/cam.md "Standard tool libraries and tool cribs"): `{kind ("grooving", "parting", "threading"), hand, inside, size (the shank or the bar), width, nose_radius, min_bore, angle, full_profile, pitch}` in mm and degrees, what the codes do not say left out; null when it is no such code or the two do not go together. `MGEHR 2020-3`, `MGIVR 2520-3`, `SPB26-3`, `SMBB2026`, `SER 2020K16`, `SNR0016Q16`, `MGMN300`, `MRMN300`, `SP300`, `16ER AG60`, `16ER 1.5 ISO`, `16IR 14 W` are read. A parting insert's `width` is its real one (`SP200` 2.2, `SP300` 3.1, `SP400` 4.1 mm); another size and a blade alone (`SPB26-3`) give none. Turning tools' and boring bars' ISO codes are read by `insert` of `cam_tool_put` |
| `cam_tool_bodies` | `setup` | What Simulate's player draws for each operation's tool: `{setup, operations: [{id, tool, body}]}`. `body` of a milling tool: `{kind: "mill", profile, flute_length, stick_out, holder, spindle}`: its revolved outline (`[r, h]` mm from the tip up, as `cam_tool_shape`'s `profile`), its holder of the holder library as `cam_holders` gives it (its outline from the holder's nose, which sits at the stick-out) or null (a holder of the user's own: `{name, profile, gauge_length, nose_length, own: true, mesh: {vertices, triangles}}`, its picture the part's mesh as flat lists, `[x, y, h]` per vertex up from the nose's face, and no spindle nose), and without one the machine's spindle nose `{diameter, length}` (null when the machine has none). A turning tool or boring bar: `{kind: "turn", outline: {insert, holder}, inside, thickness, holder_size}`: the outlines as `cam_tool_shape`'s (`[x, z]` from the controlled point; an 80° insert in a 95° holder without codes), the insert's thickness (its code's, else 4.76 mm) and the holder's size (the tool's diameter). A grooving, parting or threading tool the same way from its own values. An operation whose tool is not in the library: null. Refused without a machine. Nothing is computed but the outlines |
| `cam_holders` | `name` (optional), `all` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The holder library (docs/cam.md "The holder library"): `{holders, tapers, systems, max_gauge_length}`: the common holders, each `{name, taper, system, kind ("collet_chuck", "drill_chuck"), gauge_length, grips: [min, max], nose_length, profile}` (`profile`: the revolved outline, `[r, h]` mm from the holder's nose up to the gauge line, starting and ending on the axis), the tapers `{name, flange_diameter, flange_height, systems: [{name, min_gauge_length}]}` and the nose systems `{name, kind, nose_diameter, nose_length, grips}`. With `name` (`BT40-ER32-70`, any spelling): `{holder}`, the holder it makes; refused in words when the library cannot make it ("A BT40 ER32 holder needs a gauge length of 63.5 to 400 mm.") or the name is not written as taper, system and gauge length. `cam_tool_put` keeps such a name as the library writes it and refuses one the library cannot make ("Tool 1: The holder library has no ER50 on BT30: …"); any other holder name is kept as given. `own`: the holders of the user's own saved from bodies, the design's, the project's library's and the user's library's, one of a name, each `{name, id, gauge_length, diameter, in_design, library ("design", "project" or "user"), path}` (`all`: every one, a library's with `shadowed`, `revision` and its `profile`); `own_folder`: the user's library's holders folder (`cam/holders`, made when the first is saved; null without a user library); with `name` one of them is given first (`{holder: {name, profile, gauge_length, own: true}}`, the name case and spaces free) |
| `cam_holder_from_body` | `body`, `deviation` (optional, mm) | `{name, gauge_length, diameter, outline, triangles}` (Save as Holder…): the holder a body makes, modelled as it sits in the spindle (its axis on Z, the gauge line on the XY plane, the holder down along −Z; one drawn standing nose up on XY is turned over): `outline` its revolved outline below the gauge line, `[r, h]` mm up from the nose's face, starting and ending on the axis; `name` the body's. Meshed within `deviation`, else the finest of 0.01 to 0.2 mm whose mesh has at most 20,000 triangles. Refused in words when nothing is below the gauge line, it is not round about Z, or its mesh has more than 100,000 triangles. The design is unchanged |
| `cam_table` | `setup` | The table of a milling setup's machine as Simulate draws it: `{setup, table}`, `table` null when the machine has none, else `{kind, origin, placed, boxes, holes, hole_diameter, counterbore, mesh}` in the setup's work coordinates (mm): `kind` "t_slot", "grid_plate", "bed" or "part"; `origin` the top's front left corner; `placed` "position" (the table's `position` and the setup's `placement` both known) or "under_stock" (centered under the stock, touching its bottom); `boxes` its material as `{min, max}`; `holes` a grid plate's, `{name, at: [x, y]}`, named by column letter and row number ("A1" front left); `hole_diameter` and `counterbore` (`[diameter, depth]`) or null. `mesh` a part file's own shape (its `boxes` empty): `{vertices, triangles}`, or null. Nothing is checked against the table |
| `cam_table_from_file` | `path`, `up` ("z", the default, "y" or "x": the axis that is up in the file) | The table a part file makes (docs/cam.md "The machine's table"): `{table, bodies, triangles}`, `table` as a machine's `table` with `kind` "part", `file` (the file's name), `size` and `mesh` (`{vertices, triangles}`, base64 of little-endian f32 and u32), its top's front left corner the origin. Reads a MitCad design or a STEP, IGES, BRep, STL or OBJ file; refused in words when the part has no flat face looking up or too much detail |
| `cam_fixtures` | `setup` | A milling setup's fixtures as Simulate draws them (the setup's `fixtures`, a list of bodies as its `bodies`): `{setup, fixtures: [{body, name, mesh: {vertices, triangles}}]}`, `name` as the findings name it (its component's placement, "Vise:1", else the body's name), the mesh as flat lists in the design's coordinates (mm). The tools are checked against them by `cam_generate` (`findings` of `kind` "fixture") and `cam_playback` (`problems` of `kind` "fixture"), each with `message`, `operation`, `move` and `at`; no toolpath and no program depends on them |
| `cam_fixture_library` | `name` (optional), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The user's fixture library (docs/cam.md "The fixture library"): `{folder, fixtures: [{name, path}]}`, the design files of `cam/fixtures` in the user's CAM library by name. With `name` (case and spaces free) also `fixture`: `{name, min, max, bodies: [{name, mesh: {vertices, triangles}}]}`, its visible bodies in its own coordinates (mm); refused in words when there is none or it cannot be read |
| `cam_templates` | `template` (optional, an id), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The user's CAM templates (idea C1, docs/cam.md "Templates"): `{folder, templates: [{id, name, description, kind: operations \| setup, operations, made_on, version, path}], problems}`, the files `cam/templates/<id>.json` of the CAM library's folder, by name; with `template`, also `template`: its summary with `operations: [{name, kind, tool, picks: stock \| holes \| needs_picks \| none}]`, `tools: [{number, name, words}]`, `setup` and `machine` |
| `cam_template_plan` | `template`, `setup` (the setup its operations would go into; none for a setup's template), `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | What `cam_template_insert` would do, nothing changed (idea C1): `{template, machine_added, tools: [{tool, name, words, same} or {tool, name, words, make_number, closest: [{number, name, words, differences, warnings}]}], operations: [{name, kind, tool, picks, holes_found, holes_error}]}`: per template tool the machine's same tool (cutter, holder, stick-out), else the number the exact tool would get and the closest tools with what differs and what may crash or cut otherwise; per operation what it picks on this part (`needs_picks`: the user picks again; `needs_operation`: the operation it follows, a V-Carve Clearance's V-Carve, is not in the template and is chosen again) and `already_drilled` where that is ticked. `manual_code: [{name, after, lines}]`: a setup's template's manual G-code, `after` the operation's name or null at the start; `tool_change`: `{unload, load}`, the lines of the changer of a machine that comes along, else null |

## CAM: the Sanity Check

| Field | Meaning |
|---|---|
| `setup` | the setup |
| `design`, `version`, `labels` | as `cam_setup_sheet`'s; `cam_setup_sheet_labels` lists the report's words too |
| `resolution`, `max_nodes` | the stock's grid, as `cam_playback`'s |
| `leftover`, `tolerance` | Simulate's Leftover Stock and Tolerance (mm); left out, the operations' stock to leave when they all leave the same (else 0), and 0.05 |
| `reviewed` | the `reviewed` of an earlier answer: the program to compare with |
| `posted` | the file saved since: `{file, text or error, dialect, label, units, operations, copies}`, `operations` and `copies` only when some were posted; `files` (how many) for a program split by tool |
