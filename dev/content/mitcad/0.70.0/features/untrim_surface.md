{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "untrim_surface",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/untrim_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/untrim_surface.json)

Surface modelling \> untrim\_surface

## Native reference text

### untrim_surface

```json
{"type": "untrim_surface", "body": "F8.b0", "face": "F8:end(r{…})", "holes": true,
 "outer": false, "in_place": false}
```

A face restored towards its surface: `holes` (the default) takes its
holes away, `outer` puts its outer boundary back at the surface's own
bounds (a surface without bounds, such as a plane or a cylinder, at the
face's span); at least one of them. The face may be of a solid or a
surface body; the result is a new surface body of one face,
`<feature>:untrim(<face>)`. With `in_place` the face of a surface body is
untrimmed where it is: the body and the face keep their names (a solid is
refused).
