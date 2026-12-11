{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_tools_place",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cam_tools_place.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cam_tools_place.json)

CAM: machine libraries edited in place and tool tables

## Native reference text

CAM: machine libraries edited in place and tool tables

| Query | Fields | Result |
|---|---|---|
| `cam_tools_place` | `machine` (whole, as it is now), `tools` (as the machines keep them), `reserved` (numbers not to give) | `{machine, placed: [{from, to, name}], left_out: [{number, name, reason}]}`: the tools added as they would be: a tool keeps its number when it is free and within the machine's slots (a lathe's turret stations, else 1 to 999) and not `reserved`, else takes the next free one above it; a lathe tool is left out on a milling machine ("it is a lathe tool and this machine takes milling tools only"), a milling tool on a lathe without live tools; a live tool's `mount` is dropped on a milling machine. Nothing is kept |
