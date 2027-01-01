{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edge_continuity",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/edge_continuity.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/edge_continuity.json)

Continuity analysis

## Native reference text

Continuity analysis

| Query | Fields | Result |
|---|---|---|
| `edge_continuity` | `bodies`, `samples`, `gap`, `angle`, `curvature` (below) | the settings, `edges`, `counts` and `worst` (below) |

## Continuity analysis

```json
{"query": "edge_continuity",
 "bodies": [{"body": "F2.b0", "occurrence": "O1", "edges": ["E{…|…}"], "faces": ["F5:fillet(…)"]}],
 "samples": 16, "gap": 0.01, "angle": 0.1, "curvature": 2}
```

### Feature definitions > patch

- `sketch_curves`: sketch curves in the loop beside `edges` and
  `openings`, each entry `{"sketch", "curves"}` (curves of a planar or a 3D
  sketch, projected ones too, as a boundary surface takes them; `chain`
  adds the curves joined to them; not
  `reversed`), so that a line across an opening closes part of it with
  free edges (the last example: two top free edges of an open tube 20 x 10
  and a sketch line from corner to corner across its top, a triangle).
  Their order does not matter; each curve's ends must meet the ends of the
  loop's edges or of another curve within 0.01 mm (the kernel joins them
  there). The patch only passes through them (G0, as `edge_continuity`
  cannot name them); `continuity` is for the edges. The kernel gets them
  in model space as `PatchLoopSpec::curves`; the patch depends on their
  sketches.

- How the patch meets the face beside each edge: `continuity` `g0` (the
  default: through the edge), `g1` (tangent to the face) or `g2` (tangent
  and of the same curvature); `edge_continuity` sets single named edges of
  the loop otherwise. `g1` and `g2` need the one face beside the edge: an
  edge between two faces is refused with them (`unsupported: …`). `g2`
  reaches OCCT's filling as the plate's order 2 (`order_of` in
  `geometry/src/surfaces.cpp`). `points` (mm, the component's coordinates)
  are points the patch passes through.
