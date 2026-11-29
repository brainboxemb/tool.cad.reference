{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "cam_dialects",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/cam_dialects.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/cam_dialects.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_dialects` | | `dialects`: `[{id, label, extension}]` |

## CAM: turning on a lathe

- **A lathe** (`cam_machine_put`): a machine with `"lathe":
  {"turret_stations", "chuck_diameter", "chuck_length", "axes"}` and a
  turning dialect as its `controller` (`fanuc_turning`; a milling
  dialect is refused, as a turning dialect on a mill is, in words that
  name the kind the dialect writes for). Its `travel`
  and `zones` are in the lathe's axes: X the controlled point's distance
  from the spindle axis (a radius; Y unused), Z along the spindle. `axes`
  (`c`, `live_tools`, `y`, `b`) are kept for later work and unused.
  `cam_dialects` lists the turning dialects with `"lathe": true`.
