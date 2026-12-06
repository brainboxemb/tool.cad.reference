{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "mesh_repair",
  "type": "reference",
  "url": "/mitcad/0.82.0/features/mesh_repair.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.82.0/features/mesh_repair.json)

Mesh tools for reverse engineering \> Repair

## Native reference text

### Repair

```json
{"type": "mesh_repair", "body": "F2.b0", "tolerance": 0.01, "max_hole": 10}
```

A new mesh body repaired, in this order:

1. **Weld:** vertices within `tolerance` (mm, 0 to 1; 0 welds none) of a
   vertex kept before them are that vertex (the nearest).
2. Triangles left with two corners the same go (without area), and of
   triangles on the same three vertices all but the first (lying on
   another).
3. **Manifold:** at an edge of more than two triangles the two largest
   stay; a vertex where separate fans of triangles touch becomes one
   vertex per fan.
4. **Orient:** the triangles are turned to agree with their neighbours
   across every edge, a closed shell outwards, an open surface the way
   most of its area already faced; a piece that cannot be oriented (a
   one-sided surface) is left as it was, with a warning.
5. **Holes** up to `max_hole` across (mm; the diagonal of the box of the
   hole's rim) are filled: ears clipped in the rim's plane, or a fan to
   its centre where no ear is free (at most 4096 edges round). Without
   `max_hole` no hole is filled.

Information, in words, a line for each kind of repair (mitcad#3077: each
a whole message for one and for several): `Welded 478 vertices to
others`, `Removed 1 triangle lying on another`, `Turned 1 triangle to face
the same way as its neighbors`, `Filled 1 hole in the mesh`, `1 hole
larger than the size to fill was left open`, or `the mesh needed no
repair`; the pieces that cannot be oriented are the warning's (`2 pieces
of the mesh could not be oriented …`). Default name `Repair<n>`.
