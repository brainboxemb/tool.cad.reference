{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "cam_tool_uses",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/cam_tool_uses.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/cam_tool_uses.json)

CAM: machine libraries edited in place and tool tables

## Native reference text

CAM: machine libraries edited in place and tool tables

| Query | Fields | Result |
|---|---|---|
| `cam_tool_uses` | `machine` (the design's machine) | `{machine, uses: [{setup, setup_name, operation, name, tool, role (tool, rest_from), has_tool}], missing}`: the operations of the setups on it with the tool numbers they use; `missing` the numbers they use that no tool of the machine has (none for a machine the design does not keep) |
