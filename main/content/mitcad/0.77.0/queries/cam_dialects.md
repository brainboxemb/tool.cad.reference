{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "cam_dialects",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/cam_dialects.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/cam_dialects.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_dialects` | | `dialects`: `[{id, label, extension}]` |

## CAM: turning on a lathe

- **A lathe** (`cam_machine_put`): a machine with `"lathe":
  {"turret_stations", "chuck_diameter", "chuck_length", "axes"}` and a
  turning dialect as its `controller` (`fanuc_turning`, `linuxcnc_turning`
  ([mitcad#2425](#cam-linuxcnc-on-a-lathe-mitcad2425)); a milling
  dialect is refused, as a turning dialect on a mill is, in words that
  name the kind the dialect writes for). Its `travel`
  and `zones` are in the lathe's axes: X the controlled point's distance
  from the spindle axis (a radius; Y unused), Z along the spindle. `axes`
  `c` and `live_tools` give it live tools on a C axis ([CAM: live tools
  on a lathe's C axis](#cam-live-tools-on-a-lathes-c-axis-mitcad2067));
  `y` and `b` are kept for later work and unused.
  `cam_dialects` lists the turning dialects with `"lathe": true`.

## CAM: LinuxCNC on a lathe

A lathe's `controller` may be `linuxcnc_turning` ("LinuxCNC (turning)",
`.ngc`; GitHub mitcad/Mitcad#669), listed by `cam_dialects` with
`"lathe": true` after `fanuc_turning`; a setup's `dialect` and
`cam_post`'s `dialect` take it too. The milling dialect `linuxcnc` still
does not post a lathe setup ("MitCad does not write lathe G-code for that
controller."), and `linuxcnc_turning` on a mill is refused as a turning
dialect ("The machine Router is a milling machine; LinuxCNC (turning)
writes for lathes.").
