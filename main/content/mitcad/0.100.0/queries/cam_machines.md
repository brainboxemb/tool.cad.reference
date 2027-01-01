{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_machines",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_machines.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_machines.json)

CAM: posts, machines and tool libraries

## Native reference text

CAM: posts, machines and tool libraries

| Query | Fields | Result |
|---|---|---|
| `cam_machines` | | `machines`: each with its `tools` and `used_by` (setup ids) |

## CAM: a lathe tool's own offset number

- **`cam_tool_put`** and the tools of **`cam_machine_put`** take `offset`
  (an integer, 1 to 99) on a lathe tool (`turning`, `boring`, `grooving`,
  `parting`, `threading`); left out, the tool takes its station's number.
  It is kept and saved with the tool (`"offset": 13` in the tool as
  `cam_machines` lists it, none when left out) and shown by
  `cam_tool_shape` as `cam_tool_put` would keep it.

### Router Edge: `router_edge` > Router Edge's face names, preview and refusals

**In the application** Router Edge is in the Solid tab's Modify group,
beside Fillet and Chamfer
([app/COMMANDS.md](../../../../app/COMMANDS-3.md#router-edge-mitcad2604)).
Its panel offers the router bits of the design's machines (the
`cam_machines` query) as **Bit**: choosing one fills Profile and its
sizes, bearing and angle (a custom bit's points are written as
`points`); the feature keeps the sizes, not the tool.
