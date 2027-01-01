{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_post_split",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_post_split.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_post_split.json)

CAM: posts, machines and tool libraries

## Upstream example (not replay-verified)

```json
{
  "query": "cam_post_split",
  "setup": 1
}
```

## Native reference text

CAM: posts, machines and tool libraries

| Query | Fields | Result |
|---|---|---|
| `cam_post_split` | `setup`, `copies` (as `cam_post`) | `{setup, files: [{number, tool, operations, names, after}]}`: a program for each tool of a milling setup, in the order they run ([CAM: Split output by tool](#cam-split-output-by-tool)) |

### CAM: posts, machines and tool libraries > CAM: Split output by tool

`cam_post_split` plans a program of its own for each tool of a milling
setup, for a machine whose tool is changed and its Z zero set
between programs. It writes no G-code: each file is posted by `cam_post`
with the `operations` and the `after` it gives.

```json
{"query": "cam_post_split", "setup": 1}
{"query": "cam_post", "setup": 1, "operations": [3, 4], "after": [2]}
```

The app: **Split output by tool** in Post Process… (app/COMMANDS-3.md "The
CNC group"). Code: `core/model-cam/src/document/cam/tool_split.rs`. Tests:
`core/model-tests/cam/src/tool_split_8006_tests.rs`,
`tools/ui-cam-post-split-test.sh`.
