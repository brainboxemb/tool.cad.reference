{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "base",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/base.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/base.json)

Feature definitions \> base

## Native reference text

### base

```json
{"type": "base", "source": "bracket.step",
 "bodies": [{"name": "Bracket", "color": [0.8, 0.8, 0.8],
             "brep": {"format": "occt", "compression": "zlib", "size": 6146, "data": "eJy1V..."}},
            {"name": "Scan", "mesh": true, "brep": {…}}],
 "operation": "new_body", "participants": []}
```

Bodies without history: imported files, the bodies of .f3d files and the
.f3d importer's fallback (`features/base.rs`). Normally created with
`import_file` or the [shape API](#base-features-from-shapes), not written
by hand.

- `bodies`: B-rep data (OCCT's binary format, zlib-compressed, base64;
  `compression` may be `"none"`) with an optional `name` and `color`
  (sRGB, 0..1); `mesh` marks a mesh body (triangles only, from STL or
  OBJ). In a project the data is a reference into the project's store
  (`sha256` instead of `data`, see [Design files](commands-2.md#design-files)). A
  linked design's body records the `material` and `appearance` (ids in
  this design) its source design gives it ([Materials of inserted
  components](commands-2.md#materials-of-inserted-components-mitcad1921)); they do not
  change the body.
- `operation`: `new_body` (default; body i is `<feature>.b<i>`, named
  after its `name`, made unique with ` (2)`, …), or `join`, `cut`,
  `intersect` with `participants` (all bodies when empty), with the same
  results as an extrusion's. Mesh bodies can only be new bodies; placed
  by a moved or turned occurrence they are measured and reported where
  the design shows them, like other bodies.
- `replaces`: `["F2.b0", …]` (new bodies only): body i takes the id and
  display name of the i-th listed body, so later features that use that
  body continue on the new one; listed bodies beyond the new ones are
  removed. The importers' fallbacks use it.
- Faces are `<feature>:import(<j>)`, j counting the faces of all bodies in
  order (body 0's first) in the kernel's face order, so the names stay as
  long as the data does. Edges and vertices follow:
  `E{F4:import(0)|F4:import(3)}`.
- `cage` (optional, per body): the control cage an imported Form body was
  made from, kept as data ([*Control cages of imported Form
  bodies*](commands-2.md#control-cages-of-imported-form-bodies-mitcad1365)).
