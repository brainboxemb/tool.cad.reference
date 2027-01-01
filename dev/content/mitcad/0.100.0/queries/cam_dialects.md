{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_dialects",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_dialects.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_dialects.json)

CAM: posts, machines and tool libraries

## Native reference text

CAM: posts, machines and tool libraries

| Query | Fields | Result |
|---|---|---|
| `cam_dialects` | | `dialects`: `[{id, label, extension}]`: the built-in milling dialects (`probes_work_zero: true` on one that probes the work zero when the setup asks: MillenniumOS), the turning dialects with `lathe: true`, then the design's posts of your own: `{id: "my:<id>", label (its name), extension, my_post: true, version}`, a turning post with `lathe: true`, one with `probe` lines with `probes_work_zero: true`, one that cannot be read with its `problem` in words |

### CAM: posts, machines and tool libraries > CAM: posts of your own

A milling post (`milling`) holds, besides its other lines (docs/cam.md),
these keys; each optional one is left out of the post when not used:

| Field | Meaning |
|---|---|
| `preload` | Lines selecting the next tool ahead of its change ([CAM: the next tool selected ahead](#cam-the-next-tool-selected-ahead)): `{tool}`, `{name}`, `{name_q}`, `{length}`, `{diameter}` of the next tool. A new copy of LinuxCNC has `["T{tool}"]` and writes as the dialect; the other copies have none. A post without them writes no such line and refuses a setup's `preload_next_tool` `true` ("This post has no command for selecting the next tool ahead of its change."). The post editor's *Next tool* row (`camMyPostPreload`) |
| `first_retract` | Lines of the move up before the first tool change: `["G53 G0 Z0"]` in a new copy of LinuxCNC (which writes no `G49`), Mach3 or Mach4, `["G53 G0 Z{change_z}"]` in one of Centroid CNC12: the machine's `tool_change_z` (none: 0), refused on a line that does not start with `G53`. Empty or missing (the other copies): the move up to the safe height in the work offset. The post editor's *First move up* row (`camMyPostFirstRetract`) |
| `first_retract_disabled` | `true`: no move at all before the first tool change, not even to the safe height. A post with it and `first_retract` lines is refused ("The post's first move up is disabled but has lines: clear its lines or turn Disabled off."). The post editor's *Disabled* beside *First move up* (`camMyPostFirstRetractDisabled`; the lines unavailable and not saved while it is ticked) |
| `length_offset` | The tool length offset's lines. The post editor's *Tool length offset* (`camMyPostLengthOffset`) |
| `offset_clearance` | A number, mm in the work offset: the height the tool length offset takes the tool to, filled into its lines as `{clearance}` in the program's units. After the first tool's length offset the program writes no move to the safe height: the first operation's first rapid goes across at that height, then down to its entry height. Later tool changes go up to the safe height. Refused: `{clearance}` in the length offset without the key ("A line of the post's tool length offset names a value in braces that this part does not have."), the key with no code line of the length offset naming `{clearance}` ("The post's length offset height is where its tool length offset takes the tool: name {clearance} in a code line of the tool length offset."), and `{clearance}` in any other part. The post editor's *Length offset height* (`camMyPostOffsetHeight`, mm; empty: none; anything but a number is refused in words before saving) |
| `tool_table` | Lines written once per tool of the program where a line of `header` is `{tool_table}`: `{tool}`, `{name}`, `{name_q}`, `{length}`, `{diameter}`, `{radius}` (MillenniumOS: `M4000 P{tool} R{radius} S"{name_q}"`) |
| `probe` | Probing the work zero, written where a line of `header` is `{probe}` when the setup's `probe_work_zero` asks for it: `{work_offset}` (`G55`), `{work_offset_number}` (`2`). Empty: the post has no command for it, and a setup that asks is refused ("This post has no command for probing the work zero."). With it, `cam_dialects` gives the post `probes_work_zero: true` and the setup panel shows *Probe the Work Zero First* |
| `one_work_zero` | `true`: the controller has one work zero; a setup with another work offset than G54 is refused ("This post has one work zero, set in its controller; choose G54 as the setup's work offset.") |
| `millimeters_only` | `true`: a program in inches is refused ("This post takes programs in millimeters only: choose Millimeters as the program's units."). The post editor's *Programs in millimeters only* (`camMyPostMillimetersOnly`) |
| `no_manual_change` | `true`: a program that needs another tool put in by hand after its start, or a tool a rack has no slot for, is refused ("This post cannot stop a program for a tool change by hand: post the operations of each tool as a program of their own."). The post editor's *No stop for a tool change by hand* (`camMyPostNoManualChange`) |
| `flat_arcs` | `true`: an arc that also moves Z is written as short lines within the arc tolerance. The post editor's *Helix turns as short lines* (`camMyPostFlatArcs`) |
| `no_tool_changer` | `true`: a machine whose `tool_changer` is not `manual` is refused. The post editor's *No tool changer* (`camMyPostNoToolChanger`) |
| `no_dwell` | `true`: no dwell for the spindle's spin-up, whatever `dwell` holds, and a program with an operation that waits is refused. The post editor's *No dwell* (`camMyPostNoDwell`) |
| `work_zero_end` | `true`: before `program_end` the tool goes across to X0 Y0 at the safe height, checked by `cam_post` ([CAM: TwoTrees TTC6050](#cam-twotrees-ttc6050)); a machine with a `park` is refused. The post editor's *End above the work zero* (`camMyPostWorkZeroEnd`) |
| `drilling` | `{drill, dwell, peck, chip_break, ream, bore}` (G81, G82, G83, G73, G85, G89), each a list of up to two lines: the cycle at a hole (`"G83 X{x} Y{y} Z{z} R{retract} Q{peck} F{feed}"`; `{dwell}` in `dwell` and `bore`) and what a modal cycle writes at each later hole (none: its X and Y). A missing list: that cycle is written as moves. A post without the key (revision 1): MitCad's words. Refused: no `{z}`, `{feed}`, `{peck}` or `{dwell}` where the cycle has it ("The post's drilling cycle does not name {z}: without it the hole would be cut wrong."), `G80`, `G98` or `G99` (MitCad writes them), a comment. The post editor's *Drill (G81)* … *Bore with dwell (G89)* (`camMyPostDrill`, `camMyPostDrillDwell`, `camMyPostDrillPeck`, `camMyPostDrillChipBreak`, `camMyPostReam`, `camMyPostBore`) |
| `tapping` | `{right, left, rigid_right, rigid_left, synchronised}`: the lines of a tapping by its hand, in a floating holder or with the operation's `rigid_tapping`, as `drilling`'s, with `{x}`, `{y}`, `{depth}` (the Z of the bottom), `{retract}`, `{pitch}`, `{dwell}`, `{feed}`, `{rpm}`; the word with `{dwell}` (`P{dwell}`) is left out without a dwell, and a line that joins `{dwell}` to another value or code is refused. Written in the post's `canned_cycles` style, with `none` a whole line per hole. `synchronised` `true`: rigid taps by `G33.1` (LinuxCNC), without rigid lines. A tap without lines is refused, and one that waits when its first line has no `{dwell}`. The post editor's *Tap (G84)*, *Left-hand tap (G74)*, *Rigid tap (G84)*, *Rigid left-hand tap (G74)*, *Rigid tapping by G33.1* (`camMyPostTapRight`, `camMyPostTapLeft`, `camMyPostRigidTapRight`, `camMyPostRigidTapLeft`, `camMyPostRigidTapG33`) |
| `operation_start`, `operation_end` | Lines before an operation's first move (after its tool change, spindle and coolant) and after its last: `{operation}` (its name), `{operation_q}`, `{rpm}`, `{tool}`, `{name}`, `{name_q}`, `{length}`, `{diameter}`. A line that moves the tool (X, Y, Z, `G28`, `G30`, `G53`) is refused. The post editor's *Operation start* and *Operation end* (`camMyPostOperationStart`, `camMyPostOperationEnd`) |
| `tapping_cycles` | `true`: a tapping `tapping` has no lines for is written as `G84`, left-hand `G74`, a rigid one with the pitch in `Q` on every hole's line. Read; a new copy has the lines, and the post editor writes them in its place (with `canned_cycles` other than `modal` the taps are then a whole line per hole, no longer one modal cycle: the same motion) |
| `dwell_limits` | `[shortest, longest]` in seconds: a program that waits shorter or longer is refused. The post editor's *Dwell limits* (`camMyPostDwellLimits`) |
| `offset_in_tool_numbers` | `true`: the tool length offset too is refused for a tool outside `tool_numbers`, after a change by a rack's lines as well. The post editor's *Length offset within the tool numbers* (`camMyPostOffsetInToolNumbers`) |
| `work_offset_per_copy` | `true` (a new copy of Centroid CNC12): a pattern with `work_offsets` is written with each copy in its own work offset, as the dialect writes it. Without it such a pattern is refused ("A post of your own writes a toolpath pattern with shifted coordinates only: turn off the work offset per copy."). The post editor's *Work offset per copy* (`camMyPostWorkOffsetPerCopy`) |
| `notices_mm`, `notices_inch` | Comment texts written before the header in a program in millimetres or in inches, even with comments off (Estlcam's units to set) |

### CAM: posts, machines and tool libraries > CAM: Haas pre-NGC and the example machine

The milling dialect `haas_pre_ngc` (label *Haas pre-NGC*, `.nc` files)
writes for Haas mills on the classic control, the generation before Haas's
Next Generation Control. `cam_dialects` lists `{"id": "haas_pre_ngc",
"label": "Haas pre-NGC", "extension": "nc"}` with the other milling
dialects, so a milling machine's `controller` and a setup's `dialect` take
it, and `cam_post` writes it (docs/cam.md, *Post-processors*, Haas
pre-NGC):

- `%` and the program number `O1000` around the program, every length,
  feed and dwell with its decimal point, no feed mode code (G93, G94, G95)
  at the start or after drilling, `T M6` with `G43 H` and nothing moving Z
  before the first length offset, one M code a line, canned cycles with
  `G98` and `G80`.

- A rapid across in X and Y together is written as `G1` at the machine's
  fastest cutting feed (the smaller of `max_feed` and `rapid_feed`),
  because the control's rapids move each axis at its own rate and so not in
  a straight line; between two holes of a cycle across in X and Y the same
  `G1`, which ends the cycle, and the cycle again.

- Refused in words: mist coolant ("Haas pre-NGC has no command for mist
  coolant; use flood coolant.") and air blast ("Haas pre-NGC has no command
  for air blast.").

- It cannot be copied into a post of your own (`cam_my_post_template`).

### CAM: posts, machines and tool libraries > CAM: MASSO G3

The milling dialect `masso` (label *MASSO G3*, `.nc` files) writes for
mills and routers on the MASSO G3 and G3 Touch controllers, from MASSO's
published reference of its supported G codes and M codes (docs/cam.md,
*Post-processors*, MASSO G3). `cam_dialects` lists `{"id": "masso",
"label": "MASSO G3", "extension": "nc"}` after the other milling dialects,
so a milling machine's `controller` and a setup's `dialect` take it, and
`cam_post` writes it:

- The header `G90 G94 G17`, `G21` or `G20`, the work offset (`G54` to
  `G59`); `M30` at the end; comments in parentheses.

- `T M6` for a manual change and the controller's changer alike, and no
  length offset, even with `tool_length_offset` true: MASSO takes the
  tool's length at `M6`, and `G43` and `G49` are not its codes.

- `S M3`, `S M4`, `M5`, `M7` (mist), `M8` (flood), `M9`.

- Dwells in milliseconds: the spin-up `G4 P2000`, a drilling cycle's
  `G82 P500`. With `canned_cycles` the modal cycles `G98 G81`, `G82`,
  `G83`, `G73` and `G80`; without, the moves and `G4 P`.

- Refused in words: air blast ("MASSO G3 has no command for air blast.")
  and a tool numbered outside 1 to 100 ("MASSO G3 takes tools 1 to 100 in
  its spindle; give *tool name* a number from 1 to 100.").

- `cam_my_post_template` copies it (*Save as My Post…*): `tool_numbers`
  `[1, 100]`, no `length_offset` lines, modal cycles and the `dwell`
  `G4 P{milliseconds}`. A milling post's `dwell` may name
  `{milliseconds}` (the length in whole milliseconds) in place of
  `{seconds}`; then the post writes a drilling cycle's dwell word in
  milliseconds too. Posts of your own that name `{seconds}` write
  seconds, in `G82 P` too.

### CAM: posts, machines and tool libraries > CAM: RichAuto DSP

The milling dialect `richauto_dsp` (label *RichAuto DSP*, `.cnc` files)
writes for mills and routers with RichAuto's hand controllers (A1X, B1X
and B5X), from the manufacturer's manuals (docs/cam.md,
*Post-processors*, RichAuto DSP). `cam_dialects` lists `{"id":
"richauto_dsp", "label": "RichAuto DSP", "extension": "cnc"}` after the
other milling dialects, so a milling machine's `controller`, a setup's
`dialect` and `cam_post`'s `dialect` take it:

- A notice, also with `comments` off, that the controller must be set to
  read F, S, T and G54 with AbsCntr Off; the header `G90 G17`, `G21` and
  the work offset (`G54` to `G59`); `M30` at the end; comments in
  parentheses.

- A change by the controller's changer (`tool_changer` `controller`) is
  the T word alone; no length offset, even with `tool_length_offset`
  true. The first tool of a manual change is a comment.

- `M03 S`, `M04 S`, `M05`, `M08` (flood), `M09`; dwells in milliseconds
  (`G04 P2000`).

- Arcs in the XY plane with I and J from the start; a whole turn as two
  arcs, an arc that moves Z as short lines within `arc_tolerance`.
  Drilling as moves, also with `canned_cycles`.

- The machine's `park` is not written; a comment says so.

- Refused in words, with no text: `units` `inches` ("RichAuto DSP takes
  programs in millimeters only: choose Millimeters as the program's
  units."); a second tool changed by hand, or one a rack has no slot for
  ("RichAuto DSP cannot stop a program for a tool change by hand: post the
  operations of each tool as a program of their own."; `cam_post`'s
  `operations` posts them); mist coolant ("RichAuto DSP has no command for
  mist coolant; use flood coolant."); air blast ("RichAuto DSP has no
  command for air blast."); tool 0 ("RichAuto DSP numbers its tools from
  1; give *tool name* another number."); a pattern's work offset per copy;
  manual G-code.

- `cam_my_post_template` copies it (*Save as My Post…*), with
  `millimeters_only`, `no_manual_change` and `flat_arcs`
  ([CAM: posts of your own](#cam-posts-of-your-own)).

```json
{"query": "cam_post", "setup": 1, "dialect": "richauto_dsp", "operations": [2]}
```

### CAM: posts, machines and tool libraries > CAM: TwoTrees TTC6050

The milling dialect `twotrees_ttc6050` (label *TwoTrees TTC6050
GRBL_ESP32*, `.nc` files) writes for the TwoTrees TTC6050 router with its own
firmware (docs/cam.md, *Post-processors*). `cam_dialects` lists it after the
other milling dialects, and the example machine `twotrees-ttc6050` (`library`
`examples`) has it as its `controller`:

- The header `G17 G90`, `G21` or `G20`, `G54`; `M3 S`, `M5`, `M8` (flood),
  `M9`; the tool as a comment, no `T`, `M6`, `M0` or `G4`, whatever the
  machine's `spin_up_seconds`; no length offset, even with
  `tool_length_offset` true (a comment says so).

- The end: up to the safe height, `G0 X0 Y0`, `M30`.

- `cam_post` checks that way back, with and without `check`: into the stock
  or a fixture, or, with the setup's `placement`, out of the travel or into
  a keep-out zone, it is refused ("The return to X0 Y0: …"), also with
  `write_anyway`. Without `placement` the answer's `warnings` say that the
  travel was not checked, and toolpaths that with X0 Y0 are longer than the
  travel are refused.

- Refused in words, with no text: a second tool (`cam_post`'s `operations`
  posts a tool's operations), a `tool_changer` other than `manual`, an
  operation with a dwell, a `work_offset` other than 1, a machine with a
  `park`, a counter-clockwise spindle, mist coolant, air blast, a pattern's
  work offset per copy, manual G-code.

- `cam_my_post_template` copies it (*Save as My Post…*), with
  `one_work_zero`, `no_manual_change`, `no_tool_changer`, `no_dwell` and
  `work_zero_end` ([CAM: posts of your own](#cam-posts-of-your-own)).

```json
{"cmd": "cam_machine_from_library", "library": "examples", "id": "twotrees-ttc6050"}
```

### CAM: posts, machines and tool libraries > CAM: Centroid CNC12

The milling dialect `centroid` (label *Centroid CNC12 (Acorn)*, `.nc` files)
writes for mills and routers on Centroid's CNC12 control (docs/cam.md,
*Post-processors*). `cam_dialects` lists it last of the milling dialects; a
milling machine's `controller`, a setup's `dialect` and `cam_post`'s
`dialect` take it:

- The header `G90 G94 G17 G40 G49 G80`, `G21` or `G20`, the work offset
  (`G54` to `G59`, also per copy of a pattern); no `G91.1`; comments after a
  semicolon; `M30` at the end.

- `G53 G0 Z` to the machine's `tool_change_z` (none: 0) before every tool
  change and at the end; `T M6` for a manual change and the controller's
  changer alike, then `G43 H` unless `tool_length_offset` is false; across
  first, then down.

- `S M3`, `S M4`, `M5`, `M7` (mist), `M8` (flood), `M9`; `G4 P` in seconds.

- With `canned_cycles` `G98 G81`, `G82 P`, `G83 Q`, `G73 Q` and `G80`;
  without, the moves and `G4 P`.

- Tapping always as `G84`, left-hand `G74`: `rigid_tapping` true with the
  pitch in `Q` on every hole's line, false without `Q` and with the dwell in
  `P`.

- Refused in words: air blast; a tool numbered outside 1 to 200
  ("Centroid CNC12 (Acorn) takes tools 1 to 200 (its tool library); give
  *tool name* a number from 1 to 200."); a dwell outside 0.01 to 327.67
  seconds ("*operation*: Centroid CNC12 (Acorn) waits 0.01 to 327.67 seconds
  at a time. Change the operation's Dwelling Period.", or "… Change the
  machine's Spin-Up Time."); a tap whose spindle turns the wrong way.

- `cam_my_post_template` copies it (*Save as My Post…*), with
  `first_retract` `["G53 G0 Z{change_z}"]`, `tool_numbers` `[1, 200]`,
  `offset_in_tool_numbers`, `work_offset_per_copy`, `dwell_limits` and
  `tapping` lines, the rigid ones
  with `Q{pitch}` at every hole
  ([CAM: posts of your own](#cam-posts-of-your-own)). As every post of your
  own, the copy refuses a program with manual G-code; the dialect writes it.

```json
{"query": "cam_post", "setup": 1, "dialect": "centroid", "units": "inches"}
```

### CAM: turning on a lathe > Lathe machines

A lathe is a machine (`cam_machine_put`) with `"lathe":
{"turret_stations", "chuck_diameter", "chuck_length", "axes",
"change_g30", "mill_turn", "sub_spindle", "turret_body",
"station_bodies"}` and a turning dialect as its `controller`:
`fanuc_turning`, `linuxcnc_turning`, `linuxcnc_turning_t_station_offset`
or `linuxcnc_turning_t_offset_station` ([CAM: lathe posts](#cam-lathe-posts)).
`turret_stations` is 12 when left out; `chuck_diameter` and
`chuck_length` (how far the jaws reach out along Z from the face they
grip at) are checked as a zone where the setup's `placement` puts them.
`cam_dialects` lists the turning dialects with `"lathe": true`. A milling
dialect on a lathe is refused, as a turning dialect on a mill is, in words
that name the kind the dialect writes for ("The machine Router is a
milling machine; LinuxCNC (turning) writes for lathes.").

### CAM: lathe posts > LinuxCNC (turning)

A lathe's `controller` may be `linuxcnc_turning` ("LinuxCNC (turning)",
`.ngc`), listed by `cam_dialects` with `"lathe": true` after
`fanuc_turning`; a setup's `dialect` and `cam_post`'s `dialect` take it
too. The milling dialect `linuxcnc` does not post a lathe setup, and
`linuxcnc_turning` on a mill is refused as a turning dialect ("The
machine Router is a milling machine; LinuxCNC (turning) writes for
lathes.").

### CAM: lathe posts > LinuxCNC with a remapped T word

A LinuxCNC lathe whose T word is remapped to load the tool and apply its
geometry and wear offsets reads a bare `T3` as tool 3 without wear, and a
G43 after the change applies the geometry alone. Two turning dialects
write for such a lathe, listed by `cam_dialects` with `"lathe": true`
after `linuxcnc_turning`, taken as a lathe's `controller`, a setup's
`dialect` and `cam_post`'s `dialect` (opt-in: nothing chooses them by
itself):

| Id | Label | Station 3, offset number 13 |
|---|---|---|
| `linuxcnc_turning_t_station_offset` | LinuxCNC (turning, T remap: station, offset) | `T0313` |
| `linuxcnc_turning_t_offset_station` | LinuxCNC (turning, T remap: offset, station) | `T1303` (the order of LinuxCNC's `lathe-fanucy` sample) |

- **`cam_post`:** the `linuxcnc_turning` program line for line (`.ngc`,
  motion, G33 threads with K, `G30` alone before each change with
  `change_g30`, the spindle started again after each change, coolant),
  but each tool change is the T word alone with two digits each, no `M6`
  (the T word is the whole change, as on a Fanuc lathe) and no G43
  whatever `post.tool_length_offset` says (the remap applies the
  offsets), and the program's list of tools names each tool by the same
  word (`(T0313 THREADING TOOL)`). A tool without an offset number of its
  own takes its station's (`T0303`); a design's machine tool takes its own
  as `offset`. Read back as LinuxCNC reads it.

- **Refused in words before posting:** a station or offset number outside
  1 to 99 ("Thread: the tool's turret station and offset number must each
  be from 1 to 99 to fit the remapped T word.", after the tools' own
  check, "A turret station must be from 1 to 99."); the rest as
  `linuxcnc_turning`, naming the dialect ("LinuxCNC (turning, T remap:
  station, offset) has flood and mist coolant here, no air blast.").
