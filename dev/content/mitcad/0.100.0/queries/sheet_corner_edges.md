{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_corner_edges",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sheet_corner_edges.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sheet_corner_edges.json)

Queries \> sheet\_corner\_edges

## Native reference text

### sheet_corner_edges

```json
{"query": "sheet_corner_edges","body":"F3.b0","corners":[{"panel":{"feature":"F6","slot":0},
 "incoming":{"type":"generated","feature":"F6","slot":53},
 "outgoing":{"type":"sketch","sketch":"F5","segment":"c2[c1,c3]"}}]}
```

The thickness edge each corner of a `sheet_corner_round` or
[`sheet_corner_chamfer`](#sheet_corner_chamfer) (the form
[`sheet_reference`](#sheet_reference) answers, pieces included) lies on in the
body at the marker, in the corners' order: `{"body": "F3.b0", "edges":
["E{F6:sheet_bend_side0(F6:sheet_curve(40))|F6:sheet_side0(F5:sheet_curve(c2[c1,c3]))}"]}`.
It is the body's edge between a wall along one of the corner's curves and
another wall, of the same panel for a corner between two walls, or the side of
a bend for a corner beside a bend (whose tangent line to the bend has no wall),
that `sheet_reference` names as that corner (the edge's middle choosing among
pieces). A wall that an Extrude, a Hole, a Combine or another ordinary feature
left in the sheet carries that feature's name (`F5:side(c1)`) until a sheet
feature builds the body again: a corner at such a wall is the edge that runs
through the thickness there, named as the body names it
(`E{F5:side(c1)|F5:side(c4)}`), the edge `sheet_reference` answers with that
corner. A corner the body has no edge for is `null`: one the feature's own
round or bevel took away (asked after it), or curves that do not meet. Where
the kernel lists no edge between two walls of the body, a corner between two
walls is the edge named after the walls of its curves. A body that is no sheet
at the marker fails, as for `sheet_reference`. The command UI asks it when it
edits a Corner Round or Corner Chamfer, once the timeline is rolled back to the
feature, so the view highlights the corners where the feature finds them
([app/COMMANDS.md](../../../../app/COMMANDS-2.md#sheet-metal)). It is an MCP
read-only query.


### Feature definitions > sheet_corner_round

Rounds corners of a sheet's developed outline through its thickness (the
Corner Round command): the corners are those of `sheet_corner_chamfer`,
with `radius` (a slot) instead of `distances`. Incoming and outgoing
follow the directed material contour and meet at one vertex; optional
`incoming_piece`/`outgoing_piece` disambiguate source pieces; saved
`corner_slots` keep removed selections as tombstones. The corners'
common rules (a corner beside a bend, corners that take a whole boundary,
convex and concave corners, the refusals) are the sheet-metal
reference's, in the section that holds `sheet_corner_chamfer` ([Folded
sheet features](sheet-metal.md#sheet_flange)). The thickness edge
each corner lies on: the `sheet_corner_edges` query.

#### Sheet-metal bodies > The sheet-metal command UI

The Sheet Metal commands, the browser's Sheet Metal folder and the Flat
Pattern export use [`sheet_reference`](#sheet_reference),
[`sheet_seam`](#sheet_seam), [`sheet_corner_edges`](#sheet_corner_edges) and
[`sheet_bodies`](#sheet_bodies), and a Face may bring rules of its own
([`sheet_face`](#sheet_face)). The application's side:
[app/COMMANDS.md](../../../../app/COMMANDS-2.md#sheet-metal).

### Feature definitions > sheet_corner_chamfer

- **Corners.** Each corner is `{panel, incoming, outgoing}`: two boundaries
  that follow the directed material contour and meet at one vertex
  (`sheet_corner_edges` and `sheet_reference` answer them for picked
  edges). Optional `incoming_piece` / `outgoing_piece` disambiguate source
  pieces. All corners of one feature are found on its input sheet.
