{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_tool_uses",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_tool_uses.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_tool_uses.json)

CAM: posts, machines and tool libraries

## Upstream example (not replay-verified)

```json
{
  "machine": "mill",
  "query": "cam_tool_uses"
}
```

## Native reference text

CAM: posts, machines and tool libraries

| Query | Fields | Result |
|---|---|---|
| `cam_tool_uses` | `machine` (the design's machine) | `{machine, uses: [{setup, setup_name, operation, name, tool, role (tool, rest_from), has_tool}], missing}`: the operations of the setups on it with the tool numbers they use; `missing` the numbers they use that no tool of the machine has (none for a machine the design does not keep) |

### CAM: posts, machines and tool libraries > CAM: machine and tool libraries

The CNC Libraries window edits the user's machine library and the project's in
place (`cam_library_put`, `cam_library_delete`, `cam_library_tool_put`,
`cam_library_tool_delete`), and its tool table copies, moves, renumbers and
edits several tools at once, between machines of a design and of the
libraries (`cam_machines_put`, `cam_tools_place`, `cam_tool_uses`), and to
and from files (`cam_tools_read`, `cam_tools_export`). The standard tool
libraries (`cam_tool_libraries`, `cam_tool_library_put` and the rest) hold
tools by id; a machine's crib holds numbered entries, each naming its
library tool as its `source` and keeping some fields as its own
(`cam_crib_add`, `cam_crib_changes`, `cam_crib_update`,
`cam_crib_back_to_library`, `cam_default_tools`, `cam_crib_groups`,
`cam_tool_library_from_cribs`); a design's machine follows the crib it came
from (`cam_design_tool_changes`, `cam_design_tool_update`). The other
files of the user's CAM library: posts of your own (`cam/posts/<id>.json`),
holders (`cam/holders/<id>.json`), fixtures (`cam/fixtures/<name>.mitcad`)
and the shop's cutting data (`cam/cutting-data.json`, `cam_cutting_data`,
`cam_cutting_data_put`, read by `cam_cutting_calculate`). The project's
library has them too: [CNC library items](#cnc-library-items-and-their-places).
