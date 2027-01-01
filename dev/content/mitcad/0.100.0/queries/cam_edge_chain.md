{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_edge_chain",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_edge_chain.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_edge_chain.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Upstream example (not replay-verified)

```json
{
  "body": "F2.b0",
  "edge": "E{F2:end_b|F2:side(c1)}",
  "query": "cam_edge_chain",
  "setup": 1
}
```

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_edge_chain` | `setup` (id or name), `body`, `edge` (its name), `occurrence` (the path it was picked in, as an operation's input; left out: the body's only placement), `any_height` (true for the Boundary of a 3-axis operation; false) | `{face, edges}`: the level face's name and the loop's edge names in order ([Select Chain](#select-chain-the-outline-of-an-edge)) |

### CAM: an operation's fields > Select Chain: the outline of an edge

`cam_edge_chain` gives the whole outline one picked edge stands for, so
that a contour round a slot, a hole or a part's outside needs one click:
the face beside the edge that is level with the setup's work plane (its
plane, placed by the occurrence the edge was picked in, across the work
Z), and the edges of that face's boundary loop that holds the edge,
starting at the edge and going round the loop counterclockwise seen from
above the work plane, however the geometry kernel lists or turns them.
The face's other loops (the outside of a slot's face, its holes) stay
out; the loop is followed corner to corner, not along tangency only, so a
rectangular slot gives its four edges. The application's **Select Chain**
(app/COMMANDS.md, the Contour panel's Outlines, 2D Chamfer's Edges, the
Areas of Pocket and Adaptive Clearing) adds them.
