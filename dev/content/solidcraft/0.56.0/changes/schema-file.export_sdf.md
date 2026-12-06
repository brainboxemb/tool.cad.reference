{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "file.export_sdf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-file.export_sdf.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/file.export_sdf.md)

[Current command](../commands/file.export_sdf.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/model_uris/description ` | `` "True names each file as `model://<name>/<file>`; false relative to `model.sdf`. Default:\nfalse." `` | `` "True names each file as `model://<name>/meshes/<file>` (or `textures/`); false relative to\n`model.sdf`. Default: false." `` |

#### Value pair 1: ` /description `

**0.54.1**

```json
"Export the design as a Gazebo model folder (docs/sdf.md): `model.config`, `model.sdf`, an STL\nmesh for each body and, for each shown decal, its image and a textured COLLADA quad, which\n`model.sdf` names as the visual's mesh and its albedo map."
```

**0.56.0**

```json
"Export the design as a Gazebo model folder (docs/sdf.md): `model.config`, `model.sdf`, a\n`meshes/` folder with an STL mesh for each body and, for each shown decal, an OBJ quad with\ntexture coordinates, and a `textures/` folder with each decal's image, which `model.sdf` names\nas the visual's mesh and its albedo map."
```

Native metadata comparison only; runtime compatibility is not verified.
