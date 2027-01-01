{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flat_point",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/flat_point.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/flat_point.json)

Queries \> flat\_point

## Native reference text

### flat_point

Maps between a Flat Pattern's drawing and its body. An MCP read-only query.

```json
{"query": "flat_point","body":"F3.b0","flat":[2.8,10]}
{"query": "flat_point","body":"F3.b0","model":[3.5,10,-0.5]}
```

With `flat`, a drawing position, it answers the point of the body (`model`, on
the front surface); with `model`, a point of the body inside its material, the
drawing position (`flat`). Both answers have the `domain`, its `chart`
coordinates and the material `depth` from the front surface. A point outside
the material fails. On a sheet laid flat by triangulation
([sheet_convert](#sheet_convert) with `development` `triangulated`) a pattern
point has no place on the body: `flat` is refused (`the pattern is laid flat
approximately, by triangulation: its points have no exact place on the body`,
`core/model/src/sheet/flat.rs`). The DXF export and what the command UI asks follow the
same mapping.


#### Feature definitions > sheet_convert > Convert to Sheet Metal: approximate development by triangulation

The feature informs how approximate the pattern is, for example `laid flat
approximately by 96 triangles: lengths along its edges differ from the
faces' by up to 0.012 mm, across it by up to 0.087 mm`. The Flat Pattern
gives the same as its `approximation` (`method` `triangulation`,
`triangles`, `edges`, `across`, `seam`, `holes`, `folds`;
[flat_pattern](#flat_pattern)), and `export_flat_pattern_dxf` with
`"folds": true` writes the fold lines. The folded body stays as it was;
sheet features refuse the sheet (`the sheet is laid flat approximately, by
triangulation: …`), `flat_point` has no place on the body for it
([flat_point](#flat_point)), and ordinary features take its sheet meaning
away. The kernel samples each face over its parameters
(`Kernel::sheet_face_grid`, with `edge_steps` for the boundary).
