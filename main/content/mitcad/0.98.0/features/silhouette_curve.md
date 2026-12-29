{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "silhouette_curve",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/silhouette_curve.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/silhouette_curve.json)

Trim, Extend, Break and Offset in a 3D sketch \> silhouette\_curve

## Native reference text

### silhouette_curve

`silhouette_curve` makes the curves on faces where they turn
away from a direction (their normal is square to it), or, with an angle,
where their draft along it is that angle (an isocline). It is the natural
parting line of a body along its pull direction:

```json
{"type": "silhouette_curve", "bodies": ["F2.b0"], "direction": "z"}
{"type": "silhouette_curve", "faces": [{"body": "F1.b0", "face": "F1:side0"}],
 "direction": {"body": "F1.b0", "face": "F1:top"}, "flip": true, "angle": "3 deg"}
```

- `faces`: faces of bodies or surface bodies (`{"body", "face"}`), and
  `bodies`: whole bodies, every face of each. One of the two at least (`a
  silhouette curve needs faces or bodies`); a face or a body twice is
  refused. A mesh body has no surfaces and is refused. They are bodies of
  the feature's own component.
- `direction`: a reference as a [draft's](face-features.md#draft) `pull`: an
  axis, a straight edge or a sketch line, a face or an edge of revolution
  (its axis), or a plane's normal, a planar face's into its material.
- `flip` (default false, left out when saved): the direction reversed. A
  silhouette is the same both ways; with an angle it changes the side.
- `angle` (a value, radians as a number; optional, left out: 0): the draft
  along the direction on the curves: the outward normal makes 90 degrees
  less this angle with the direction. Positive where the face narrows along
  the direction, as a positive draft leans it. Between -90 and 90 degrees,
  neither included.
- **No curve.** A planar face has none, nor a cylinder or a cone along the
  direction: their draft is the same all over. Where no face has any the
  feature fails in words (`the faces nowhere turn away from the direction:
  they have no silhouette along it; pick another direction or other
  faces`). A sharp edge between a face that leans one way and one that
  leans the other lies on no such curve and is not made one.
- **Pieces.** Each face's curves are joined where they meet at the faces'
  shared edges (within 0.01 mm; the ends are put together). The runs come
  in the order of the faces: as picked, then the bodies', each body's faces
  in their order, a run at its first piece; the pieces are `F5:curve1`,
  `F5:curve2`, ... run after run. Where three pieces or more meet the runs
  end. A curve along an edge that both its faces give is kept once. Several
  runs are drawn and taken as [Curves in several
  runs](#curves-in-several-runs) says; one run is a
  [path](core.md#paths).
- The curves follow the faces when the body changes. They lie on the faces,
  so Split Face and Trim take them as a tool, and the edges Split Face makes
  there are a parting line for [Draft from a parting
  line](face-features.md#draft-from-a-parting-line).

The geometry kernel gives the curves (`Kernel::isoclines`,
`geometry::isoclines` in `geometry/src/face_outline.cpp`): straight lines
worked out on cylinders and cones, else OCCT's contour search over the
face's domain with the angle. What it finds is then made exact: on a torus
or another surface of revolution about the direction the circle it is, else
its points moved onto the exact place on the surface and joined by a cubic
B-spline within 1e-7 mm (`geometry/src/isocline_fit.cpp`). `Kernel::face_silhouettes`, which
drawings and Project use, is a query of its own and unchanged.

Code: `core/model/src/features/silhouette_curve.rs` (`joined`: the runs).
Tests: the module's own, `silhouette_curve_7003_tests`
(`model-tests/features-curves`, the mock kernel: what the kernel is asked,
the names, following an edit, Split Face, the refusals),
`geometry/tests/test_face_outline.cpp` (a torus as a B-spline face, lying
cylinders and cones, a sphere, at 0 and 3 degrees), `cli.silhouette_curve_7003`
(the lines and loops with the real kernel, and Split Face at them),
`cli.silhouette_curve_parting_7003` (a barrel's parting line: a pipe along
it, Split Face, a Draft from its edge, all following an edit),
ui-silhouette-curve (the panel).
