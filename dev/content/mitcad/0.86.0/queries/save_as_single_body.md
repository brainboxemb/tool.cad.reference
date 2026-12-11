{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "save_as_single_body",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/save_as_single_body.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/save_as_single_body.json)

Saving an assembly as a single body

## Native reference text

Saving an assembly as a single body

| Query | Fields | Result |
|---|---|---|
| `save_as_single_body` | `occurrence` (as the command's) | `name`, `solids`, `surfaces`, `meshes`, `left_out`, `blocked` (why nothing can be saved, or null) |

## Saving an assembly as a single body

| Command | Fields | Result |
|---|---|---|
| `save_as_single_body` | `occurrence` (the occurrence path from the root, uids `O1/O4` or names `Arm:1/Pin:2`; empty or left out: the root), `path` (the design file to write), `name` (the body's name; left out: the design's root name, or the occurrence's component's name) | `path` (absolute), `occurrence`, `name`, `solids`, `surfaces`, `meshes`, `left_out` (below) |
