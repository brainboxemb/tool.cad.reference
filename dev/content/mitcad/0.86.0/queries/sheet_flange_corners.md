{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sheet_flange_corners",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/sheet_flange_corners.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/sheet_flange_corners.json)

Folded sheet features \> A flange on several edges

## Native reference text

### A flange on several edges

A `sheet_flange` may take `boundaries`, further straight boundaries after
`boundary` (GitHub mitcad/Mitcad#337): one wall on each edge, all with
the flange's `angle`, `length`, `position`, `radius` and `relief`. Edge
`k` (0 is `boundary`) has the flange's bend slot `k` and wall panel slot
`k`, its curves numbered from `100 k` as a single flange's (the bend's
strip `40` to `43`, the wall's sides `50`, `52`, far end `51`, root on the
bend `53`). The edges are connected at their ends, at a common corner of
a face or across the side of a bend between two faces (one end on each
of its tangent lines, at the same place along it), also on faces turned
differently, or across a corner gap the sheet records (mitcad#2098, GitHub
mitcad/Mitcad#480); they make one chain or a closed loop. Edges that meet
none of the others, more than two at one corner, or edges that leave a
corner the same way are refused in words.

**Corner gaps.** The sheet's state records each corner gap (`gaps` in the
`sheet_state` query: the two panels, `panels`; the corner's line, `line`;
the gap, `width`): Convert to Sheet Metal one at each rip (the rip's edge),
a flange on several edges one at each corner between its walls (the line
in the corner's bisecting plane along the walls from where their roots
meet). Two edge ends on the two panels of a recorded gap face each other
across it when both lie at the same place along its line, neither further
from it than the gap and twice the thickness: they are one corner, its
point (for a refusal's places and the `sheet_flange_corners` query) where
the two edges' lines come closest. So the rim edges of a converted tray,
or of a tray whose walls are a flange on several edges, take one flange
whose walls meet mitred at the corners. A gap is never guessed from the
ends' distance: ends of panels with no recorded gap between them meet only
as above. A state without `gaps` (from before them) reads as one with
none; a design saved before them records them when it is recomputed, its
geometry unchanged.

Where two edges meet, their walls are mitred. Sheet walls are cut normal
to their surfaces, as a laser cuts them, so a miter is a straight cut of
each wall where a plane meets the surface of it that reaches further:

- `"miter": "bisect"` (the default): the plane bisecting the corner, the
  one through the walls' root lines (where the two lines in the middle of
  the walls' thickness come closest) normal to the difference of the two
  edges' directions away from the corner. Each flange stays on its side,
  `corner_gap / 2` off it: its wall is cut there, and its bend ends square
  where all its material clears the plane. Two walls at an angle then
  meet at most along a line with a gap of 0 (an open corner); two walls
  in one plane (flanges on the sides of two faces that a bend joins, both
  turned to the inside of that bend) meet exactly on the bisecting line
  and need a gap above 0.
- `"earlier_runs_past"` / `"later_runs_past"`: the wall of the edge
  earlier (later) in the list runs on to the other wall's outer surface
  and the other wall ends `corner_gap` short of the passing wall's inner
  surface; both bends end at the bisecting plane as above. Not for walls
  in one plane, and the gap must be above 0 (walls that touch over a face
  make no sound body, mitcad#1409).
- `corner_miters`, `[{"edges": [0, 1], "miter": "later_runs_past"}]`,
  sets one corner's miter in place of `miter`.

`corner_gap` (a length, expression allowed) is the gap at the corners;
left out it is the sheet's thickness. Where a corner shortens a bend, the
face beside it is cut back to the bend's tangent line up to the edge's
end (generated curves `70` to `73` at the edge's start and `80` to `83`
at its end, plus `100 k`), across a bend there as a flange's trim goes on
through it (mitcad#211); the wall runs on past its bend's end (its root
there free: curves `55` before, `56` after the bend) to the miter, also
beyond the edge's end where the corner lets it (a hopper's walls leaning
outward), the miter's edge the curve `58` at the edge's start and `59` at
its end. A free end of the flange that meets an existing flange of the
sheet across a bend ends `corner_gap` short of that flange's wall, which
is never cut (mitcad#1877); a single-edge flange with `corner_gap` does
the same. The end lies at an end of a bend's tangent line (on either
side of the bend), and across the bend lies either a wall of another
flange (the end lies where that flange's bend starts, or on the far side
of a bend from a flange's wall): that wall runs past, and this flange's
wall and bend keep `corner_gap` short of its surface; or a panel with
another flange on the edge that meets this end across the bend (its bend
ends across from the end, at most that flange's setback away, where its
trim cut the bend across back): this flange keeps `corner_gap` short of
that flange's wall, and where the two walls lie in one plane (or touch
face to face) short of the plane square to that flange's edge through
the farthest its wall and bend reach towards this end; walls in one plane
need a gap above 0, else the flange is refused in words. A flange on
several edges, or with a `corner_gap`, covers each edge whole with a plain wall: `profile`, `hem`,
`corner`, `offsets` and `width` are refused, as are Position `edge` and a
length that leaves no wall. Every edit of the edges, the faces they lie
on, the length, angle, radius or position recomputes the miters; Unfold
and the Flat Pattern develop the walls with their gaps. At a corner
across a recorded gap the walls are mitred exactly as at a touching
corner: Miter, `corner_miters`, `corner_gap`, a negative `angle` (Flip)
and every Position work unchanged, and each new wall and bend stays on its
side of the corner's bisecting plane, clear of the gap's other panel. Walls that still
meet are refused naming the flanges (`sheet walls SheetFlange3 and
SheetFlange3 (wall 2) pass through each other. Make the Corner Gap
larger, or change the flange's angle, length or position so that its
walls clear each other at the corners.`).

The refusals at a corner (mitcad#1877: walls that still meet, a gap that
leaves no room for a wall or a bend, a miter the corner cannot take, a
corner's miter on edges that do not meet) say what is wrong in words;
their `places` (`docs/ui-conventions.md`, "What a message says") are
where it is, in the flange's body as it was before the flange: the side
faces its edges were picked by (`F3:sheet_side0(F2:sheet_curve(c1[c4,c2]))`),
the front face of an existing flange's wall or bend it meets
(`F5:sheet_front(0)`), and the corner's point. The application paints
them while the pointer is over the message.

The query `sheet_flange_corners` gives the corners a flange on several
edges would have, for the Flange panel's per-corner Miter: `{"query":
"sheet_flange_corners", "body": "F3.b0", "edges": [boundary, …]}` (the
boundaries as the definition gives them, on the sheet at the timeline
marker) answers `{"body": …, "corners": [{"edges": [0, 1], "at": [x, y,
z]}, …]}`: each pair of the edges that meet, by their indices, and the
corner's point (the middle of the two ends on the front surface). Edges
that are not one chain are refused in words. The panel takes a picked
corner (an edge or a vertex) as the corner nearest the pick.

```json
{"type":"sheet_flange","body":"F3.b0",
 "boundary":{"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c1[c4,c2]"}},
 "boundaries":[{"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c2[c1,c3]"}},
               {"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c3[c2,c4]"}}],
 "angle":1.5707963267948966,"length":{"mode":"tangent","value":10},"position":"inside",
 "corner_gap":1}
```

On a 1 mm sheet (inside radius 1, K 0.44) of 40 x 30, these Inside
flanges of 10 mm on three edges meet at two corners: each wall ends on the
45-degree line through the corner, its inner corner `1/sqrt(2)` mm short
of it, and each bend ends where its tangent line on the face meets that
line, shifted the same. Tests: CLI `cli.sheet_flange_edges` (the box
Inside and Outside at gaps 0 and 1, turned up and down, the earlier edge
running past, Flat Pattern areas, refusals) and `cli.sheet_flange_edges_bend`
(flanges on the sides of a face and of an inclined wall that a bend joins:
walls in one plane mitred on the bend's bisecting line; gap 0 refused),
`cli.sheet_flange_edges_existing` (mitcad#1877: a flange on the inclined
wall's side meeting a plain flange on the face's side across the bend,
1 mm short of it with the volume and the measured gap, the existing wall
uncut, gap 0 refused; the `sheet_flange_corners` query), the model's
`sheet_edges_tests.rs` (the places of a corner refusal, the corners
found).
