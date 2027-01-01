{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "mesh_segment",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/mesh_segment.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/mesh_segment.json)

Mesh tools for reverse engineering \> Segment: mesh\_segment

## Native reference text

### Segment: mesh_segment

```json
{"type": "mesh_segment", "body": "F2.b0", "angle": "20 deg", "tolerance": 0.05}
```

The mesh split into regions by curvature, **one new mesh body per region**
(`<feature>.b0`, `.b1`, …, largest first; faces `<feature>:import(<k>)`):

1. Smooth patches: triangles joined across edges where their normals
   differ by at most `angle` (radians, more than 0 and at most 90
   degrees); edges of one or of more than two triangles end a patch.
2. A patch within `tolerance` (mm) of the plane fitted to it is a plane,
   else within it of the cylinder fitted to it a cylinder.
3. A patch that is neither is searched for planes inside it (grown from
   its largest triangles while each new triangle's corners lie within the
   tolerance of the region's plane, kept with at least a twentieth of the
   patch's area); what is left, piece by connected piece, is fitted again,
   and free-form where nothing fits.

At most 500000 triangles and 1000 regions. Information: `Found 3 regions of
the mesh; planes: 1, cylinders: 1, free-form: 0`. Default name `Segment<n>`.

Tests: `core/model-leaves/src/mesh_tools/tests.rs` (six planes of a box, a
cylinder and two planes of a cylinder).
