{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "symmetry_check",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/symmetry_check.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/symmetry_check.json)

Symmetry Check

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "mode": "faces",
  "query": "symmetry_check",
  "references": [
    {
      "body": "F2.b0",
      "face": "F2:end_a"
    },
    {
      "body": "F2.b0",
      "face": "F2:end_b"
    }
  ],
  "tolerance": 0.01,
  "triangles": false
}
```

## Native reference text

Symmetry Check

| Query | Fields | Result |
|---|---|---|
| `symmetry_check` | `bodies` (every solid body at the marker but a [reference wing](solid-features.md#wing-structure-ribs-and-spars-made-to-a-wing) when empty or left out), `mode`, `references`, `occurrences`, `tolerance` as above, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the faces and areas only) | `plane` {`origin`, `normal`}, `tolerance`, `bodies`: [{`body`, `name`, `faces`: [{`face` (its name, or null), `class`, `area`}], `area`, `symmetric_area`, `asymmetric_area`, `unique_area` (mm²), `symmetric_share`, `asymmetric_share`, `unique_share` (0 to 1), `symmetric` (every face `symmetric`), `triangles`: {`symmetric`, `asymmetric`, `unique`: [[x, y, z, x, y, z, x, y, z], …]}}], and `area`, the three areas and shares of all the bodies together (weighted by their areas) and `symmetric` (every body's) |

## Symmetry Check

In the application: Inspect › Symmetry Check (app/COMMANDS.md "Symmetry
Check"). Code: `core/model/src/document/symmetry_analysis.rs`
(`SymmetryAnalysis`, `Document::symmetry_plane`,
`Document::symmetry_classes`), `core/model-api/src/print.rs`
(`SymmetryOps`), `geometry/src/symmetry_check.cpp` (`symmetry_check`,
`faces_centroid`), `core/cpp/bridge/symmetry_check.cpp`. Tests:
`core/model-tests/analysis/src/symmetry_check_tests.rs` (the
plane from two faces and two points, the query's classes, areas and status on
the mock kernel's boxes, two bodies of different areas, lost and repaired
references, a failed computation, saved and read back) and
`geometry.symmetry_check` (`geometry/tests/test_symmetry_check.cpp`, the
real kernel: a centered box about its middle and its face x = 10, the plane
moved 0.0025, 0.005 (exactly at the tolerance) and 0.01 mm, blind holes of
radius 2 and 0.02 and a nearly flush bottom, a sphere centered and moved
0.02 mm, a cylinder about its axis, a split face, boxes apart from the
plane, coarse and fine meshes, refused tolerances; extruded B-spline and
Bezier profiles about their mid-plane and 0.01 mm off it, alone and as
one compound).

## The symmetry test of mirrored components

A mirror of components with `about_centre` asks whether each source's
contents are symmetric about one of their own planes ([Mirror of components
about the centre of their
contents](#mirror-of-components-about-the-centre-of-their-contents)). It
needs a yes or no per plane, not the class of every face that the
`symmetry_check` query gives:

- a plane is given up at the first point whose mirror image lies farther
  than the tolerance from the bodies: the vertices are looked at about all
  three planes first, then for each plane left the middles of the faces,
  and only then the faces' whole images. The planes keep their order, and
  a plane taken is one every face is symmetric about by the Symmetry
  Check's rules;

- the test has a limit: a count of the distances and booleans it asks,
  the same on every machine, and 10 s of processor time for an operation
  that does not end. The planes left to test share it;

- a source it cannot settle within the limit counts as symmetric about
  none of its planes. With `mirror_images` it gets a mirrored component,
  its exact mirror image either way, whose entry in `mirrored` has
  `undecided: true`, and the mirror's `infos` say `Bearing is too detailed
  for a quick symmetry check, so its mirror image is the component Bearing
  Mirrored, which mirrors its bodies`. Without `mirror_images`, or where
  that component was deleted by hand, the copy is turned and they say
  `Bearing is too detailed for a quick symmetry check, so its copy is
  turned, not mirrored`;

- the answer is kept while the document is open, by the bodies, their
  places, the tolerance and the order of the planes: OK after a preview,
  a recompute or another edit does not test the same contents again.
  Recompute All does.
