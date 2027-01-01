{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_height_of",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_height_of.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_height_of.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_height_of` | `setup`, `at` (a vertex, a sketch point, a point, an edge or a face, as an operation's inputs name them), `occurrence` | `{z}`: the work Z, in the setup's work coordinates ([a height picked in the model](#a-height-picked-in-the-model)) |

### CAM: an operation's fields > A height picked in the model

`cam_height_of` gives the work Z, in the setup's work coordinates, of a
vertex, a sketch point or a point (`at` as an operation's inputs name
them), of an edge level with the work plane (all of it at one Z) or of a
flat face level with it. A face that is not flat or not level is refused
with "A face for a height must be flat and level with the work plane.", an
edge that is not level with "An edge for a height must be level with the
work plane: pick a level edge, a point or a flat face.", a face's or
edge's body that is gone with "The face's body is gone." / "The edge's
body is gone.". The operation panels' Pick boxes beside the heights use
it.

```json
{"query": "cam_height_of", "setup": 1, "at": {"body": "F1.b0", "face": "F1:top"}}
```

Code: `core/model-cam/src/document/cam/heights.rs` (`cam_height_of_json`).
Tests: `core/model-tests/cam/src/heights_from_model_tests.rs`.
