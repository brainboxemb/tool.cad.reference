{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "offset_surface",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/offset_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/offset_surface.json)

Feature definitions \> offset\_surface

## Native reference text

### offset_surface

```json
{"type": "offset_surface", "body": "F2.b0", "faces": ["F2:end(r{…})"], "distance": 2, "chain": false}
```

A new surface body of the faces (every face of the body when `faces` is
left out; with `chain` also the faces joined to them through smooth edges)
moved `distance` along their normals (the faces' orientations applied;
against them when negative; 0 copies them; any other number than a finite
one is refused: `the offset distance must be a number, got …`). Faces
`<feature>:offset(<face>)`. The body is not changed. OCCT offsets the faces
as one sheet (`BRepOffset_MakeOffset`, intersecting where neighbours meet);
a face curved more tightly than the distance on that side fails, named, as
[thicken](#thicken)'s does. A distance that closes
a face fails too, naming the face and, for a planar one, its width (`the
distance 1 mm closes face F2:side(c4): it is 2 mm wide, …`): OCCT leaves
nothing of such a face (a strip between two walls the offset brings
together) and its neighbours' offsets untrimmed. So does a result with a
face reaching far past the faces' box (more than 23 times the distance:
one left untrimmed) or one the shape checker finds not valid; no body of
unbounded faces is made. Inputs, code and tests:
[Surface modelling](#surface-modelling).
