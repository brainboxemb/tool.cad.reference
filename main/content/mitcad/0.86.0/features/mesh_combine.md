{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "mesh_combine",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/mesh_combine.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/mesh_combine.json)

Mesh tools: Smooth, Combine, Offset and Shell, Align, Plane Cut \> Combine

## Native reference text

### Combine

```json
{"type": "mesh_combine", "target": "F2.b0", "tools": ["F4.b0"], "operation": "join"}
```

`operation`: `join` (the volume of any of them), `cut` (the target's less
the tools'), `intersect` (the volume all share) or `merge` (the meshes put
into one body as they are, no boolean: where they overlap they still do).
`tools`: one or more mesh bodies, not the target, each once.

The booleans are the kernel's: each mesh (closed and not crossing itself,
see above) becomes a faceted solid as [Convert Mesh](commands-2.md#convert-mesh)'s
Faceted solid makes one (welded within 0.00001 mm, coplanar neighbours
within 0.5 degrees one face), `Kernel::boolean` joins, cuts or intersects
the tools one after the other with what the target has become, and the
result's faces are triangulated again (`Kernel::triangle_mesh`, their
planes exactly). Refused: a solid that does not build, nothing left
(`nothing is left: the target mesh and the tool mesh share no volume`).
Information: `Joined 2 meshes: a closed mesh enclosing 14000 mm³
(triangles: 44)` (`Cut …`, `Intersected …`; a result that is not closed
warns, its holes painted), `Merged 2 meshes into one body (triangles:
24)`. Default name `MeshCombine<n>`.
