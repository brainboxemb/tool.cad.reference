{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sketch_surface",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/sketch_surface.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/sketch_surface.json)

Sketch queries

## Upstream example (not replay-verified)

```json
{
  "points": [
    [
      0,
      0
    ],
    [
      10,
      5
    ]
  ],
  "query": "sketch_surface",
  "sketch": "F3"
}
```

## Native reference text

Sketch queries

| Query | Fields | Result |
|---|---|---|
| `sketch_surface` | `sketch`; any of `points` (sketch points `[[u, v], …]`), `rays` (`[{"origin": […], "direction": […]}, …]`), `near` (model points `[[x, y, z], …]`), `around` (a sketch point `[u, v]`, default the origin: rays and model points are taken on the turn of the face nearest to it, so that a pointer going on past the far side keeps going on in the sketch), `curves` (true), `segment` (mm, default 0.5), `only` (`["c3", …]`) | a sketch's points on its face and back, for the view and the pointer; always `surface` (as the `sketch` query's; on a plane `{"kind": "plane", "frame": …}`, a sketch on a plane answering the same way on its plane); `points`: each `{"at": [x, y, z], "normal": […]}` (the face's outward normal there); `rays`: each `{"hit": true, "point": [u, v], "at": […], "normal": […], "distance": d}` for the nearest place ahead where the ray meets the unbounded cylinder or cone (a cone's other nappe left out), else `{"hit": false}`; `near`: each the sketch point of the face's point nearest to it, null on the axis (snaps to body vertices and edges); `curves`: each of the sketch's curves (those of `only` when given) `{"id": "c3", "polyline": [[x, y, z], …], "length": L}` on the face, in pieces at most `segment` long, with its length on the face; see [Sketches on cylindrical and conical faces](#sketches-on-cylindrical-and-conical-faces) and, for general cones and cylinders, [Surface Loft to a point from curves or edges; sketches on general cones and cylinders](sweeps-surfaces.md#sketches-on-general-cones-and-cylinders) |

### Sketch commands > Sketches on cylindrical and conical faces

`plane` in `sketch.create` (and `sketch.redefine_plane`) takes
`{"face": "F2:side(c1)", "body": "F2.b0", "developed": {"angle": 0.5}}`
(`body` optional, `angle` radians, default 0) for a cylindrical or conical
face of the bodies before the sketch (faces that are general cones and
cylinders: [Surface Loft to a point from curves or edges; sketches on
general cones and
cylinders](sweeps-surfaces.md#sketches-on-general-cones-and-cylinders)):

- The `sketch` query has `surface` (null on a plane): `kind`
  (`cylinder`, `cone`), `axis` (`origin`, `direction`: a cylinder's at
  the sketch's y = 0 and along its y axis, a cone's at its apex where its
  radius grows), `radius` (a cone's at the sketch's origin), `half_angle`
  and `apex` (a cone), `internal` (the material outside: a bore's wall)
  and `frame`, the *carrier plane*: the sketch's frame (the query's
  `frame` too) is a plane parallel to the axis through the sketch's
  origin, the face's outward normal its normal; a sketch point is wrapped
  from it onto the face as Emboss wraps a sketch
  ([emboss](sweeps-surfaces.md#emboss)). The `profiles` query's regions
  and the sketch's own geometry are in these flat coordinates. The
  `sketch_surface` query maps sketch points onto the face and back
  ([Sketch queries](#sketch-queries)).

### Surface modelling > Sketches on general cones and cylinders

The `sketch` and `sketch_surface` queries' `surface` has `kind`
`general_cone` or `general_cylinder`, `axis` the face's line at the
origin, `radius` the face's size and a `lattice`: `{"from": [x, y], "to":
[x, y], "count": n, "points": […], "normals": […]}`, `n` by `n` sketch
points from `from` to `to`, row by row along `x`, with their points on the
face and outward normals, which the view draws between. The rays and the
curves' polylines are the model's exact map.
