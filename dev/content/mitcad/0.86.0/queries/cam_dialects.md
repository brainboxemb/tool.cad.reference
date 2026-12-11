{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_dialects",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cam_dialects.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cam_dialects.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_dialects` | | `dialects`: `[{id, label, extension}]` |

## CAM: LinuxCNC on a lathe

A lathe's `controller` may be `linuxcnc_turning` ("LinuxCNC (turning)",
`.ngc`; GitHub mitcad/Mitcad#669), listed by `cam_dialects` with
`"lathe": true` after `fanuc_turning`; a setup's `dialect` and
`cam_post`'s `dialect` take it too. The milling dialect `linuxcnc` still
does not post a lathe setup ("MitCad does not write lathe G-code for that
controller."), and `linuxcnc_turning` on a mill is refused as a turning
dialect ("The machine Router is a milling machine; LinuxCNC (turning)
writes for lathes.").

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

## CAM: posts of your own and the changed lines of a repeat post

- **`cam_dialects`** lists the design's posts of your own after the
  built-in dialects: `{id: "my:<id>", label (its name), extension,
  my_post: true, version}`, a turning post with `lathe: true`; one that
  cannot be read with its `problem` in words.

## CAM: Save as My Post for MillenniumOS and Estlcam, the editor's remaining fields

`cam_dialects` gives `probes_work_zero: true` for a dialect that probes
the work zero when the setup asks (MillenniumOS, a post of your own with
`probe` lines); the setup panel shows *Probe the Work Zero First* for
them.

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

## CAM: turning on a lathe

- **A lathe** (`cam_machine_put`): a machine with `"lathe":
  {"turret_stations", "chuck_diameter", "chuck_length", "axes"}` and a
  turning dialect as its `controller` (`fanuc_turning`, `linuxcnc_turning`
  ([mitcad#2425](commands.md#cam-linuxcnc-on-a-lathe-mitcad2425)),
  `linuxcnc_turning_t_station_offset` or
  `linuxcnc_turning_t_offset_station`
  ([mitcad#2804](commands.md#cam-linuxcnc-on-a-lathe-with-a-remapped-t-word-mitcad2804)); a milling
  dialect is refused, as a turning dialect on a mill is, in words that
  name the kind the dialect writes for). Its `travel`
  and `zones` are in the lathe's axes: X the controlled point's distance
  from the spindle axis (a radius; Y unused), Z along the spindle. `axes`
  `c` and `live_tools` give it live tools on a C axis ([CAM: live tools
  on a lathe's C axis](#cam-live-tools-on-a-lathes-c-axis-mitcad2067));
  `y` and `b` are kept for later work and unused. `change_g30`: the
  tool change position by the controller's own G30 ([CAM: a lathe's
  tool change position by G30](commands.md#cam-a-lathes-tool-change-position-by-g30-mitcad2765)).
  `cam_dialects` lists the turning dialects with `"lathe": true`.
