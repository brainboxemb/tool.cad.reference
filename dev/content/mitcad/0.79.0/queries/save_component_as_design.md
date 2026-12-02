{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "save_component_as_design",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/save_component_as_design.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/save_component_as_design.json)

Saving a component as a design

## Native reference text

Saving a component as a design

| Query | Fields | Result |
|---|---|---|
| `save_component_as_design` | `component` | `component`, `name`, `references`, `blocked` (why it cannot be saved, or null) |

## Saving a component as a design

| Command | Fields | Result |
|---|---|---|
| `save_component_as_design` | `component` (uid or name), `path` (the design file to write), `replace` (default false), `base` (the folder of this design's file, for link paths; the folder it was read from or saved to when left out) | `component`, `path` (absolute), `references` (below), `replaced`, `link` (the path this design records for the new file, with `replace`; else null) |
