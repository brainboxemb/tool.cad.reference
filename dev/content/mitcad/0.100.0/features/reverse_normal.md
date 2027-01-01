{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "reverse_normal",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/reverse_normal.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/reverse_normal.json)

Feature definitions \> reverse\_normal

## Native reference text

### reverse_normal

```json
{"type": "reverse_normal", "body": "F3.b0", "faces": []}
```

The surface body's faces in `faces` (every face when left out) turned over:
their normals point the other way, which decides the side
[thicken](#thicken), [offset_surface](#offset_surface) and the ruled
surface's normal mode go to. The body and the faces keep their names. A
solid is refused (its normals point out of its material: `body … is a
solid; Reverse Normal turns faces of surface bodies`). Inputs, code and
tests: [Surface modelling](#surface-modelling).
