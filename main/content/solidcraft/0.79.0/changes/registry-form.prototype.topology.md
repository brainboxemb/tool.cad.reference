{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "form.prototype.topology — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-form.prototype.topology.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.topology.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"tool: extrude_faces|extrude_edges|delete_faces|delete_edges|add_face|dissolve|erase_and_fill|fill_hole|bridge|weld|unweld|thicken|subdivide|crease|uncrease; faces?, edges?, vertices?, displacement?, distance?. Crease uses distance as sharpness 0..10. Delete Edges takes edges and vertices: the faces beside each deleted edge merge, the edges between selected vertices go too, and a point left with two edges is removed; every changed face must end with four sides. On a refined Form without dissolved seams it takes only seams that refinement or Insert Edge added inside a face, not edges of the base cage or between extruded faces; the merged faces must make one rectangle, the surface keeps its shape, and a selected point must be left a corner of no face. Add Face takes vertices only: 3 or 4 existing points in order around the new face, on a base cage. The face must share an edge with the Form and runs the way its neighbours do; it may not have its points on one line, give an edge a third face, lie on or fold back over an existing face, or touch the Form only at a point. With symmetry its mirror image or turned copies are added too. Bridge takes free edges of two openings, or one vertex on each, segments?: 1..64 rows of faces (1), offset?: whole points by which the pairing is turned (0) and blend?: 0..1, how far the rings between the rows follow the faces' direction at both openings (1; 0 is straight); the openings may differ in point count when both counts are even or both odd. Refined Fill accepts fill_mode: automatic|single|new_cap. Delete a derived cap by its sole face ID. Refined Fill, Erase and Fill and cap deletion accept tolerance? in mm. Weld joins the picked vertices into one; with within?: mm on a base cage it joins every two points on open rims at most that far apart instead (only the picked vertices when there are any), chains of such points as one, at their centroid, never a point inside the surface nor two points of one face; refused when nothing is that close, when a point would land where another point of one of its faces lies, or when the result is not a valid cage, and the reply's weld: {points, into} tells what joined. Weld with within needs symmetry off. With symmetry on, bridge and weld (points of a base cage) take the copies of their picks along: two boundaries on one side of the mirror plane are bridged with their mirror images, a boundary and its mirror image point to partner, and two boundaries that are their own copies with the shortest symmetric bridge; the copies get the rings at the mirrored or turned places, and an offset that leaves a bridge between boundaries that are their own or each other's copies without the symmetry is refused with the offsets that keep it; welded points that meet their own copies become one point on the plane or axis. Picks on both sides of the mirror plane that are not partners are refused. Atomic validated topology edit."
```

**0.79.0**

```json
"tool: extrude_faces|extrude_edges|delete_faces|delete_edges|add_face|dissolve|erase_and_fill|fill_hole|bridge|weld|unweld|thicken|spin_edge|subdivide|crease|uncrease; faces?, edges?, vertices?, displacement?, distance?. Crease uses distance as sharpness 0..10. Delete Edges takes edges and vertices: the faces beside each deleted edge merge, the edges between selected vertices go too, and a point left with two edges is removed; every changed face must end with four sides. On a refined Form without dissolved seams it takes only seams that refinement or Insert Edge added inside a face, not edges of the base cage or between extruded faces; the merged faces must make one rectangle, the surface keeps its shape, and a selected point must be left a corner of no face. Spin Edge takes edges between two four-sided faces of a base cage: each turns to the next pair of their six corners, anticlockwise as seen from outside, and its mirror image turns the other way; no point moves, points keep their numbers, three turns bring an edge and its two faces back, and the reply's spun_edges tells where the edges went, in their order. Refused are two edges of one face in one call (copies included), an edge on the open border, one that is its own mirror image, and one that would leave a point inside the Form with two edges. Add Face takes vertices only: 3 or 4 existing points in order around the new face, on a base cage. The face must share an edge with the Form and runs the way its neighbours do; it may not have its points on one line, give an edge a third face, lie on or fold back over an existing face, or touch the Form only at a point. With symmetry its mirror image or turned copies are added too. Bridge takes free edges of two openings, or one vertex on each, segments?: 1..64 rows of faces (1), offset?: whole points by which the pairing is turned (0) and blend?: 0..1, how far the rings between the rows follow the faces' direction at both openings (1; 0 is straight); the openings may differ in point count when both counts are even or both odd. Refined Fill accepts fill_mode: automatic|single|new_cap. Delete a derived cap by its sole face ID. Refined Fill, Erase and Fill and cap deletion accept tolerance? in mm. Weld joins the picked vertices into one; with within?: mm on a base cage it joins every two points on open rims at most that far apart instead (only the picked vertices when there are any), chains of such points as one, at their centroid, never a point inside the surface nor two points of one face; refused when nothing is that close, when a point would land where another point of one of its faces lies, or when the result is not a valid cage, and the reply's weld: {points, into} tells what joined. Weld with within needs symmetry off. With symmetry on, bridge and weld (points of a base cage) take the copies of their picks along: two boundaries on one side of the mirror plane are bridged with their mirror images, a boundary and its mirror image point to partner, and two boundaries that are their own copies with the shortest symmetric bridge; the copies get the rings at the mirrored or turned places, and an offset that leaves a bridge between boundaries that are their own or each other's copies without the symmetry is refused with the offsets that keep it; welded points that meet their own copies become one point on the plane or axis. Picks on both sides of the mirror plane that are not partners are refused. Atomic validated topology edit."
```

Native metadata comparison only; runtime compatibility is not verified.
