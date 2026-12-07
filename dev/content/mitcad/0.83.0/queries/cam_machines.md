{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "cam_machines",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/cam_machines.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/cam_machines.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_machines` | | `machines`: each with its `tools` and `used_by` (setup ids) |

## CAM: a lathe tool's own offset number

- **`cam_tool_put`** and the tools of **`cam_machine_put`** take
  `offset` (an integer, 1 to 99) on a lathe tool (`turning`, `boring`,
  `grooving`, `parting`, `threading`); left out, the tool takes its
  station's number, as before. It is kept and saved with the tool (`"offset":
  13` in the tool as `cam_machines` lists it, none when left out) and
  shown by `cam_tool_shape` as `cam_tool_put` would keep it.

## Router Edge's round inside corners, profiles drawn in a sketch and library bits

**A library bit in the panel.** Router Edge's panel offers the router
bits of the design's machines (the `cam_machines` query) as **Bit**:
choosing one fills Profile and its sizes, bearing and angle (a custom
bit's points are written as `points`); the feature keeps the sizes, not
the tool (app/COMMANDS.md, *Router Edge*).
