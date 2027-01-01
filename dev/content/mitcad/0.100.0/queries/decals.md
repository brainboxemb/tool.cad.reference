{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "decals",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/decals.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/decals.json)

Decals

## Native reference text

Decals

| Query | Fields | Result |
|---|---|---|
| `decals` | | per decal, in the order they were inserted: `name`, `visible`, `face`, `occurrence` (when it has one), `center`, `angle`, `width`, `height`, `lock_aspect`, `flip`, `opacity`, `file_name`, `format`, `pixels` (`[width, height]`), `sha256` (of the file's bytes), and at the marker `surface` (`plane`, `cylinder`, `cone`, `general_cylinder` or `general_cone`), `corners` (top left, top right, bottom right, bottom left, design coordinates) and `mesh`, or `error` |

### Surface modelling > Sketches on general cones and cylinders

Features on such a sketch:

- A decal's face may be a general cone or cylinder: the `decals` query's
  `surface` is `general_cone` or `general_cylinder`, its `center` and
  `angle` in the face's development as a sketch on it has it (the origin
  at the face's middle), the grid laid through the development (in pieces
  of at most 6 degrees of the face's tightest bend under the decal), once
  round a closed face at most. A face that does not unroll flat is refused
  in words (`a decal goes on a face that unrolls flat; this face bends in
  two directions`, `… twists along its straight lines`).
