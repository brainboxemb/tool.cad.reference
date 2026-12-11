{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sheet_corner_edges",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/sheet_corner_edges.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/sheet_corner_edges.json)

Sheet-metal command UI and Flat Pattern DXF \> The edges of stored corners

## Native reference text

### The edges of stored corners

```json
{"query":"sheet_corner_edges","body":"F3.b0","corners":[{"panel":{"feature":"F6","slot":0},
 "incoming":{"type":"generated","feature":"F6","slot":53},
 "outgoing":{"type":"sketch","sketch":"F5","segment":"c2[c1,c3]"}}]}
```

`sheet_corner_edges` gives the thickness edge each corner of a
`sheet_corner_round` or `sheet_corner_chamfer` (the form `sheet_reference`
answers, pieces included) lies on in the body at the marker, in the
corners' order: `{"body": "F3.b0", "edges":
["E{F6:sheet_bend_side0(F6:sheet_curve(40))|F6:sheet_side0(F5:sheet_curve(c2[c1,c3]))}"]}`.
It is the body's edge between a wall along one of the corner's curves and
another wall, of the same panel for a corner between two walls or the
side of a bend for a corner beside a bend (mitcad#1765, whose tangent line
to the bend has no wall), that `sheet_reference` names as that corner
(the edge's middle choosing among pieces). A corner the body has no edge
for is `null`: one the feature's own round or bevel took away (asked
after it), or curves that no longer meet. Where the kernel lists no edge
between two walls of the body, a corner between two walls is the edge
named after the walls of its curves. A body that is no sheet at the marker
fails, as for `sheet_reference`. The command UI asks it when it edits a
Corner Round or Corner Chamfer, once the timeline is rolled back to the
feature, so the view highlights the corners where the feature finds them
([app/COMMANDS.md](../../../app/COMMANDS-2.md#sheet-metal)). It is an MCP
read-only query.
