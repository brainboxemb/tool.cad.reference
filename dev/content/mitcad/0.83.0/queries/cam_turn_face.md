{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "cam_turn_face",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/cam_turn_face.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/cam_turn_face.json)

Turn Threading from the thread table and the picked face

## Native reference text

Turn Threading from the thread table and the picked face

| Query | Arguments | Result |
|---|---|---|
| `cam_turn_face` | `setup` (a lathe setup), `input` (`{"kind": "face", "body", "face", "occurrence"}`), `inside` (false), `sub_spindle` (false: the main spindle's work coordinates) | The face in the setup's work coordinates as the generation measures a threaded face for the values left out, and as the panel fills Z Start, Z End and X1 from it: `z_start` (towards the face), `z_end` (towards the chuck), `diameter` (the largest outside, the smallest in a bore). Refused in words: a setup not on a lathe, a body not in the design, a face not on the turned profile |
