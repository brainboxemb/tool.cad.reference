{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "offset_surface",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/offset_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/offset_surface.json)

Surface modelling \> offset\_surface

## Native reference text

### offset_surface

```json
{"type": "offset_surface", "body": "F2.b0", "faces": ["F2:end(r{…})"], "distance": 2, "chain": false}
```

A new surface body of the faces (every face of the body when `faces` is
left out; with `chain` also the faces joined to them through smooth
edges) moved `distance` along their normals (the faces' orientations
applied; against them when negative; 0 copies them). Faces
`<feature>:offset(<face>)`. The body is not changed. OCCT offsets the
faces as one sheet (`BRepOffset_MakeOffset`, intersecting where
neighbours meet); a face curved more tightly than the distance fails.
