{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_timeline",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_timeline.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_timeline.json)

CAM: posts, machines and tool libraries

## Upstream example (not replay-verified)

```json
{
  "query": "cam_timeline",
  "setup": 1
}
```

## Native reference text

CAM: posts, machines and tool libraries

| Query | Fields | Result |
|---|---|---|
| `cam_timeline` | `setup`; `operations` (ids; the whole setup when left out, as `cam_post` takes them) | `{setup, work_offset ("G54"…), machine_origin ([x, y, z] or null: machine = work + it), rapid_feed, total (s), tool_changes, operator_stops, operations: [{id, name, tool: {number, name}, spindle_rpm, start, link, duration, moves: [[start, duration, kind, feed, x, y, z]]}], events: [{kind: retract (z) / tool_change (tool, name, previous, change: manual/controller/program) / spin_up (rpm) / park, start, duration}], tools: [{number, name, duration, operations}]}`, with `earlier_left_out` for a selection of operations. Seconds to the µs; move kinds `rapid`, `line`, `plunge`, `arc`; work coordinates. An operation's `duration` (its moves after the first) is `cam_generate`'s, its `link` the first rapid from where the tool was (after a tool change: from above its first point at the safe height); no acceleration, tool changes 0 s (docs/cam.md "Simulation timeline"). A lathe setup (two axes; live tools and the sub-spindle refused in words): `turning: true`, `machine_origin` null, moves at `[x radius, 0, z]` with kinds `rapid`, `line`, `arc`, `thread` and two more columns `rpm`, `per_rev` (null for a rapid), feeds per revolution timed at the spindle's speed of the move, events `reposition` (`to`, the tool change position) before each tool change and at the end, the turret's change `controller`. Refused without a machine or while an operation fails |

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

### CAM: toolpath patterns and Sort by Tool > Sort by Tool

Result: `changed`; `seconds_before` and `seconds_after` (when it changed:
the program's run time as `cam_timeline` gives it, before and after);
`tool_changes` and `tool_changes_before` (each time the tool is not the
one before, the first counted); `kept`: each operation left apart from the
others of its tool, with `after` (the operation it stays after) and `why`
(`cuts_there`, `rest`, `manual_code`, `suppressed`, `rest_previous`).

## CAM: the setup sheet

`cam_setup_sheet` gives a setup's sheet for the operator as one HTML page
to print, `{title, html}` (docs/cam.md "Setup sheet"): the machine, the
work zero and offset, the stock (a mill's size and top), the stock
material, the cycle time, the tool changes, the tools in the order they
are loaded (diameter, stick-out, flute length, holder, the operations
they cut and their time), the operations with their speeds, times and
notes, and the totals. `title` heads the page: the setup's name, with
`design`'s name before it when given. It is built from the setup's
timeline (`cam_timeline`), so it says what the posted program does; on a
lathe a stock or model work zero is named as the part's front. The design
is unchanged. Refused: an unknown setup, a setup without a machine
("Choose a machine for the setup: the tools are in its tool library."), a
setup whose timeline cannot be made (the timeline's words).

### CAM: posts, machines and tool libraries > CAM: Post Process of chosen operations

`cam_timeline` and `cam_playback` take the same `operations`. The app: an
operation's Browser row has Post Process… (the operations of its setup
selected with it, else it alone; app/COMMANDS.md "The CNC group").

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
