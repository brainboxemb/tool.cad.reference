{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "cam_operations",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/cam_operations.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/cam_operations.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_operations` | `setup` | `{setup, operations}` as above |

## CAM: the sub-spindle's body, its moving zones and a Z-only control

- **An operation on the main spindle after the sub-spindle's** (its
  first not suppressed one): `cam_generate` refuses it (`state`
  `failed`, `error` "It is on the main spindle after the sub-spindle's
  operations: move it before them.") and computes the others;
  `cam_setups` and `cam_operations` give it a `problem` with the same
  words; `cam_post` and `cam_simulate` refuse the setup with it
  ("Turn Facing 3: It is on the main spindle after …").
