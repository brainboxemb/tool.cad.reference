{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch_curve_ends",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sketch_curve_ends.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sketch_curve_ends.json)

Sketch queries

## Native reference text

Sketch queries

| Query | Fields | Result |
|---|---|---|
| `sketch_curve_ends` | `curve`: a planar or a 3D sketch's curve `{"sketch", "curve"}`, a model edge `{"body", "edge"}`, an open edge of a surface body `{"body", "free_edges"}` or a curve feature's whole curve `{"feature"}`; for a curve feature also `at` ([x, y, z] on its curve) or `run` | `start`, `end`: where the curve starts and ends at the timeline marker, `[x, y, z]` in the coordinates of its sketch's (or body's, or feature's) component, as a Blend Curve takes its ends (for the panels' End 1 and End 2 markers); refused as the blend is for a closed curve, another reference or a curve gone from its sketch; with `at` on a curve in several runs apart the ends of the run there and its `run`, or `no_ends`; with `run` where that run's ends are now ([One run of a curve in several, as an end](sketch-3d.md#one-run-of-a-curve-in-several-as-an-end)); see [blend_curve](#blend_curve) |

### Feature definitions > blend_curve

- **Where the ends are.** The `sketch_curve_ends` query answers where a
  curve of any of these forms starts and ends, as the blend takes them
  (the query's row: [Sketch queries](#sketch-queries)):

  ```json
  {"query": "sketch_curve_ends", "curve": {"sketch": "F1", "curve": "c3"}}
  ```

#### Feature definitions > blend_curve > Blend Curve from the ends of model edges

- `curve` `{"body", "edge"}`: one edge; `end` its start or end in the
  direction of its curve (the `sketch_curve_ends` query tells which is
  which). The edge's feature must come before the blend.

- `sketch_curve_ends` of an edge answers where its curve starts and ends
  in its body's component's coordinates.

#### Feature definitions > blend_curve > Blend Curve from open edges of surface bodies

- `sketch_curve_ends` takes such a `curve` too and answers where the
  edge starts and ends.

#### Feature definitions > blend_curve > Blend Curve from the ends of curve features

- `sketch_curve_ends` takes `{"feature"}` too and answers where the whole
  curve starts and ends; with `at`, a place on the curve, the ends of the
  run there and its `run`.

### Projections > Projecting an open edge of a surface body

An open edge of a surface body (an edge of one face only, a free edge) has
no topological name, so a projection keeps it as a Blend Curve end does: by
its opening and a point on it. `source` of `sketch.project` may be the free
edge in the form a Blend Curve end and a Composite Curve pick keep:

- `sketch_curve_ends` and the Blend Curve feature take this form; the
  `at` of `OpeningEdgesRef` reads one bare point too, as the application
  names a picked free edge. `sketch.blend_curve` takes such an edge (and a
  named one) as an end and projects it first ([Blend Curve in a
  sketch](sketch-geometry.md#blend-curve-in-a-sketch)).
