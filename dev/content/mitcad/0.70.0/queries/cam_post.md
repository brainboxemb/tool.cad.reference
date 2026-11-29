{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "cam_post",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/cam_post.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/cam_post.json)

CAM: setups, operations and machines

## Native reference text

CAM: setups, operations and machines

| Query | Fields | Result |
|---|---|---|
| `cam_post` | `setup`, `dialect`, `units` (`millimetres`, `inches`) | `{text, extension, dialect, label, units}`: the setup's G-code, starting (after a tape mark) with four comment lines saying that MitCad CAM is highly experimental and the code is to be checked in a simulator and run with care before cutting, written even when comments are off. Refused while an operation fails or the setup has no machine |

## CAM: turning on a lathe

- **`cam_post`:** the program in the lathe's dialect (Fanuc: `%`, the
  program number, X as a diameter, G99 feeds per revolution, G50/G96/G97,
  G71/G70 and the two-block G76 when `post.canned_cycles`, else G1, G2,
  G3 and G32), read back by the program check before it is given, with
  its `cycles` (`[["G71", line], ...]`). A program the check refuses is
  refused in words ("The written program does not read back as meant:
  ...").
