{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "dogbone",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/dogbone.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/dogbone.json)

Dogbone: \`dogbone\`

## Native reference text

## Dogbone: `dogbone`

```json
{"type": "dogbone", "body": "F1.b0", "edges": ["E{F2:side0|F2:side1}"],
 "faces": ["F2:bottom"], "diameter": "6.35 mm", "extra": "0.1 mm",
 "dogbone_type": "along_side", "axis": [0, 0, 1]}
```

Relief cuts at a body's inside corners, so that a router bit of the
tool's diameter clears the sharp corner a square part fits into. For each
inside (concave) corner edge it takes, a cylinder of the tool's diameter
runs along the whole edge, parallel to it, placed so that its circle
passes `extra` beyond the sharp corner, and is cut from the body; the
body keeps its id, and its faces keep their names.

- `edges`: inside corner edges, taken whatever their direction. Each must
  be straight and an inside corner: an edge that is not fails the feature
  with the reason (`edge E{F1:side0|F1:side1} is not an inside (concave)
  corner`, `edge E{F4:side0|F4:top} is not straight`).
- `faces`: of each face, its edges that are straight inside corners
  parallel to the tool axis (a pocket's wall: its two corners); of a
  planar face across the axis (a pocket's floor, a top face), every such
  edge of the body that ends on the face.
- Neither `edges` nor `faces`: every straight inside corner edge of the
  body parallel to the tool axis. Picks that give no corner fail (`the
  body has no inside corner along the tool axis`).
- `diameter` (> 0, default 6.35 mm) and `extra` (>= 0, default 0.1 mm):
  value slots `diameter` and `extra`; without them the defaults.
- `dogbone_type`: `diagonal` (the default) puts the cylinder's centre on
  the corner's bisector, `diameter / 2 - extra` from the corner;
  `along_side` (a T-bone) keeps it `diameter / 2` off one face of the
  corner and moves it `extra` beyond the corner along that face, so that
  it notches only the other face: the picked face (in `faces`) the edge
  came from, otherwise the longer of the corner's two faces (the one that
  reaches farther from the edge).
- `axis`: the router bit's axis in the component's coordinates (any
  length, not zero), `[0, 0, 1]` by default; it chooses the corners of
  `faces` and of the body.
- `cutter`: the tool the diameter was taken from, for the panel only
  ([a feature's cutter](#a-features-cutter)).

The reliefs' faces are named `<feature>:dogbone(<edge>)` along each
cylinder and `dogbone_start(<edge>)`, `dogbone_end(<edge>)` at its ends,
`<edge>` the corner's edge name (`Kernel::dogbone_tool`). The preview's
tool is the cylinders; the timeline shows the picked edges and faces
([Feature inputs](core.md#feature-inputs)). A mesh body is refused as in
the other surface operations.

Code: `core/model/src/features/dogbone.rs`, `geometry/src/dogbone.cpp`
(the corners: each edge's faces' outward normals across it, an inside
corner told by a point beside the edge inside the material). Tests:
`core/model-tests/features-solid/src/dogbone_tests.rs` (mock kernel),
`tools/cli/tests/dogbone.json` (ctest `cli.dogbone`, OCCT: a pocket's
four corners in a block, analytic volumes of both types), the UI tests
`tools/ui-dogbone-test.sh` and `app.ui-windows-dogbone`.
