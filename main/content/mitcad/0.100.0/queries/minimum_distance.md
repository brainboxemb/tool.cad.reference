{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "minimum_distance",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/minimum_distance.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/minimum_distance.json)

Minimum distance

## Upstream example (not replay-verified)

```json
{
  "clearance": 6,
  "first": [
    {
      "body": "F2.b0"
    }
  ],
  "query": "minimum_distance",
  "second": [
    {
      "occurrence": "O1"
    }
  ]
}
```

## Native reference text

Minimum distance

| Query | Fields | Result |
|---|---|---|
| `minimum_distance` | `name` (a kept minimum distance), or `first`, `second` and `clearance` as above (a definition not kept: the application's panel before OK) | `distance` (mm, 0 where the selections touch or one lies inside the other), `points` ([the closest point on the first selection, the one on the second], design coordinates), `touching` (closer than 1e-6 mm), `inside`, `first` and `second` (the picks the points lie on: `pick`, the index of the selection's pick it comes from, its `body`, `face`, `edge`, `vertex`, `occurrence`, and the body's `name`), `pairs` (the pairs of picks), `measured` (the pairs measured); with a clearance `clearance` and `within_clearance` (true when the distance is less than the clearance) |

### Feature definitions > measured_parameter

- **`value`**: `length` (one edge), `total_length` (the edges' lengths
  added), `area` (one face, or a body's surface area), `total_area` (the
  faces' areas added), `volume` (one body), `diameter` and `radius` (a
  round edge or face), and between `picks` and `second`: `distance`
  (across two parallel planes, planar faces or construction planes;
  between anything else the closest distance, as Measure's main
  Distance), `minimum_distance`, `angle` (of two planes' normals, 0 to
  π; of two lines or axes, or a line and a plane, the acute one; kept in
  radians as every angle of the model, shown in the angle unit), and
  Measure's Main Distance's other two ([Measure with
  axes](#measure-with-axes)): `axis_distance` (an axis on one side at
  least: a cylindrical, conical or toroidal face, a circle or an arc, a
  construction or origin axis; its distance from the other side's axis,
  straight edge, point or parallel plane, the `measure` query's
  `axis_distance`) and `maximum_distance` (two cylindrical faces or
  circular edges with parallel axes: their farthest points across the
  axes, the query's `max_distance`, only where both points lie on the
  picks). Of one face or several (Measure's rows of Selection 1's
  faces): `boundary_length` (their boundary: the edges that
  bound one face of the picks alone, an edge two picked faces share, a
  bend's tangent line between them and a seam left out), `outer_boundary`
  (its outer loop: the longest of the loops on the faces' outer wires)
  and `inner_boundary` (the other loops, the holes', added); faces of
  several bodies or placements each body placement's boundary, added. Of
  one face (Measure's Total boundary length, Outer and Inner
  of the face) the same three as the `measure` query gives them for it
  ([Boundary lengths of a face](#boundary-lengths-of-a-face):
  `boundary_length`, `outer_boundary_length`, `inner_boundary_length`; on
  a curved face the rims that run all the way round are outer); a face
  without holes is all outer, its `inner_boundary` 0. Of one point:
  `x`, `y` and `z`, the X, Y or Z of a vertex, a
  construction point or the origin in the feature's component's
  coordinates (the design's for the root), signed, the `measure` query's
  `point`. Between `picks` and `second`: `dx`, `dy` and
  `dz`, the second point's X, Y or Z minus the first's, of the points the
  distance is measured between, as Measure's Δx, Δy and Δz: by default the
  `measure` query's `main_points` (across two parallel planes their gap's
  points, else the closest ones); with **`along`** `"axis_distance"` the
  axis distance's points (`axis_points`), with `"maximum_distance"` the
  farthest points (`max_points`), as Measure's Main Distance chose them.
  `along` is refused on any other value (`along: … is measured without the
  points of a distance; …`). Of
  one sheet-metal body ([A sheet body's Flat Pattern
  boundary](#a-sheet-bodys-flat-pattern-boundary)): `flat_total`,
  `flat_outer` and `flat_inner`, its Flat Pattern's boundary length, outer
  and inner, the `measure` query's `boundary_length`,
  `outer_boundary_length` and `inner_boundary_length`. Every one of these
  is a length. Of a wing, with `wing` in place of picks, the values under [A
  wing's values](#a-wings-values).

- **`picks`** (Measure's Selection 1) and **`second`** (Selection 2, only
  for `distance`, `minimum_distance`, `angle`, `axis_distance`,
  `maximum_distance`, `dx`, `dy` and `dz`): each `{"geometry",
  "occurrence"}`, the geometry a face, an edge, a vertex, a body, a
  construction plane, axis or point or an origin datum ([References to
  geometry](core.md#references-to-geometry)), the occurrence path from the
  feature's component to the component it is of (empty: the feature's
  own), placed through the placements at this point of the timeline. A
  sketch curve or point, a fixed plane or a mount frame is refused, so is
  a pick twice, a second pick where the value takes none, and several
  picks for a value of one pick (`length`, `area`, `volume`, `diameter`,
  `radius`, the `flat_` ones, `x`, `y`, `z`); a pick other than a face for a boundary of
  faces (`the body has no boundary length: pick faces`), other than a
  body for a Flat Pattern's (`the face has no Flat Pattern outer boundary
  length: pick a sheet-metal body`), and other than a vertex, a
  construction point or the origin for a coordinate (`the face has no X
  coordinate: pick a vertex, a construction point or the origin`).

## Analyses

Analyses kept in the document (`core/model/src/document/analyses.rs`): the
browser's Analysis folder. Each is a `def` with a `type`:

| `type` | Default names | What it is | The `analyses` query adds |
|---|---|---|---|
| `section` | `Section1`, … | [Section Analysis](#section-analysis) | `section` {`origin`, `normal`} |
| `print` | `Print1`, … | a [print analysis](printing.md#print-analysis): its bodies, bed face and settings | `down` (the print direction at the marker) |
| `draft` | `Draft1`, … | a [draft analysis](#draft-analysis): its bodies, pull direction, flip, angle and refinement | `pull_direction` (the unit pull at the marker) |
| `point_cloud_deviation` | `Deviation1`, … | a [point cloud deviation](import-export.md#point-cloud-deviation): its cloud, body, faces, tolerance, sample count, sign and colour limit | — |
| `min_radius` | `MinRadius1`, … | a [minimum radius analysis](#minimum-radius-analysis) | — |
| `minimum_distance` | `MinDistance1`, … | a [minimum distance](#minimum-distance): its two selections' picks and its clearance | — |
| `zebra`, `curvature`, `isocurve`, `environment` | `Zebra1`, `Curvature1`, `Isocurves1`, `Environment1`, … | a [surface quality analysis](#surface-quality-analyses): its bodies and faces and its settings | a Zebra's `stripe_direction` |
| `accessibility` | `Accessibility1`, … | an [accessibility analysis](#accessibility-analysis): its bodies, method, direction or plane, flip, tool radius and obstacles | `approach` (where the tool comes from at the marker) |
| `interference` | `Interference1`, … | an [interference check](#interference) | — |
| `thickness` | `Thickness1`, … | a [thickness analysis](#thickness-analysis) | `limits` |
| `manufacturing` | `Manufacturing1`, … | a [manufacturing check](#manufacturing-check) | — |
| `curvature_comb` | `CurvatureComb1`, … | a [curvature comb](#curvature-comb) | — |
| `symmetry` | `Symmetry1`, … | a [symmetry check](#symmetry-check) | `plane` {`origin`, `normal`} |
| `surface_type` | `SurfaceType1`, … | a [surface type analysis](#surface-type-analysis): its bodies and faces | — |
| `tolerance_stack` | `ToleranceStack1`, … | a [tolerance stack](#tolerance-stack): its chain of dimensions, direction, gap and target | — |
