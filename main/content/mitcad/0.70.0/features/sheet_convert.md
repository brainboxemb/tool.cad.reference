{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "sheet_convert",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/sheet_convert.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/sheet_convert.json)

Contour Flange, Convert to Sheet Metal and Perforate \> Convert to Sheet Metal

## Native reference text

### Convert to Sheet Metal

```json
{"type":"sheet_convert","rules":"F1","body":"F5.b0","face":"F5:side(c1[c12,c4])",
 "bends":["E{F5:side(c1[c12,c4])|F5:side(c12[c10,c1])}"],"radius":3}
```

The body becomes a sheet of the rules, keeping its uid. `face` (planar) is
the first panel's front, the material behind it. Without `bends` the body
must be a plate of the rules' thickness behind the face: the sheet built
from the face must have the body's volume and centre of mass. With `bends`
(edges between two planar faces), the faces reached from `face` across them
are panels with the rules' thickness behind them, each bend edge the
virtual sharp of a bend of `radius` (default: the rules'). Panel `k` is the
k-th face reached (slot 0 the picked face), bend `k` the bend that reached
panel `k+1`.

Every other edge between two panels is a rip (mitcad#1949; a tray from a
solid: the base picked, its four edges the bends, the four corners ripped).
`rips` may name such edges too; each must lie between two panels and not
be a bend. At a rip the panels are cut apart as the walls of a flange on
several edges are at a corner ([A flange on several
edges](#a-flange-on-several-edges-mitcad1872)): `miter` (`bisect`, the default,
`earlier_runs_past` or `later_runs_past`, earlier and later in the order
the faces are reached) and `corner_gap` (default: the rules' thickness)
say how. A panel is cut normal to its surfaces where the cutting plane
meets the surface that reaches further. The bends at a rip's ends end
square where all their material clears that plane, the panel before them
cut back to the tangent line beside them (a corner relief). A bend runs
only as far as both its faces reach its tangent lines: a wall whose ends
are not square to its bend (a vertical side wall on an inclined base)
converts, running past the bend at one end and ending short of the edge's
end at the other.

```json
{"type":"sheet_convert","rules":"F1","body":"F2.b0","face":"F2:bottom",
 "bends":["E{F2:bottom|F2:side0}","E{F2:bottom|F2:side1}",
          "E{F2:bottom|F2:side2}","E{F2:bottom|F2:side3}"],
 "corner_gap":1,"miter":"bisect"}
```

Refused: a face that is not planar, a bend edge that is not straight, does
not join the picked face through the others or closes a loop (leave it out
of the bends to rip it open), a picked rip that is no edge between two
panels or is a bend, a rip whose cut takes a face away whole, faces at a
bend that leave no room for it along the edge.
