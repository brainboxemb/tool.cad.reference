{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_edge_path",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_edge_path.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_edge_path.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Upstream example (not replay-verified)

```json
{
  "body": "F2.b0",
  "picked": [
    "E{F2:end_b|F2:side(c1)}"
  ],
  "query": "cam_edge_path",
  "setup": 1,
  "to": "E{F2:end_b|F2:side(c3)}"
}
```

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_edge_path` | `setup`, `body`, `picked` (edge names), `brought` (none; those of them nobody clicked), `to` (an edge name; left out: close them), `small` (false), `occurrence`, `any_height` as for `cam_edge_chain` | `{edges, closed, across}`: the edges between the picked ones ([Select Chain](#select-chain-the-outline-of-an-edge)) |

### CAM: an operation's fields > Select Chain: the outline of an edge

`cam_edge_path` gives the edges between picked ones, the shortest way
along the body's edges (an edge beside none of the picks' faces counts
twice), `closed` whether the picks and these close:

- with `to`: from the picks to this edge, whatever the length; refused
  when no edges lead there;

- with `to` and `small`: what a click on `to` brings, the edges shorter
  than the longest pick beside the gap and together no longer than the
  two, and a last small gap that closes them, its edges each shorter than
  every edge clicked and together no longer than half of the picks. So the
  third side of a rectangle does not bring the fourth, as long as the one
  across from it, and the fourth brings the last corners. `brought` names
  the picks that earlier answers gave; one not named counts as clicked.
  Picks that close by a shorter way than the one to other picks are
  an area of their own, and the two are not joined. Without `any_height` a
  way to other picks with another about as long (up to half as long again)
  is taken only when the two together close the area: the two ends of a
  slot, its long sides picked. None is no refusal;

- with `small` alone: none, only `closed`;

- else every gap, the shortest first; refused when they do not close.

Code: `core/model-cam/src/document/cam/chain.rs` (`cam_edge_chain_json`),
`core/model-api/src/cam.rs` (`EdgeChainQuery`); the application's
`MainWindow::selectCamEdgeChain` (`app/cam/MainWindowCam.cpp`). Tests:
`core/model-tests/cam/src/edge_chain_3013_tests.rs` (mock kernel: the
loop in order however listed, the outside and a hole left out, the
refusals, an occurrence turned a quarter), `boundary_edges_tests.rs`
(`any_height`, and `cam_edge_path` round one area and two),
`tools/ui-cam-select-chain-test.sh` (the query on the geometry kernel and
the Contour panel's context menu).
