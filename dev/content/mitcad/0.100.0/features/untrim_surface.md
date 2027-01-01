{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "untrim_surface",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/untrim_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/untrim_surface.json)

Feature definitions \> untrim\_surface

## Native reference text

### untrim_surface

```json
{"type": "untrim_surface", "body": "F8.b0", "face": "F8:end(r{…})", "holes": true,
 "outer": false, "in_place": false}
```

A face restored towards its surface: `holes` (the default) takes its holes
away, `outer` puts its outer boundary back at the surface's own bounds (a
surface without bounds, such as a plane or a cylinder, at the face's span);
at least one of them (`untrim takes the holes away, the outer boundary out,
or both`). The face may be of a solid or a surface body; the result is a
new surface body of one face, `<feature>:untrim(<face>)`. With `in_place`
the face of a surface body is untrimmed where it is: the body and the face
keep their names (a solid is refused: `body … is a solid; a face is
untrimmed in place on a surface body`). Inputs, code and tests: [Surface
modelling](#surface-modelling).
