{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "cam_edge_chain",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/cam_edge_chain.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/cam_edge_chain.json)

CAM: the chain of an edge, Select Chain

## Native reference text

CAM: the chain of an edge, Select Chain

| Query | Fields | Result |
|---|---|---|
| `cam_edge_chain` | `setup` (id or name), `body`, `edge` (its name), `occurrence` (the path it was picked in, as an operation's input; left out: the body's only placement) | `{face, edges}`: the level face's name and the loop's edge names in order |

## CAM: the chain of an edge, Select Chain

GitHub mitcad/Mitcad#1025: a contour round a slot, a hole or a part's
outside took every edge clicked one by one. The `cam_edge_chain` query
gives the whole outline one picked edge stands for: the face beside the
edge that is level with the setup's work plane (its plane, placed by the
occurrence the edge was picked in, across the work Z), and the edges of
that face's boundary loop that holds the edge, starting at the edge and
going round the loop counterclockwise seen from above the work plane,
however the geometry kernel lists or turns them. The face's other loops
(the outside of a slot's face, its holes) stay out; the loop is followed
corner to corner, not along tangency only, so a rectangular slot gives its
four edges. The application's **Select Chain** (app/COMMANDS.md, the
Contour panel's Outlines) adds them.
